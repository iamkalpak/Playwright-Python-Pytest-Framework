import os
from pathlib import Path

from dotenv import load_dotenv

# Local secrets/settings live in untracked .env* files. override=False keeps real
# environment variables (CI secrets, shell exports) authoritative.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
# .env holds optional shared run settings (HEADLESS, BROWSER, ...); credentials live in .env.<env>.
load_dotenv(PROJECT_ROOT / ".env", override=False)


def load_env_file(env_name: str) -> None:
    """Load credentials for one environment from .env.<env_name> (e.g. .env.uat)."""
    load_dotenv(PROJECT_ROOT / f".env.{env_name}", override=False)


class MissingEnvVarError(RuntimeError):
    """Raised when a required environment variable is unset or empty."""


def get_env(name: str, required: bool = True) -> str | None:
    """Read a credential/setting from the environment (or .env files). Empty counts as unset."""
    value = os.getenv(name, "").strip()
    if value:
        return value
    if required:
        raise MissingEnvVarError(
            f"Required environment variable '{name}' is not set. "
            f"Add it to the matching .env.<env> file (.env.test / .env.uat / .env.prod, see .env.example), "
            f"or export it / provide it as a CI secret."
        )
    return None


class BaseConfig:
    """Base settings with env-var overrides."""

    # --- BROWSER CONFIG ---
    # Engine: "chromium" | "firefox" | "webkit"
    BROWSER = os.getenv("BROWSER", "chromium").lower()

    # Channel: only used when BROWSER == "chromium"
    # Valid: "chrome", "chrome-beta", "chrome-dev", "chrome-canary",
    #        "msedge", "msedge-beta", "msedge-dev", "msedge-canary",
    #        None  (= bundled Chromium)
    BROWSER_CHANNEL = os.getenv("BROWSER_CHANNEL", "") or None

    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

    # --- VIEWPORT / RESOLUTION ---
    VIEWPORT_WIDTH = int(os.getenv("VIEWPORT_WIDTH", "1920"))
    VIEWPORT_HEIGHT = int(os.getenv("VIEWPORT_HEIGHT", "1080"))

    # --- STABILITY ---
    DEFAULT_TIMEOUT             = int(os.getenv("DEFAULT_TIMEOUT", "120"))
    DEFAULT_NAVIGATION_TIMEOUT  = int(os.getenv("DEFAULT_NAVIGATION_TIMEOUT", "120"))
    DEFAULT_API_TIMEOUT         = int(os.getenv("API_TIMEOUT", "30"))
    MAX_RETRIES                 = int(os.getenv("MAX_RETRIES", "1"))
    RETRY_DELAY                 = int(os.getenv("RETRY_DELAY", "2"))

    # --- AHM PLANNER GRID SCAN BUDGETS (seconds) ---
    AHM_FULL_SCAN_BUDGET        = int(os.getenv("AHM_FULL_SCAN_BUDGET", "300"))

    # --- ARTIFACTS ---
    SCREENSHOT_ON_FAIL  = os.getenv("SCREENSHOT_ON_FAIL", "true").lower()  == "true"
    SCREENSHOT_ON_PASS  = os.getenv("SCREENSHOT_ON_PASS", "true").lower() == "true"
    SCREENSHOT_ON_STEP  = os.getenv("SCREENSHOT_ON_STEP", "false").lower() == "true"
    HIGHLIGHT_ELEMENTS  = os.getenv("HIGHLIGHT_ELEMENTS", "true").lower()  == "true"
    VIDEO_RECORDING     = os.getenv("VIDEO_RECORDING", "off").strip().lower() # on | off | retain-on-failure
    TRACING_MODE        = os.getenv("TRACING_MODE", "retain-on-failure").strip().lower() # on | off | retain-on-failure

    # --- ENVIRONMENT ---
    DEFAULT_ENV         = os.getenv("TEST_ENV", "test")

    # --- TEST TIMEZONE ---
    TIMEZONE = os.getenv("TEST_TIMEZONE", "Pacific/Auckland")

    # --- LOGIN WAITS ---
    PCS_LOGIN_WAIT      = int(os.getenv("PCS_LOGIN_WAIT",  "60"))
    PMIS_LOGIN_WAIT     = int(os.getenv("PMIS_LOGIN_WAIT", "60"))

    # --- LOGIN STATE REUSE ---
    REUSE_LOGIN_STATE       = os.getenv("REUSE_LOGIN_STATE", "true").lower() == "true"
    LOGIN_STATE_TTL_MINUTES = int(os.getenv("LOGIN_STATE_TTL_MINUTES", "120"))

    # --- PATHS ---
    REPORTS_DIR = os.getenv("REPORTS_DIR", "reports")
    ALLURE_DIR = os.getenv("ALLURE_DIR", "reports/allure-results")
    SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "reports/screenshots")
    VIDEO_DIR = os.getenv("VIDEO_DIR", "reports/videos")
    TRACE_DIR = os.getenv("TRACE_DIR", "reports/traces")
    ARTIFACTS_DIR = os.getenv("ARTIFACTS_DIR", "artifacts")  # logs, runtime state only
    AUTH_STATE_DIR = os.getenv("AUTH_STATE_DIR", os.path.join(ARTIFACTS_DIR, "state", "auth"))