import os
import time
import json
from typing import Any, List, Optional, Iterable, Tuple
from pathlib import Path
from filelock import FileLock

# STATE_DIR = os.path.join("artifacts", "state")

from datetime import datetime


def _replace_with_retry(src: str, dst: str, attempts: int = 5, delay: float = 0.2) -> None:
    """os.replace wrapper that retries on OneDrive's transient sync file-lock errors."""
    for attempt in range(1, attempts + 1):
        try:
            os.replace(src, dst)
            return
        except PermissionError:
            if attempt == attempts:
                raise
            time.sleep(delay * attempt)


def get_project_root(markers=(".git", ".gitignore", "pytest.ini", "requirements.txt", "README.md")) -> Path:
    here = Path(__file__).resolve()
    for parent in [here, *here.parents]:
        for m in markers:
            if (parent / m).exists():
                return parent
    return Path(__file__).resolve().parent

PROJECT_ROOT = get_project_root()
STATE_DIR = PROJECT_ROOT / "artifacts" / "state"
STATE_DIR.mkdir(parents=True, exist_ok=True)

def _local_now_iso():
    """Current time in the machine's local timezone, ISO-8601 with UTC offset."""
    return datetime.now().astimezone().isoformat()

def _deep_merge(dst: dict, src: dict):
    """Recurssive deep merge: dst <- src (in place). Lists are replaced by default"""
    for k, v in src.items():
        if isinstance(v, dict) and isinstance(dst.get(k), dict):
            _deep_merge(dst[k], v)
        else:
            dst[k] = v

def _walk_dict(d: Any, path: Optional[List[str]]=None) -> Iterable[Tuple[List[str], Any]]:
    """
    Yeild (path, value) for all the nodes in a nested dict structure.
    Path is a list of keys from root to current node
    """
    if path is None:
        path = []
    if isinstance(d, dict):
        for k, v in d.items():
            new_path = path + [k]
            yield (new_path, v)
            yield from _walk_dict(v, new_path)


