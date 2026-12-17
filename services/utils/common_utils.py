import re
from datetime import datetime, timedelta
from typing import Any, Callable, Mapping, cast, Union
import webcolors
import json

_STOP_KEY_RE = re.compile(r"^Stop\s+(\d+)$")

def get_visible_traffic_light_short_codes(data: Union[str, bytes, Mapping[str, Any]]) -> list[str]:
    """Return shortCode values from data['trafficLightsList'] where visible is True.

    Accepts either a JSON string/bytes (as received from the UI) or an
    already-parsed Mapping.
    """
    # Parse JSON text (or bytes) into a dict if needed
    if isinstance(data, (str, bytes)):
        try:
            data = json.loads(data)
        except (ValueError, TypeError):
            return []

    if not isinstance(data, Mapping):
        return []

    traffic_lights = data.get("trafficLightsList")
    if not isinstance(traffic_lights, list):
        return []

    short_codes = []
    for item in traffic_lights:
        if not isinstance(item, Mapping):
            continue
        if item.get("visible") is not True:
            continue
        short_code = item.get("shortCode")
        if isinstance(short_code, str):
            short_codes.append(short_code)
    return short_codes

def _find_stops_dict(data: Any) -> dict | None:
    """Recursively find a dict containing 'Stop N' keys."""
    if not isinstance(data, Mapping):
        return None

    if isinstance(data.get("Stops"), Mapping):
        return data["Stops"]

    if any(isinstance(k, str) and _STOP_KEY_RE.match(k) for k in data.keys()):
        return dict(data)

    for v in data.values():
        found = _find_stops_dict(v)
        if found is not None:
            return found
    return None


def get_stops_info(data: Mapping[str, Any]) -> list[str]:
    """
    Extract stop information from the payload.

    Returns:
        (count, keys) where:
          count -> number of stops
          keys  -> sorted list of stop keys like ['Stop 1', 'Stop 2']
    """
    stops = _find_stops_dict(data) or {}
    numbers = sorted(
        int(m.group(1))
        for k in stops.keys()
        if isinstance(k, str) and (m := _STOP_KEY_RE.match(k))
    )
    keys = [f"Stop {n}" for n in numbers]
    return keys


def add_time(data: dict, days: int = 0, hours: int = 0, minutes: int = 0) -> dict:
    # Combine "date" + "time" and parse
    dt = datetime.strptime(data["date"] + data["time"], "%d%m%Y%H%M")

    # Add the delta
    dt += timedelta(days=days, hours=hours, minutes=minutes)

    # Return in the same format
    return {
        "date": dt.strftime("%d%m%Y"),
        "time": dt.strftime("%H%M"),
        "formated_date": dt.strftime("%Y %b %#d"),
    }


def run_action_if_key_present(
    input_data: Mapping[str, Any],
    key: str,
    action: Callable[[], Any],
    locator: str,
    ui_owner: Any | None = None,
) -> bool:
    """
    Run an action only when `key` exists in `input_data`.

    Run a deferred UI action only when:
    1) `key` exists in `input_data`
    2) `locator` is visible
    3) `locator` is not disabled by property

    Pass action as a zero-argument callable (for example, lambda).

    Returns True if action was executed, otherwise False.
    """
    if key not in input_data:
        return False

    owner = ui_owner or getattr(action, "__self__", None)
    if owner is None:
        return False

    visible_fn = getattr(owner, "is_visible", None)
    disabled_fn = getattr(owner, "is_disabled_by_property", None)
    if not callable(visible_fn) or not callable(disabled_fn):
        return False
    visible_fn = cast(Callable[[str], bool], visible_fn)
    disabled_fn = cast(Callable[[str], bool], disabled_fn)

    if not visible_fn(locator):
        return False
    if disabled_fn(locator):
        return False

    action()
    return True


def format_date_time_display(data: Mapping[str, Any]) -> str:
    """
    Convert payload fields {'date': 'DDMMYYYY', 'time': 'HHMM'} to
    'DD/MM/YYYY HH:MM'.
    """
    dt = datetime.strptime(f"{data['date']}{data['time']}", "%d%m%Y%H%M")
    return dt.strftime("%d/%m/%Y %H:%M")

def closest_colour(rgb):
    best, min_dist = None, None
    for name in webcolors.names("css3"):
        cr, cg, cb = webcolors.name_to_rgb(name)
        dist = (cr - rgb[0])**2 + (cg - rgb[1])**2 + (cb - rgb[2])**2
        if min_dist is None or dist < min_dist:
            best, min_dist = name, dist
    return best

def rgba_to_name(rgba: str) -> str:
    nums = rgba[rgba.find("(") + 1: rgba.find(")")].split(",")
    r, g, b = (int(n.strip()) for n in nums[:3])   # ignore alpha
    try:
        return webcolors.rgb_to_name((r, g, b))
    except ValueError:
        return closest_colour((r, g, b))