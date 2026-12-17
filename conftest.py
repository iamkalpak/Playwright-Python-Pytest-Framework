import os,sys,time,json
from pathlib import Path
from services.runtime_store import _replace_with_retry


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '')))

# Print/log output contains emoji. With `pytest -s` it goes straight to the terminal, and on
# Windows a non-UTF-8 code page (e.g. cp1252) raises UnicodeEncodeError, failing test setup.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

import pytest
from filelock import FileLock
from pages.login_page import LoginPage
from pages.common_page import CommonPage
from pages.demo_bnb_admin_page import DemoBnbAdminPage
from pages.demo_bnb_home_page import DemoBnbHomePage

from playwright.sync_api import sync_playwright
from services.orchestrator import TestOrchestrator
from config.config_manager import ConfigManager
from config.base import BaseConfig
#Pages
from services.runtime_store import RuntimeDataStore

STATE_DIR = os.path.join("artifacts", 'state')
AUTH_STATE_DIR = Path(BaseConfig.AUTH_STATE_DIR)
AUTH_STATE_DIR.mkdir(parents=True, exist_ok=True)

@pytest.fixture(scope="module")
def runtime_data_store(request):
    module_name = os.path.splitext(os.path.basename(request.fspath))[0]
    store = RuntimeDataStore(module_name)
    print(f"[runtime_data_store] FILE: {store.path}")
    return store

@pytest.fixture(scope="function", autouse=True)
def _bind_test_namespace(request, runtime_data_store):
    runtime_data_store.current_namespace = request.node.name #e.g., "test_001"
    yield
    runtime_data_store.current_namespace = None

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default=BaseConfig.DEFAULT_ENV, help="Environment to run: test, prod")


@pytest.fixture(scope="session")
def settings(request):
    env_name = request.config.getoption("--env")
    cfg = ConfigManager.get_config(env_name)
    print(f"\n🌍 Running against environment: {cfg.ENV_NAME}")
    return cfg

# =========================== BROWSER ENGINE (Session scope) ===========================
@pytest.fixture(scope="session")
def browser_engine(request):
    with sync_playwright() as playwright:
        # Pick the engine
        browser_type = getattr(playwright, BaseConfig.BROWSER, None)
        if browser_type is None:
            raise ValueError(
                f"Invalid BROWSER='{BaseConfig.BROWSER}'. "
                f"Use one of: chromium, firefox, webkit."
            )

        launch_args = {
            "headless": BaseConfig.HEADLESS,
        }

        # Channel + Chromium-only flags
        if BaseConfig.BROWSER == "chromium":
            if BaseConfig.BROWSER_CHANNEL:
                launch_args["channel"] = BaseConfig.BROWSER_CHANNEL
            launch_args["args"] = [
                f"--window-size={BaseConfig.VIEWPORT_WIDTH},{BaseConfig.VIEWPORT_HEIGHT}",
                # "--window-size=1366,768",
                # "--start-maximized",
                # "--force-device-scale-factor=0.95",
            ]

        browser = browser_type.launch(**launch_args)
        yield browser
        browser.close()

# =========================== BOT FIXTURE (Function scope) ===========================
@pytest.fixture(scope="function", autouse=True)
def bot(request, browser_engine):
    orchestrator = TestOrchestrator(request, browser_engine)
    request.node._bot = orchestrator
    try:
        yield orchestrator
    finally:
        orchestrator.finalize_soft_assertions()
        orchestrator.generate_test_report()
        orchestrator.close_all()

# =========================== PERSONA FIXTURES ===========================

def _resolve_username(request, app:str, role:str)-> str:
    """
    Resolves username using @pytest.mark.users marker

    Marker shape:
    @pytest.mark.users(
        potl={"agent":"user1", "admin":"user2"}
        sandbox={"agent":"user1", "admin":"user2"}
    )
    """
    marker = request.node.get_closest_marker("users")

    if not marker:
        return f"default_{app}_{role}"

    app_block = marker.kwargs.get(app)

    if not app_block:
        return f"default_{app}_{role}"

    return app_block.get(role, f"default_{app}_{role}")


def _auth_state_path(app_key: str, username: str) -> Path:
    """File where a persona's storage_state (cookies/localStorage) is cached."""
    safe_user = "".join(c if c.isalnum() else "_" for c in username)
    return AUTH_STATE_DIR / f"{app_key}__{safe_user}.json"


def _is_state_fresh(path: Path) -> bool:
    if not path.exists():
        return False
    age_minutes = (time.time() - path.stat().st_mtime) / 60
    return age_minutes < BaseConfig.LOGIN_STATE_TTL_MINUTES


# localStorage keys other than these hold cached app reference/UI data, not login state.
_LOGIN_LOCAL_STORAGE_KEYS = {"currentUser"}


def _save_login_state(context, state_path: Path) -> None:
    """Saves storage_state trimmed to cookies + the auth localStorage entry. Atomic write."""
    state = context.storage_state()
    for origin in state.get("origins", []):
        origin["localStorage"] = [
            item for item in origin.get("localStorage", [])
            if item["name"] in _LOGIN_LOCAL_STORAGE_KEYS
        ]
    state["origins"] = [o for o in state["origins"] if o["localStorage"]]
    tmp_path = state_path.with_name(state_path.name + ".tmp")
    tmp_path.write_text(json.dumps(state), encoding="utf-8")
    _replace_with_retry(str(tmp_path), str(state_path))