class RuntimeDataStore:
    """
    Per-test module JSON store: artifacts/state/<module_name>.json

    Behaviour:
        - write/update/set - > auto scoping to current_namespace (injected by fixture)

    """
    def __init__(self, module_name: str, root: str = STATE_DIR):
        os.makedirs(root, exist_ok=True)
        self.path = os.path.join(root, f"{module_name}.json")
        self.current_namespace: Optional[str] = None

        # Locked so parallel (xdist) workers sharing this module don't race to create it.
        with FileLock(f"{self.path}.lock"):
            if not os.path.exists(self.path):
                with open(self.path, "w", encoding="utf-8") as f:
                    json.dump({"__meta__":{"created_at": _local_now_iso()
                        , "updated_at": _local_now_iso()}},
                              f, indent=2, ensure_ascii=False)

    # --- basic IO ---
    def _read_root(self)-> dict:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_root(self, state: dict):
        """Writes state to disk. Caller must already hold the file lock."""
        state = dict(state)
        state.setdefault("__meta__", {})
        state["__meta__"]["updated_at"] = _local_now_iso()
        tmp = f"{self.path}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, ensure_ascii=False)
        _replace_with_retry(tmp, self.path)

    def _atomic_update(self, mutator):
        """
        Runs mutator(state) under the file lock against a freshly-read state,
        then writes the result back before releasing the lock. This keeps the
        read+modify+write cycle atomic so parallel (xdist) workers sharing this
        file don't clobber each other's namespaces (lost-update race).
        """
        with FileLock(f"{self.path}.lock"):
            state = self._read_root()
            result = mutator(state)
            self._write_root(state)
            return result

    # --- write/update/set (auto namespace) ---
    def write(self, data:dict):
        # replace namespace of current tes. Prefer Update()/set()
        ns = self._require_namespace("update")
        def _mutate(state):
            state[ns] = dict(data)
        self._atomic_update(_mutate)

    def update(self, patch:dict):
        #Deep-merge patch into the current test namespace
        ns = self._require_namespace("update")
        def _mutate(state):
            if ns not in state or not isinstance(state[ns],dict):
                state[ns]= {}
            _deep_merge(state[ns], patch)
        self._atomic_update(_mutate)

    def set(self, path:List[str], value:Any):
        #set a nested key under the current
        ns = self._require_namespace("update")
        def _mutate(state):
            if ns not in state or not isinstance(state[ns],dict):
                state[ns]= {}
            cur = state[ns]
            for key in path[:-1]:
                if key not in cur or not isinstance(cur[key],dict):
                    cur[key] = {}
                cur = cur[key]
            cur[path[-1]] = value
        self._atomic_update(_mutate)

    # --- read/get (global or scoped) ---
    def read(self, namespace: Optional[str]=None) -> dict:
        """
        Read whole file for specific namespace
        """
        state = self._read_root()
        if namespace is None:
            return state
        ns = state.get(namespace)
        return ns if isinstance(ns, dict) else {}

    def get(self,
            path: Optional[List[str]]=None,
            default:Any=None,
            namespace:Optional[str]=None,
            key:Optional[str]=None,
            all_matches:bool=False):
        """
        Flexible read:
            - If 'path' is provided
        """

        state = self._read_root()
        base: Any = state if namespace is None else state.get(namespace, {})

        #Path based read
        if path:
            cur: Any=base
            for k in path:
                if not isinstance(cur, dict) or k not in cur:
                    return default
                cur = cur[k]
            return cur

        # Key based deep search
        if key:
            matches: List[Tuple[List[str], Any]] = []
            for p,v in _walk_dict(base):
                if p and p[-1] == key:
                    matches.append((p, v))
            if not matches:
                return default
            if all_matches:
                return matches
            #Return first match's value
            return matches[0][1]

        #No patch and no key
        return base

    # --- helper ---
    def _require_namespace(self, op:str)-> str:
        if not self.current_namespace:
            raise RuntimeError(
                f"{op} requires current_namespace."
                "Fixture must set RuntimeDataStore.current_namespace = request.node.name"
            )
        return self.current_namespace

    # --- Delete ---
    def _delete_at_path(self, root: dict, path: List[str], prune_empty_parents: bool = True) -> bool:
        """
        Internal helper: delete the value at absolute 'path' from 'root'.
        Returns True if something was deleted.
        """
        cur = root
        parents: List[Tuple[dict, str]] = []
        for k in path[:-1]:
            if not isinstance(cur, dict) or k not in cur:
                return False
            parents.append((cur, k))
            cur = cur[k]
        leaf = path[-1]
        if not isinstance(cur, dict) or leaf not in cur:
            return False

        # Delete leaf
        del cur[leaf]

        # Optionally prune empty parent dicts upwards
        if prune_empty_parents:
            for parent, key in reversed(parents):
                if isinstance(cur, dict) and not cur:
                    del parent[key]
                    cur = parent
                else:
                    break
        return True

    def delete(self, path: List[str], prune_empty_parents: bool = True) -> bool:
        """
        Delete a specific key (or whole subtree) under the current test namespace.
        Example:
            delete(["section_details", "General", "Bill Number"])
            delete(["section_details", "Berth"])  # removes entire 'Berth' section
        Returns True if a value was deleted.
        """
        ns = self._require_namespace("delete")
        def _mutate(state):
            if ns not in state or not isinstance(state[ns], dict):
                return False
            # Convert namespace-relative path to absolute path in the file
            abs_path = [ns] + list(path)
            return self._delete_at_path(state, abs_path, prune_empty_parents=prune_empty_parents)
        return self._atomic_update(_mutate)

    def delete_namespace(self, namespace: Optional[str] = None) -> bool:
        """
        Delete an entire namespace (test bucket). If namespace is None, deletes current_namespace.
        Returns True if the namespace was removed.
        """
        ns = namespace or self._require_namespace("delete_namespace")
        def _mutate(state):
            if ns in state:
                del state[ns]
                return True
            return False
        return self._atomic_update(_mutate)

    def delete_key(self, key: str, namespace: Optional[str] = None, first_only: bool = False) -> int:
        """
        Delete key(s) by name anywhere within a namespace (or across all namespaces).
        - If namespace is provided: search only within that namespace.
        - If namespace is None: search across all namespaces (excluding __meta__).
        - If first_only is True: delete only the first occurrence.
        Returns the number of deletions performed.
        """
        def _mutate(state):
            # Build absolute paths to delete
            to_delete_paths: List[List[str]] = []
            if namespace is None:
                # Search whole file but skip __meta__
                for p, _ in _walk_dict(state):
                    if not p:
                        continue
                    if p[0] == "__meta__":
                        continue
                    if p[-1] == key:
                        to_delete_paths.append(p)
                        if first_only:
                            break
            else:
                base = state.get(namespace, {})
                if not isinstance(base, dict):
                    return 0
                for p, _ in _walk_dict(base):
                    if p and p[-1] == key:
                        to_delete_paths.append([namespace] + p)
                        if first_only:
                            break

            if not to_delete_paths:
                return 0

            deleted = 0
            for path in to_delete_paths:
                if self._delete_at_path(state, path, prune_empty_parents=True):
                    deleted += 1
            return deleted
        return self._atomic_update(_mutate)