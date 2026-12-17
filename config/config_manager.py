import importlib
from pathlib import Path
from typing import Type

from config.base import load_env_file


class ConfigManager:
    ENV_PKG = "config.environments"
    ENV_DIR = Path(__file__).parent / "environments"

    @classmethod
    def _list_available_configs(cls) -> list[str]:
        if not cls.ENV_DIR.is_dir():
            return []
        return sorted(
            f.stem for f in cls.ENV_DIR.glob("*.py")
            if f.name not in ("__init__.py", "base.py")
        )

    @classmethod
    def get_config(cls, env_name: str) -> Type:
        env_key = env_name.lower().strip()
        load_env_file(env_key)
        module_path = f"{cls.ENV_PKG}.{env_key}"
        try:
            module = importlib.import_module(module_path)
        except ImportError as e:
            raise ValueError(
                f"Environment '{env_key}' not found.\n"
                f"  Looked for: {module_path}\n"
                f"  Available : {cls._list_available_configs()}\n"
                f"  Details   : {e}"
            ) from e
        try:
            return getattr(module, "Config")
        except AttributeError as e:
            raise ValueError(f"'{module_path}' is missing a 'Config' class.") from e