def _persona_with_cached_login(bot, app_config, app_key, role_name, creds, do_login):
    """
    Spawns a persona page, reusing a cached login session (storage_state) when one
    exists and hasn't expired. Falls back to a real UI login on cache miss/expiry,
    then caches the resulting session for later tests to reuse.

    `do_login(page)` must perform the actual UI login flow for cache-miss cases.
    """
    state_path = _auth_state_path(app_key, creds["Username"])
    lock_path = str(state_path) + ".lock"
    reuse = BaseConfig.REUSE_LOGIN_STATE and _is_state_fresh(state_path)

    page = bot.get_actor(role_name, storage_state=str(state_path) if reuse else None)
    page.goto(app_config["webservice_url"])

    if reuse and CommonPage(page, bot).is_user_badge_visible():
        bot.log_info(f"{role_name}: reused cached login session ({state_path.name})")
        return page

    # Cache missing/expired/invalid — perform a real login, guarded by a cross-process
    # lock so parallel (xdist) workers don't all log in for the same persona at once.
    with FileLock(lock_path):
        # Re-check: another worker may have refreshed the cache while we waited.
        if BaseConfig.REUSE_LOGIN_STATE and _is_state_fresh(state_path):
            page.context.close()
            page = bot.get_actor(role_name, storage_state=str(state_path))
            page.goto(app_config["webservice_url"])
            if CommonPage(page, bot).is_user_badge_visible():
                bot.log_info(f"{role_name}: reused cached login session ({state_path.name})")
                return page

        bot.log_info(f"{role_name}: performing fresh login (no valid cached session)")
        do_login(page)
        _save_login_state(page.context, state_path)
        bot.log_info(f"{role_name}: cached login session → {state_path.name}")

    return page


@pytest.fixture
def pcs_agent(bot, settings):
    app_config = settings.PCS_APP
    creds = settings.PCS_APP["users"]["default_pcs_user"]

    def _do_login(page):
        LoginPage(page, bot).is_pcs_header_visible()
        LoginPage(page, bot).click_login_button()
        LoginPage(page, bot).login_successfully(creds["Username"], creds["Password"])

    bot.log_info(f"PCS persona 'pcs_agent' — logging in as {creds['Username']}")
    return _persona_with_cached_login(bot, app_config, "pcs", "pcs_agent", creds, _do_login)

@pytest.fixture
def pmis_admin(bot, settings):
    app_config = settings.PMIS_APP
    creds = settings.PMIS_APP["users"]["default_pmis_user"]

    def _do_login(page):
        LoginPage(page, bot).login_successfully(creds["Username"], creds["Password"])

    bot.log_info(f"PMIS persona 'pmis_admin' — logging in as {creds['Username']}")
    return _persona_with_cached_login(bot, app_config, "pmis", "pmis_admin", creds, _do_login)

@pytest.fixture
def demo_agent(bot, settings):
    """Window 1: guest / "agent" on the public B&B front page (no login needed)."""
    page = bot.get_actor("demo_agent")
    DemoBnbHomePage(page, bot).open(settings.BNB_APP["webservice_url"])
    return page


@pytest.fixture
def demo_admin_login_page(bot, settings):
    """Window 2, not yet logged in: the admin login screen."""
    page = bot.get_actor("demo_admin")
    DemoBnbAdminPage(page, bot).open_login(settings.BNB_APP["admin_url"])
    return page


@pytest.fixture
def demo_admin(bot, settings, demo_admin_login_page):
    """Window 2, logged in as the B&B admin."""
    creds = settings.BNB_APP["users"]["default_bnb_admin"]
    admin = DemoBnbAdminPage(demo_admin_login_page, bot)
    admin.login(creds["Username"], creds["Password"])
    if not admin.is_logged_in():
        bot.test_fail("Demo admin login failed - check DEMO_BNB_ADMIN_USER / DEMO_BNB_ADMIN_PASS in .env.test")
    return demo_admin_login_page

def pytest_sessionstart(session):
    out_dir = Path(session.config.getoption("--alluredir") or BaseConfig.ALLURE_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    Path(BaseConfig.ARTIFACTS_DIR).mkdir(parents=True, exist_ok=True)
    (out_dir / "environment.properties").write_text(
        f"Environment={session.config.getoption('--env')}\n"
        f"Browser={BaseConfig.BROWSER}\n"
        f"Channel={BaseConfig.BROWSER_CHANNEL}\n"
        f"Headless={BaseConfig.HEADLESS}\n",
        encoding="utf-8",
    )

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:
        item._test_failed = True

        bot = getattr(item, "_bot", None)
        if bot is not None:
            try:
                phase = report.when.upper()
                bot.capture_testproof_screenshot(
                    screenshot_description=f"NATIVE_FAIL_{phase}_{item.name[:25]}"
                )
            except Exception as e:
                print(f"[makereport] native-failure screenshot failed: {e}", flush=True)