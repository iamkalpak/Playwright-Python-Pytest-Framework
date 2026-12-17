import pytest
import allure
import time
import logging
import sys
import random
import re
import string
import json
import requests
import pytest_check as check
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from requests import Session
try:
    from jsonschema import validate as _js_validate, ValidationError as _JsonSchemaError
except ImportError:
    _js_validate = None
    _JsonSchemaError = Exception

from playwright.sync_api import Page, Browser, Locator
from config.base import BaseConfig
from allure_commons.model2 import Status, StatusDetails
# from services.utils.exceptions import CriticalTestFailure


# ====================================================================
# LOGGER
# ====================================================================
def get_logger(name: str = "framework") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


# ====================================================================
# BASE PAGE
# ====================================================================
class BasePage:
    """
    Base class for all Page Objects.
    Wraps Playwright actions with Allure steps, highlighting, and logging.
    """

    def __init__(self, page: Page, bot: "TestOrchestrator" = None):
        self.page = page
        self.bot = bot
        self.log = get_logger(self.__class__.__name__)
        self.highlight    = getattr(BaseConfig, "HIGHLIGHT_ELEMENTS", True)
        self.shot_on_step = getattr(BaseConfig, "SCREENSHOT_ON_STEP", False)

    # ---------- internal helpers ----------
    def _highlight(self, locator: Locator):
        if not self.highlight:
            return
        try:
            locator.evaluate("""el => {
                const old = el.style.outline;
                el.style.outline = '3px solid #ff0066';
                el.style.transition = 'outline 0.2s';
                setTimeout(() => { el.style.outline = old; }, 600);
            }""")
        except Exception:
            pass

    def _attach_screenshot(self, name: str):
        try:
            png = self.page.screenshot(full_page=True)
            allure.attach(png, name=name, attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            self.log.warning(f"Screenshot failed: {e}")

    # ---------- wrapped actions ----------
    def goto(self, url: str):
        with allure.step(f"Navigate to: {url}"):
            self.log.info(f"Navigate to {url}")
            self.page.goto(url)
            if self.shot_on_step:
                self._attach_screenshot(f"goto_{url}")

    def reload(self):
        with allure.step("Reload page"):
            self.log.info("Reloading page")
            self.page.reload()
            if self.shot_on_step:
                self._attach_screenshot("reload")

    def click(self, selector: str, description: str = "", force: bool = None, timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000):
        label = description or selector
        with allure.step(f"Click: {label}"):
            self.log.info(f"Click on '{label}' ({selector})")
            loc = self.page.locator(selector)
            loc.wait_for(state="visible")
            self._highlight(loc)
            loc.click(force=force, timeout=timeout)
            if self.shot_on_step:
                self._attach_screenshot(f"click_{label}")

    def dblclick(self, selector: str, description: str = "", force: bool = None, timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000):
        label = description or selector
        with allure.step(f"Double-click: {label}"):
            self.log.info(f"Double-click on '{label}' ({selector})")
            loc = self.page.locator(selector)
            loc.wait_for(state="visible")
            self._highlight(loc)
            loc.dblclick(force=force, timeout=timeout)
            if self.shot_on_step:
                self._attach_screenshot(f"dblclick_{label}")

    def hover(self, selector: str, description: str = ""):
        label = description or selector
        with allure.step(f"Hover: {label}"):
            self.log.info(f"Hover on '{label}' ({selector})")
            loc = self.page.locator(selector)
            loc.wait_for(state="visible")
            self._highlight(loc)
            loc.hover()
            if self.shot_on_step:
                self._attach_screenshot(f"hover_{label}")

    def fill(self, selector: str, value: str, description: str = "", mask: bool = False, force: bool = None):
        label = description or selector
        shown = "*" * len(value) if mask else value
        with allure.step(f"Enter '{shown}' into: {label}"):
            self.log.info(f"Fill '{label}' with '{shown}'")
            loc = self.page.locator(selector)
            loc.wait_for(state="visible")
            self._highlight(loc)
            loc.fill(value, force=force)
            if self.shot_on_step:
                self._attach_screenshot(f"fill_{label}")

    def type(self, selector: str, value: str, description: str = "",
             delay: int = 0, mask: bool = False, timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000):
        """
        Type text into an element (fires keyboard events per char).
        Use when the app listens for keydown/keyup (autocomplete, live-search).
        For plain inputs prefer fill() — it's faster.
        """
        label = description or selector
        shown = "*" * len(value) if mask else value
        with allure.step(f"Type '{shown}' into: {label}"):
            self.log.info(f"Type '{label}' with '{shown}' (delay={delay}ms)")
            loc = self.page.locator(selector)
            loc.wait_for(state="visible")
            self._highlight(loc)
            # Playwright deprecated Locator.type() → use press_sequentially()
            loc.type(value, delay=delay, timeout=timeout)
            if self.shot_on_step:
                self._attach_screenshot(f"type_{label}")

    def press(self, selector: str, key: str, description: str = ""):
        label = description or selector
        with allure.step(f"Press '{key}' on: {label}"):
            self.log.info(f"Press '{key}' on '{label}' ({selector})")
            loc = self.page.locator(selector)
            loc.wait_for(state="visible")
            self._highlight(loc)
            loc.press(key)
            if self.shot_on_step:
                self._attach_screenshot(f"press_{key}_{label}")

    def press_sequentially(self, selector: str, description: str = "", text: str = "", delay: int = 0):
        label = description or selector
        # with allure.step(f"Press Key(s): {text} on: {label}"):
        self.log.info(f"Press '{text}' on '{label}' ({selector})")
        loc = self.page.locator(selector)
        loc.wait_for(state="visible")
        self._highlight(loc)
        loc.press_sequentially(text, delay=delay)
        # if self.shot_on_step:
        #     self._attach_screenshot(f"seqpress_{label}")

    def get_text(self, selector: str, description: str = "") -> str:
        label = description or selector
        # with allure.step(f"Read text from: {label}"):
        loc = self.page.locator(selector)
        loc.wait_for(state="visible")
        self._highlight(loc)
        text = loc.inner_text()
        self.log.info(f"Text in '{label}': {text}")
        return text

    def get_inner_value(self, selector: str, description: str = "") -> str:
        label = description or selector
        # with allure.step(f"Read inner value from: {label}"):
        loc = self.page.locator(selector)
        loc.wait_for(state="visible")
        self._highlight(loc)
        value = loc.input_value()
        self.log.info(f"Inner value in '{label}': {value}")
        return value

    # ---------- state checks ----------
    def is_visible(self, selector: str, description: str = "", timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000) -> bool:
        label = description or selector
        # with allure.step(f"Check visibility: {label}"):
        visible = self.page.locator(selector).is_visible(timeout=timeout)
        self.log.info(f"'{label}' visible? {visible}")
        return visible

    def is_hidden(self, selector: str, description: str = "", timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000) -> bool:
        label = description or selector
        # with allure.step(f"Check hidden: {label}"):
        hidden = self.page.locator(selector).is_hidden(timeout=timeout)
        self.log.info(f"'{label}' hidden? {hidden}")
        return hidden

    def is_enabled(self, selector: str, description: str = "", timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000) -> bool:
        label = description or selector
        # with allure.step(f"Check enabled: {label}"):
        enabled = self.page.locator(selector).is_enabled(timeout=timeout)
        self.log.info(f"'{label}' enabled? {enabled}")
        return enabled

    def is_disabled(self, selector: str, description: str = "", timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000) -> bool:
        label = description or selector
        # with allure.step(f"Check disabled: {label}"):
        disabled = self.page.locator(selector).is_disabled(timeout=timeout)
        self.log.info(f"'{label}' disabled? {disabled}")
        return disabled

    def is_editable(self, selector: str, description: str = "", timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000) -> bool:
        label = description or selector
        # with allure.step(f"Check editable: {label}"):
        editable = self.page.locator(selector).is_editable(timeout=timeout)
        self.log.info(f"'{label}' editable? {editable}")
        return editable

    def is_checked(self, selector: str, description: str = "", timeout: int = BaseConfig.DEFAULT_TIMEOUT * 1000) -> bool:
        label = description or selector
        # with allure.step(f"Check checked: {label}"):
        checked = self.page.locator(selector).is_checked(timeout=timeout)
        self.log.info(f"'{label}' checked? {checked}")
        return checked

    def is_disabled_by_property(self, selector: str, description: str = "") -> bool:
        label = description or selector
        # with allure.step(f"Check disabled (by property): {label}"):
        loc = self.page.locator(selector)
        loc.wait_for(state="visible")
        self._highlight(loc)
        try:
            disabled = loc.evaluate("el => el.disabled")
            self.log.info(f"'{label}' disabled property? {disabled}")
            return disabled
        except Exception as e:
            self.log.warning(f"Could not evaluate disabled property for '{label}': {e}")
            return False


# ====================================================================
# TEST ORCHESTRATOR
# ====================================================================
class TestOrchestrator:
    """
    Central manager for the test.
    Handles: multi-browser contexts, soft/hard assertions, logging, reporting,
             screenshots, videos and Playwright traces (all under reports/).
    """

    def __init__(self, request: pytest.FixtureRequest, browser_engine: Browser):
        self.request        = request
        self.browser_engine = browser_engine
        self.active_pages: dict[str, Page]   = {}
        self._contexts:    dict[str, object] = {}
        self.soft_errors:  list[str] = []
        self.hard_errors:  list[str] = []
        self.logs:         list[str] = []
        self.start_time         = time.time()
        self.hard_failed        = False
        self.unhandled_error    = None
        self.soft_errors_count  = 0
        self.capture_testproof  = []
        self.logger             = get_logger("Orchestrator")
        self.api_base_url       = None
        self.default_api_headers: dict = {}
        self._api_session = Session()
        self._log(f'🛠️⚙️ Test Started: {request.node.name}')

    # ------------ path helpers (all rooted at reports/) ------------
    def _project_root(self) -> Path:
        return self.get_project_root()

    def _reports_dir(self) -> Path:
        p = (self._project_root() / BaseConfig.REPORTS_DIR).resolve()
        p.mkdir(parents=True, exist_ok=True)
        return p

    def _screenshots_dir(self) -> Path:
        p = (self._project_root() / BaseConfig.SCREENSHOT_DIR).resolve()
        p.mkdir(parents=True, exist_ok=True)
        return p

    def _videos_dir(self) -> Path:
        p = (self._project_root() / BaseConfig.VIDEO_DIR).resolve()
        p.mkdir(parents=True, exist_ok=True)
        return p

    def _traces_dir(self) -> Path:
        p = (self._project_root() / BaseConfig.TRACE_DIR).resolve()
        p.mkdir(parents=True, exist_ok=True)
        return p

    # ====================== Context Management ======================
    def get_actor(self, role_name: str, storage_state: str = None):
        self._log(f"🧑‍💻 Spawning Actor: {role_name}")

        # Explicit viewport (NOT no_viewport) so full_page screenshots work in headless.
        ctx_args = {
            "viewport": {
                "width": BaseConfig.VIEWPORT_WIDTH,
                "height": BaseConfig.VIEWPORT_HEIGHT,
            },
            "permissions": [],
            "timezone_id": BaseConfig.TIMEZONE,
        }
        # ctx_args = {"no_viewport": True, "permissions": []}

        if storage_state:
            ctx_args["storage_state"] = storage_state
            self._log(f"🔐 Reusing saved login state → {storage_state}")

        if BaseConfig.VIDEO_RECORDING in ("on", "retain-on-failure"):
            videos_dir = self._videos_dir()
            ctx_args["record_video_dir"] = str(videos_dir)
            # Match the viewport so recorded video matches what the page renders at.
            ctx_args["record_video_size"] = {
                "width": BaseConfig.VIEWPORT_WIDTH,
                "height": BaseConfig.VIEWPORT_HEIGHT,
            }
            self._log(f"🎥 Video recording ENABLED → {videos_dir}")
            print(f"[VIDEO] Recording ENABLED for '{role_name}' → {videos_dir}", flush=True)
        else:
            self._log(f"🎥 Video recording DISABLED (mode={BaseConfig.VIDEO_RECORDING!r})")
            print(f"[VIDEO] Recording DISABLED (mode={BaseConfig.VIDEO_RECORDING!r})", flush=True)

        context = self.browser_engine.new_context(**ctx_args)
        context.set_default_timeout(BaseConfig.DEFAULT_TIMEOUT * 1000)
        context.set_default_navigation_timeout(BaseConfig.DEFAULT_NAVIGATION_TIMEOUT * 1000)

        if BaseConfig.TRACING_MODE in ("on", "retain-on-failure"):
            context.tracing.start(screenshots=True, snapshots=True, sources=True)

        page = context.new_page()
        self.active_pages[role_name] = page
        self._contexts[role_name] = context
        return page

    # ====================== Allure step-tree status helper ======================
    def _ensure_step_status_patch(self, reporter):
        if getattr(reporter, "_soft_fail_patch_applied", False):
            return
        original_update_item = reporter._update_item

        def _patched_update_item(uuid, **kwargs):
            item = reporter._items[uuid] if uuid else reporter._items[next(reversed(reporter._items))]
            if getattr(item, "status", None) in (Status.FAILED, Status.BROKEN) and kwargs.get("status") not in (Status.FAILED, Status.BROKEN):
                kwargs.pop("status", None)
                kwargs.pop("statusDetails", None)
            return original_update_item(uuid, **kwargs)

        reporter._update_item = _patched_update_item
        reporter._soft_fail_patch_applied = True

    def _mark_open_steps(self, status: str, message: str = None):
        try:
            listener = self.request.config.pluginmanager.get_plugin("allure_listener")
            reporter = getattr(listener, "allure_logger", None)
            if reporter is None:
                return
            self._ensure_step_status_patch(reporter)
            for uuid in list(reporter._items):
                item = reporter._items.get(uuid)
                if item is None or not hasattr(item, "status"):
                    continue
                # Don't downgrade an already broken/failed ancestor, and don't touch skipped items.
                if item.status in (Status.FAILED, Status.BROKEN):
                    continue
                item.status = status
                if message:
                    item.statusDetails = StatusDetails(message=message)
        except Exception as e:
            self._log(f"Could not mark parent steps as {status}: {e}")

    # ====================== Validation Logic ======================
    def validation_pass(self, action, expected_result, message: str,
                        capture_testproof=BaseConfig.SCREENSHOT_ON_PASS,
                        screenshot_page=False):
        self._log(f'✅ Validation Passed: {message}')
        with allure.step(f"✅ Validation Passed: {message}"):
            allure.attach(
                body=f'Action {action} \n\nExpected Result: {expected_result} \n\nActual Result: {message}',
                name="Validation Details",
                attachment_type=allure.attachment_type.TEXT,
            )
            if capture_testproof:
                self.capture_testproof_screenshot(page=screenshot_page, screenshot_description=action)

    def validation_fail(self, action, expected_result, message: str,
                        capture_testproof=BaseConfig.SCREENSHOT_ON_FAIL,
                        screenshot_page=False):
        self.soft_errors_count += 1
        self._log(f'❌ Validation Failed: {message}')
        self.soft_errors.append(
            f"{self.soft_errors_count}. Action : {action}, "
            f"Expected Result : {expected_result}, Actual Result : {message}"
        )
        self._mark_open_steps(Status.FAILED, message=f"{action} | Expected: {expected_result} | Actual: {message}")
        with check.check():
            with allure.step(f"❌ Validation Failed: {message}"):
                allure.attach(
                    body=f'Action {action} \n\nExpected Result: {expected_result} \n\nActual Result: {message}',
                    name="Validation Details",
                    attachment_type=allure.attachment_type.TEXT,
                )
                if capture_testproof:
                    self.capture_testproof_screenshot(page=screenshot_page,
                                                      screenshot_description=f"FAIL_{action}")

                assert False, f"{action} | Expected: {expected_result} | Actual: {message}"

    def validate_equals(
            self,
            actual,
            expected,
            action: str,
            timeout: float = None,
            screenshot_page=False,
            capture_on_pass: bool = None,
            capture_on_fail: bool = None,
    ):
        expected_result = f"Value should equal '{expected}'"

        # Resolve capture flags — None means "use config default"
        cap_pass = BaseConfig.SCREENSHOT_ON_PASS if capture_on_pass is None else capture_on_pass
        cap_fail = BaseConfig.SCREENSHOT_ON_FAIL if capture_on_fail is None else capture_on_fail

        # ── Non-callable: single comparison ──────────────────────────
        if not callable(actual):
            if actual == expected:
                self.validation_pass(
                    action=action,
                    expected_result=expected_result,
                    message=f"Got '{actual}' as expected",
                    capture_testproof=cap_pass,
                    screenshot_page=screenshot_page,
                )
            else:
                self.validation_fail(
                    action=action,
                    expected_result=expected_result,
                    message=f"Got '{actual}', expected '{expected}'",
                    capture_testproof=cap_fail,
                    screenshot_page=screenshot_page,
                )
            return

        # ── Callable: poll until match or timeout ────────────────────
        effective_timeout = (
            BaseConfig.DEFAULT_TIMEOUT if timeout is None else float(timeout)
        )
        poll_interval = 0.25
        deadline = time.time() + effective_timeout

        last_value = None
        last_exception = None

        while True:
            try:
                last_value = actual()
                last_exception = None
                if last_value == expected:
                    self.validation_pass(
                        action=action,
                        expected_result=expected_result,
                        message=(
                                f"Got '{last_value}' as expected"
                                + (f" (after polling up to {effective_timeout}s)"
                                   if effective_timeout > 0 else "")
                        ),
                        capture_testproof=cap_pass,  # ← forward
                        screenshot_page=screenshot_page,
                    )
                    return
            except Exception as e:
                last_exception = e  # swallow; treat as "not equal yet"

            if time.time() >= deadline:
                break
            time.sleep(poll_interval)

        # Timed out
        if last_exception is not None:
            msg = (f"Timed out after {effective_timeout}s. "
                   f"Last exception: {type(last_exception).__name__}: {last_exception}")
        else:
            msg = (f"Got '{last_value}', expected '{expected}' "
                   f"(timed out after {effective_timeout}s)")

        self.validation_fail(
            action=action,
            expected_result=expected_result,
            message=msg,
            capture_testproof=cap_fail,  # ← forward
            screenshot_page=screenshot_page,
        )

    def validate_not_equals(
            self,
            actual,
            expected,
            action: str,
            timeout: float = None,
            screenshot_page=False,
            capture_on_pass: bool = None,
            capture_on_fail: bool = None,
    ):
        """
        Soft-assert that `actual` does NOT equal `expected` (i.e. `actual != expected`),
        the negated counterpart of validate_equals.

        `actual` may be a plain value OR a zero-arg callable. When it is a callable,
        the value is polled (re-invoked every poll_interval) until it differs from
        `expected` or `timeout` elapses. Exceptions raised while calling `actual()`
        are swallowed and treated as "still equal / not resolved yet" until the deadline.
        """
        expected_result = f"Value should NOT equal '{expected}'"

        # Resolve capture flags — None means "use config default"
        cap_pass = BaseConfig.SCREENSHOT_ON_PASS if capture_on_pass is None else capture_on_pass
        cap_fail = BaseConfig.SCREENSHOT_ON_FAIL if capture_on_fail is None else capture_on_fail

        # ── Non-callable: single comparison ──────────────────────────
        if not callable(actual):
            if actual != expected:
                self.validation_pass(
                    action=action,
                    expected_result=expected_result,
                    message=f"Got '{actual}', which differs from '{expected}' as expected",
                    capture_testproof=cap_pass,
                    screenshot_page=screenshot_page,
                )
            else:
                self.validation_fail(
                    action=action,
                    expected_result=expected_result,
                    message=f"Got '{actual}', but it should NOT equal '{expected}'",
                    capture_testproof=cap_fail,
                    screenshot_page=screenshot_page,
                )
            return

        # ── Callable: poll until value differs or timeout ────────────
        effective_timeout = (
            BaseConfig.DEFAULT_TIMEOUT if timeout is None else float(timeout)
        )
        poll_interval = 0.25
        deadline = time.time() + effective_timeout

        last_value = None
        last_exception = None

        while True:
            try:
                last_value = actual()
                last_exception = None
                if last_value != expected:
                    self.validation_pass(
                        action=action,
                        expected_result=expected_result,
                        message=(
                                f"Got '{last_value}', which differs from '{expected}' as expected"
                                + (f" (after polling up to {effective_timeout}s)"
                                   if effective_timeout > 0 else "")
                        ),
                        capture_testproof=cap_pass,
                        screenshot_page=screenshot_page,
                    )
                    return
            except Exception as e:
                last_exception = e  # swallow; treat as "still equal / unresolved yet"

            if time.time() >= deadline:
                break
            time.sleep(poll_interval)

        # Timed out
        if last_exception is not None:
            msg = (f"Timed out after {effective_timeout}s. "
                   f"Last exception: {type(last_exception).__name__}: {last_exception}")
        else:
            msg = (f"Got '{last_value}', but it should NOT equal '{expected}' "
                   f"(timed out after {effective_timeout}s)")

        self.validation_fail(
            action=action,
            expected_result=expected_result,
            message=msg,
            capture_testproof=cap_fail,
            screenshot_page=screenshot_page,
        )

    def validate_not_is_in(
            self,
            member,
            container,
            action: str,
            timeout: float = None,
            screenshot_page=False,
            capture_on_pass: bool = None,
            capture_on_fail: bool = None,
    ):
        """
        Soft-assert that `member` is NOT contained in `container` (i.e. `member not in container`),
        the negated counterpart of validate_is_in (mirrors pytest-check's check.is_not_in).

        `member` may be a plain value OR a zero-arg callable. When it is a callable,
        the value is polled (re-invoked every poll_interval) until it is absent from
        `container` or `timeout` elapses. Exceptions raised while calling `member()`
        are swallowed and treated as "still present / not resolved yet" until the deadline.
        """
        expected_result = f"Value should NOT be in '{container}'"

        # Resolve capture flags — None means "use config default"
        cap_pass = BaseConfig.SCREENSHOT_ON_PASS if capture_on_pass is None else capture_on_pass
        cap_fail = BaseConfig.SCREENSHOT_ON_FAIL if capture_on_fail is None else capture_on_fail

        # ── Non-callable: single containment check ───────────────────
        if not callable(member):
            if member not in container:
                self.validation_pass(
                    action=action,
                    expected_result=expected_result,
                    message=f"'{member}' not found in container as expected",
                    capture_testproof=cap_pass,
                    screenshot_page=screenshot_page,
                )
            else:
                self.validation_fail(
                    action=action,
                    expected_result=expected_result,
                    message=f"'{member}' was found in '{container}', but it should NOT be",
                    capture_testproof=cap_fail,
                    screenshot_page=screenshot_page,
                )
            return

        # ── Callable: poll until member is absent from container or timeout ───
        effective_timeout = (
            BaseConfig.DEFAULT_TIMEOUT if timeout is None else float(timeout)
        )
        poll_interval = 0.25
        deadline = time.time() + effective_timeout

        last_value = None
        last_exception = None

        while True:
            try:
                last_value = member()
                last_exception = None
                if last_value not in container:
                    self.validation_pass(
                        action=action,
                        expected_result=expected_result,
                        message=(
                                f"'{last_value}' not found in container as expected"
                                + (f" (after polling up to {effective_timeout}s)"
                                   if effective_timeout > 0 else "")
                        ),
                        capture_testproof=cap_pass,
                        screenshot_page=screenshot_page,
                    )
                    return
            except Exception as e:
                last_exception = e  # swallow; treat as "still present / unresolved yet"

            if time.time() >= deadline:
                break
            time.sleep(poll_interval)

        # Timed out
        if last_exception is not None:
            msg = (f"Timed out after {effective_timeout}s. "
                   f"Last exception: {type(last_exception).__name__}: {last_exception}")
        else:
            msg = (f"'{last_value}' was found in '{container}', but it should NOT be "
                   f"(timed out after {effective_timeout}s)")

        self.validation_fail(
            action=action,
            expected_result=expected_result,
            message=msg,
            capture_testproof=cap_fail,
            screenshot_page=screenshot_page,
        )

    def validate_is_in(
            self,
            member,
            container,
            action: str,
            timeout: float = None,
            screenshot_page=False,
            capture_on_pass: bool = None,
            capture_on_fail: bool = None,
    ):
        """
        Soft-assert that `member` is contained in `container` (i.e. `member in container`),
        mirroring pytest-check's check.is_in(member, container).

        `member` may be a plain value OR a zero-arg callable. When it is a callable,
        the value is polled (re-invoked every poll_interval) until it is found in
        `container` or `timeout` elapses — matching validate_equals' polling behaviour.
        Exceptions raised while calling `member()` are swallowed and treated as
        "not in yet" until the deadline.
        """
        expected_result = f"Value should be in '{container}'"

        # Resolve capture flags — None means "use config default"
        cap_pass = BaseConfig.SCREENSHOT_ON_PASS if capture_on_pass is None else capture_on_pass
        cap_fail = BaseConfig.SCREENSHOT_ON_FAIL if capture_on_fail is None else capture_on_fail

        # ── Non-callable: single containment check ───────────────────
        if not callable(member):
            if member in container:
                self.validation_pass(
                    action=action,
                    expected_result=expected_result,
                    message=f"Found '{member}' in container as expected",
                    capture_testproof=cap_pass,
                    screenshot_page=screenshot_page,
                )
            else:
                self.validation_fail(
                    action=action,
                    expected_result=expected_result,
                    message=f"'{member}' not found in '{container}'",
                    capture_testproof=cap_fail,
                    screenshot_page=screenshot_page,
                )
            return

        # ── Callable: poll until member is in container or timeout ───
        effective_timeout = (
            BaseConfig.DEFAULT_TIMEOUT if timeout is None else float(timeout)
        )
        poll_interval = 0.25
        deadline = time.time() + effective_timeout

        last_value = None
        last_exception = None

        while True:
            try:
                last_value = member()
                last_exception = None
                if last_value in container:
                    self.validation_pass(
                        action=action,
                        expected_result=expected_result,
                        message=(
                                f"Found '{last_value}' in container as expected"
                                + (f" (after polling up to {effective_timeout}s)"
                                   if effective_timeout > 0 else "")
                        ),
                        capture_testproof=cap_pass,
                        screenshot_page=screenshot_page,
                    )
                    return
            except Exception as e:
                last_exception = e  # swallow; treat as "not in yet"

            if time.time() >= deadline:
                break
            time.sleep(poll_interval)

        # Timed out
        if last_exception is not None:
            msg = (f"Timed out after {effective_timeout}s. "
                   f"Last exception: {type(last_exception).__name__}: {last_exception}")
        else:
            msg = (f"'{last_value}' not found in '{container}' "
                   f"(timed out after {effective_timeout}s)")

        self.validation_fail(
            action=action,
            expected_result=expected_result,
            message=msg,
            capture_testproof=cap_fail,
            screenshot_page=screenshot_page,
        )

    def test_fail(self, message: str, screenshot_page=False):
        self.hard_failed = True
        self.hard_errors.append(message)
        self._log(f"🚩 CRITICAL FAILURE: {message}")
        self._mark_open_steps(Status.FAILED, message=message)
        with allure.step(f"🚩 CRITICAL FAILURE: {message}"):
            self.capture_testproof_screenshot(
                page=screenshot_page,
                screenshot_description=f"CRITICAL_FAILURE_{message[:40]}",
            )
            allure.attach(
                body=message,
                name="Critical failure message",
                attachment_type=allure.attachment_type.TEXT,
            )
            pytest.fail(message)

    def finalize_soft_assertions(self):
        """
        Report-only now. pytest-check already fails the test in the CALL phase
        via check.fail() in validation_fail(), so we must NOT pytest.fail here
        (that would double-fail / produce a teardown error). We keep this method
        purely to log a consolidated soft-failure summary.
        """
        if self.soft_errors:
            summary_lines = [
                f"{i+1}.{self.soft_errors[i].split('Actual Result : ')[-1]}"
                for i in range(len(self.soft_errors))
            ]
            total_failures = len(summary_lines)
            summary = "\n".join(summary_lines)
            self._log(f" TOTAL {total_failures} SOFT ASSERTION FAILURES:\n{summary}")
            # NOTE: no pytest.fail(...) here anymore — pytest-check handles failing the test.

    # ====================== Reporting & Cleanup ======================
    def generate_test_report(self):
        duration = round(time.time() - self.start_time, 2)
        status = "FAILED" if self.hard_failed or self.soft_errors else "PASSED"
        lines = [
            f"TEST REPORT: {self.request.node.name}",
            f"STATUS: {status}",
            f"DURATION: {duration}s",
            "-" * 40,
            "📝 EXECUTION LOGS:",
        ]
        lines.extend(self.logs)
        if self.soft_errors:
            lines.append("-" * 40)
            lines.append("💾 FAILURE SUMMARY (Soft Validations):")
            for err in self.soft_errors:
                lines.append(f" - {err}")
        final_report = "\n".join(lines)
        allure.attach(final_report, name="📝 Final Execution Report",
                      attachment_type=allure.attachment_type.TEXT)
        return status, final_report

    def close_all(self):
        """Save traces + videos on failure, then close every context."""
        self._log("❎ Closing all actor sessions ...")
        try:
            self._api_session.close()
        except Exception:
            pass
        ts = time.strftime("%Y_%m_%d-%H_%M_%S-%Z")

        # A pytest-native failure (plain assert / exception) doesn't set self.hard_failed.
        # Detect it via the pytest report stashed by conftest, if available.
        test_failed_natively = getattr(self.request.node, "_test_failed", False)

        # Human-readable prefix for artifact filenames, e.g. "test_001_validate_login"
        safe_test_name = "".join(
            c if c.isalnum() or c in "-_" else "_" for c in self.request.node.name
        )

        for role, page in list(self.active_pages.items()):
            ctx = self._contexts.get(role)

            # ---- Tracing ----
            try:
                if ctx and BaseConfig.TRACING_MODE in ("on", "retain-on-failure"):
                    save_trace = (
                            BaseConfig.TRACING_MODE == "on"
                            or self.hard_failed
                            or bool(self.soft_errors)
                            or test_failed_natively
                    )
                    if save_trace:
                        trace_path = self._traces_dir() / f"{role}_{ts}.zip"
                        ctx.tracing.stop(path=str(trace_path))
                        if trace_path.exists():
                            try:
                                allure.attach.file(
                                    str(trace_path),
                                    name=f"trace_{role}",
                                    extension="zip",
                                )
                            except Exception:
                                pass
                    else:
                        ctx.tracing.stop()
            except Exception as e:
                self._log(f"Trace handling failed for {role}: {e}")

            # ---- Capture expected video path BEFORE closing ----
            expected_video_path = None
            try:
                if not page.is_closed() and page.video:
                    expected_video_path = Path(page.video.path())
                    print(f"[VIDEO] {role}: expected path → {expected_video_path}", flush=True)
            except Exception as e:
                self._log(f"Could not read video.path() for {role}: {e}")

            # ---- Close context (flushes video to disk) ----
            try:
                if not page.is_closed():
                    page.context.close()
            except Exception as e:
                self._log(f"Context close failed for {role}: {e}")

            # ---- Attach video ----
            if not expected_video_path:
                print(f"[VIDEO] {role}: no video object — recording was not active", flush=True)
                continue
            if BaseConfig.VIDEO_RECORDING not in ("on", "retain-on-failure"):
                continue

            keep_video = (
                    BaseConfig.VIDEO_RECORDING == "on"
                    or self.hard_failed
                    or bool(self.soft_errors)
                    or test_failed_natively
            )
            is_test_failed = self.hard_failed or bool(self.soft_errors) or test_failed_natively

            # Poll — Playwright writes the file asynchronously (up to ~3s on slow machines)
            for _ in range(30):
                if expected_video_path.exists() and expected_video_path.stat().st_size > 0:
                    break
                time.sleep(0.1)

            exists = expected_video_path.exists()
            size = expected_video_path.stat().st_size if exists else 0
            print(f"[VIDEO] {role}: exists={exists}, size={size} bytes, keep={keep_video}, "
                  f"attach_to_report={is_test_failed}", flush=True)

            if keep_video and exists and size > 0:
                final_video_path = expected_video_path
                try:
                    final_video_path = expected_video_path.with_name(
                        f"{safe_test_name}_{role}_{ts}.webm"
                    )
                    expected_video_path.rename(final_video_path)
                except Exception as e:
                    self._log(f"Could not rename video for {role}, keeping original name: {e}")
                    final_video_path = expected_video_path

                if is_test_failed:
                    try:
                        allure.attach.file(
                            str(final_video_path),
                            name=f"video_{role}",
                            attachment_type=allure.attachment_type.WEBM,
                            extension="webm",
                        )
                        self._log(f"🎥 Video attached to Allure for {role}: {final_video_path}")
                    except Exception as e:
                        self._log(f"Attach video failed for {role}: {e}")
                else:
                    self._log(f"🎥 Video kept on disk for {role} (not attached — test passed): {final_video_path}")
            elif not keep_video and exists:
                try:
                    expected_video_path.unlink(missing_ok=True)
                except Exception:
                    pass
            elif keep_video and (not exists or size == 0) and is_test_failed:
                allure.attach(
                    f"Video was expected at {expected_video_path}, "
                    f"but the file is {'missing' if not exists else 'empty (0 bytes)'}.\n"
                    f"Check: (1) record_video_size is set, "
                    f"(2) headless mode not crashing, "
                    f"(3) reports/videos writable.",
                    name=f"video_error_{role}",
                    attachment_type=allure.attachment_type.TEXT,
                )

    # ====================== Internal Helpers ======================
    def _snapshot_all_context(self, suffix: str):
        """Screenshot every active page; save to disk + attach to Allure."""
        screenshot_dir = self._screenshots_dir()
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        if not self.active_pages:
            return [[], []]
        roles, paths = [], []
        for role, page in self.active_pages.items():
            if page.is_closed():
                continue
            try:
                png_bytes = page.screenshot(full_page=True)
                clean_name = f"{role}_{suffix}".replace(" ", "_")
                ts = time.strftime("%Y_%m_%d-%H_%M_%S-%Z")
                rand5 = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
                safe_name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", clean_name)
                file_path = screenshot_dir / f"{safe_name}_{ts}_{rand5}.png"
                file_path.write_bytes(png_bytes)

                # Screenshot
                allure.attach(png_bytes, name=clean_name,
                              attachment_type=allure.attachment_type.PNG)

                try:
                    meta = (
                        f"Role  : {role}\n"
                        f"URL   : {page.url}\n"
                        f"Title : {page.title()}\n"
                        f"Time  : {ts}"
                    )
                    allure.attach(
                        body=meta,
                        name=f"{clean_name}_meta",
                        attachment_type=allure.attachment_type.TEXT,
                    )
                except Exception as e:
                    self._log(f"Could not attach URL metadata for {role}: {e}")

                roles.append(role)
                paths.append(file_path)
            except Exception as e:
                self._log(f"Could not take screenshot for {role}: {e}")
        return [roles, paths]

    def _snapshot_for_specific_page(self, suffix: str, page: Page):
        screenshot_dir = self._screenshots_dir()
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        if not page or page.is_closed():
            return [[], []]
        role = self.get_role_by_page_object(page)
        try:
            png_bytes = page.screenshot(full_page=True)
            clean_name = f"{role}_{suffix}".replace(" ", "_")
            ts = time.strftime("%Y_%m_%d-%H_%M_%S-%Z")
            rand5 = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
            safe_name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", clean_name)
            file_path = screenshot_dir / f"{safe_name}_{ts}_{rand5}.png"
            file_path.write_bytes(png_bytes)

            allure.attach(png_bytes, name=clean_name,
                          attachment_type=allure.attachment_type.PNG)

            # ── NEW: URL + Title metadata ──
            try:
                meta = (
                    f"Role  : {role}\n"
                    f"URL   : {page.url}\n"
                    f"Title : {page.title()}\n"
                    f"Time  : {ts}"
                )
                allure.attach(
                    body=meta,
                    name=f"{clean_name}_meta",
                    attachment_type=allure.attachment_type.TEXT,
                )
            except Exception as e:
                self._log(f"Could not attach URL metadata for {role}: {e}")

            return [[role], [file_path]]
        except Exception as e:
            self._log(f"Could not take screenshot for {role}: {e}")
            return [[], []]

    def get_role_by_page_object(self, page):
        roles = [role for role, p in self.active_pages.items() if p is page]
        return roles[0] if roles else "unknown"

    def capture_testproof_screenshot(self, screenshot_description="No description", page=False):
        try:
            msg_short = screenshot_description[:15] if len(screenshot_description) > 20 else screenshot_description
            paths = (self._snapshot_for_specific_page(msg_short, page)
                     if page else self._snapshot_all_context(msg_short))

            if not paths or not paths[0]:
                allure.attach(
                    f"No screenshot captured for '{screenshot_description}'. "
                    f"Active pages: {list(self.active_pages)}",
                    name="Screenshot missing",
                    attachment_type=allure.attachment_type.TEXT,
                )
                return

            roles, files = paths
            for i in range(len(roles)):
                self.capture_testproof.append(f"{roles[i]}_{screenshot_description}>@{files[i]}")
        except Exception as e:
            allure.attach(
                f"Screenshot failed: {e!r}",
                name="Screenshot error",
                attachment_type=allure.attachment_type.TEXT,
            )
            self._log(f"Testproof '{screenshot_description}' not captured: {e}")

    # ====================== API Testing ======================
    _SENSITIVE_HEADER_KEYS = {"authorization", "cookie", "set-cookie", "x-api-key",
                              "api-key", "proxy-authorization"}

    def set_api_base_url(self, base_url: str):
        """Set once so call_api can take relative paths."""
        self.api_base_url = base_url.rstrip("/") if base_url else None

    def set_default_api_headers(self, headers: dict):
        """Headers (e.g. a bearer token) merged into every subsequent call_api call."""
        self.default_api_headers = dict(headers or {})

    def _resolve_api_url(self, url: str) -> str:
        if url.lower().startswith(("http://", "https://")):
            return url
        if not self.api_base_url:
            raise ValueError(
                f"'{url}' is a relative path but no api_base_url is set — "
                f"call bot.set_api_base_url(...) first."
            )
        return f"{self.api_base_url}/{url.lstrip('/')}"

    def _redact_headers(self, headers: dict) -> dict:
        return {
            k: ("***MASKED***" if k.lower() in self._SENSITIVE_HEADER_KEYS else v)
            for k, v in (headers or {}).items()
        }

    _SENSITIVE_BODY_KEYS = {"password", "pass", "pwd", "username", "user_name", "email",
                           "token", "access_token", "refresh_token", "id_token",
                           "secret", "client_secret", "api_key", "apikey", "session_id"}

    @staticmethod
    def _mask_value(value) -> str:
        """Mask with '*' matching the input's length, same convention as BasePage.fill(mask=True)."""
        return "*" * len(str(value))

    def _redact_body(self, data, mask: bool = True):
        """Recursively mask sensitive fields (password, token, email, ...) in a JSON body.
        When mask=False, sensitive values are dropped through unchanged."""
        if isinstance(data, dict):
            return {
                k: (self._mask_value(v) if mask and k.lower() in self._SENSITIVE_BODY_KEYS
                    else self._redact_body(v, mask))
                for k, v in data.items()
            }
        if isinstance(data, list):
            return [self._redact_body(item, mask) for item in data]
        return data

    def _sanitize_request_for_attachment(self, method: str, url: str, kwargs: dict) -> dict:
        safe = {"method": method, "url": url}
        for k, v in kwargs.items():
            if k == "auth":
                safe[k] = "***MASKED***"
            elif k == "headers":
                safe[k] = self._redact_headers(v)
            elif k in ("json", "data", "params"):
                safe[k] = self._redact_body(v)
            else:
                safe[k] = v
        return safe

    def call_api(self, method: str, url: str, expected_status: int = None,
                runtime_data_store=None, artifact_key: str = None,
                timeout: float = BaseConfig.DEFAULT_API_TIMEOUT, **kwargs):
        """
        Make an HTTP API call (via a shared Session) and attach request/response to Allure.
        Returns the `requests.Response` with `.response_time_ms` attached.
        `url` may be relative if `set_api_base_url(...)` was called.
        Default headers from `set_default_api_headers(...)` are merged (per-call headers win).

        If `runtime_data_store` is passed, a record shaped as
        {"api_meta": {method, endpoint, headers, auth}, "request_body": ...,
        "response_body": {status_code, response_time_ms, response_body}} is persisted
        as an artifact under ["api_calls", artifact_key or "<METHOD> <url>"] in the
        current test's namespace. Sensitive fields (password, token, email, ...) in the
        request/response bodies are redacted in both the Allure attachments and the
        stored artifact — see `_SENSITIVE_BODY_KEYS`.
        """
        method_upper = method.upper()
        url = self._resolve_api_url(url)

        merged_headers = {**self.default_api_headers, **(kwargs.pop("headers", None) or {})}
        if merged_headers:
            kwargs["headers"] = merged_headers

        self._log(f"🌐 API Call: {method_upper} {url}")

        with allure.step(f"API {method_upper} {url}"):
            sanitized_request = self._sanitize_request_for_attachment(method_upper, url, kwargs)
            allure.attach(
                body=json.dumps(sanitized_request, indent=2, default=str),
                name="API Request",
                attachment_type=allure.attachment_type.JSON,
            )
            try:
                response = self._api_session.request(method_upper, url, timeout=timeout, **kwargs)
            except Exception as e:
                allure.attach(str(e), name="API Request Error",
                              attachment_type=allure.attachment_type.TEXT)
                self._log(f"❌ API call failed: {e}")
                raise

            response_time_ms = response.elapsed.total_seconds() * 1000

            try:
                response_body = response.json()
                attach_body = json.dumps(self._redact_body(response_body), indent=2, default=str)
                attach_type = allure.attachment_type.JSON
            except ValueError:
                response_body = response.text
                attach_body = response.text
                attach_type = allure.attachment_type.TEXT

            allure.attach(
                body=f"Status: {response.status_code}\n"
                     f"Response Time: {response_time_ms:.2f} ms\n\n{attach_body}",
                name="API Response",
                attachment_type=attach_type,
            )
            self._log(f"🌐 API Response: {response.status_code} ({response_time_ms:.2f} ms)")

            if runtime_data_store is not None:
                record = {
                    "api_meta": {
                        "method": method_upper,
                        "endpoint": url,
                        "headers": self._redact_headers(merged_headers),
                        "auth": "***MASKED***" if kwargs.get("auth") else None,
                    },
                    "request_body": self._redact_body(
                        kwargs.get("json", kwargs.get("data", kwargs.get("params")))
                    ),
                    "response_body": {
                        "status_code": response.status_code,
                        "response_time_ms": round(response_time_ms, 2),
                        "response_body": self._redact_body(response_body),
                    },
                }
                key = artifact_key or f"{method_upper} {url}"
                runtime_data_store.set(["api_calls", key], record)

            if expected_status is not None:
                self.validate_equals(
                    actual=response.status_code,
                    expected=expected_status,
                    action=f"API {method_upper} {url} — status code",
                )

            response.response_time_ms = response_time_ms
            return response

    # ---------- authentication ----------
    def authenticate(self, url: str, payload: dict, token_json_path: str = "access_token",
                     header_name: str = "Authorization", scheme: str = "Bearer",
                     method: str = "POST", **kwargs):
        """
        Perform a login call, extract the token from the response JSON using a
        dotted path (e.g. 'data.token'), and register it as a default header so
        all subsequent call_api calls are authenticated.
        Returns the token string.
        """
        with allure.step(f"Authenticate via {method.upper()} {url}"):
            response = self.call_api(method, url, expected_status=200, json=payload, **kwargs)
            try:
                token = self._extract_json_path(response.json(), token_json_path)
            except Exception as e:
                self.test_fail(f"Could not extract auth token at '{token_json_path}': {e}")
                return None
            header_value = f"{scheme} {token}".strip() if scheme else token
            self.default_api_headers[header_name] = header_value
            self._log(f"🔐 Authenticated — set '{header_name}' header (token redacted)")
            return token

    # ---------- response assertions ----------
    @staticmethod
    def _extract_json_path(data, dotted_path: str):
        """Minimal dotted-path resolver, supports list indices e.g. 'items.0.name'."""
        current = data
        for part in dotted_path.split("."):
            if isinstance(current, list):
                current = current[int(part)]
            else:
                current = current[part]
        return current

    def assert_json_path(self, response, dotted_path: str, expected, action: str = None):
        """Assert a specific value in the JSON body via dotted path (soft assertion)."""
        action = action or f"JSON path '{dotted_path}'"
        try:
            actual = self._extract_json_path(response.json(), dotted_path)
        except Exception as e:
            self.validation_fail(action, f"Path '{dotted_path}' should exist",
                                 f"Could not resolve path: {e}")
            return
        self.validate_equals(actual=actual, expected=expected, action=action)

    def get_json_path(self, response, dotted_path: str, default=None):
        """Read a value from JSON body without asserting (handy for storing/reuse)."""
        try:
            return self._extract_json_path(response.json(), dotted_path)
        except Exception:
            return default

    def validate_json_schema(self, response, schema: dict, action: str = "JSON schema validation"):
        """Validate the response body against a JSON schema (soft assertion)."""
        if _js_validate is None:
            self.validation_fail(action, "jsonschema installed",
                                 "The 'jsonschema' package is not installed (pip install jsonschema)")
            return
        try:
            _js_validate(instance=response.json(), schema=schema)
        except ValueError as e:
            self.validation_fail(action, "Body is valid JSON matching schema",
                                 f"Response body is not JSON: {e}")
            return
        except _JsonSchemaError as e:
            self.validation_fail(action, "Body matches schema",
                                 f"Schema validation failed: {e.message}")
            return
        self.validation_pass(action, "Body matches schema", "Schema valid")

    def assert_response_time(self, response, max_ms: float, action: str = "Response-time SLA"):
        """Assert response completed within an SLA (soft assertion)."""
        actual = getattr(response, "response_time_ms", None)
        if actual is None:
            actual = response.elapsed.total_seconds() * 1000
        self.validate_equals(
            actual=(actual <= max_ms),
            expected=True,
            action=f"{action} (<= {max_ms} ms, got {actual:.0f} ms)",
        )

    def assert_response_header(self, response, header_name: str, expected,
                               action: str = None, contains: bool = False):
        """Assert a response header equals (or contains) an expected value (soft assertion)."""
        action = action or f"Response header '{header_name}'"
        actual = response.headers.get(header_name)
        if contains:
            self.validate_equals(
                actual=(actual is not None and str(expected) in actual),
                expected=True,
                action=f"{action} contains '{expected}' (got '{actual}')",
            )
        else:
            self.validate_equals(actual=actual, expected=expected, action=action)

    def load_test_api(self, method: str, url: str, requests_count: int = 20, concurrency: int = 5,
                      expected_status: int = None,
                      timeout: float = BaseConfig.DEFAULT_API_TIMEOUT, **kwargs):
        """
        Lightweight in-process load smoke check. NOT a replacement for k6/Locust/JMeter.
        Only the summary is attached to Allure (individual calls are not).
        """
        method_upper = method.upper()
        url = self._resolve_api_url(url)

        merged_headers = {**self.default_api_headers, **(kwargs.pop("headers", None) or {})}
        if merged_headers:
            kwargs["headers"] = merged_headers

        self._log(f"🚦 Load Test: {requests_count} requests @ concurrency={concurrency} "
                  f"→ {method_upper} {url}")

        def _one_call():
            start = time.time()
            try:
                # NOTE: use a fresh request per thread; Session is thread-safe for
                # separate requests but we avoid shared-state surprises under load.
                resp = requests.request(method_upper, url, timeout=timeout, **kwargs)
                return {"status": resp.status_code, "time_ms": (time.time() - start) * 1000, "error": None}
            except Exception as e:
                return {"status": None, "time_ms": (time.time() - start) * 1000, "error": str(e)}

        with allure.step(f"Load test: {requests_count}x {method_upper} {url} "
                         f"(concurrency={concurrency})"):
            results = []
            with ThreadPoolExecutor(max_workers=concurrency) as executor:
                futures = [executor.submit(_one_call) for _ in range(requests_count)]
                for future in as_completed(futures):
                    results.append(future.result())

            times = sorted(r["time_ms"] for r in results)
            errors = [r for r in results if r["error"] is not None]
            mismatches = [r for r in results
                          if expected_status is not None and r["status"] != expected_status]

            def _pct(p):
                if not times:
                    return None
                idx = min(len(times) - 1, max(0, int(round(p * (len(times) - 1)))))
                return round(times[idx], 2)

            summary = {
                "total_requests": requests_count,
                "concurrency": concurrency,
                "successful": len(results) - len(errors),
                "errors": len(errors),
                "min_ms": round(times[0], 2) if times else None,
                "avg_ms": round(sum(times) / len(times), 2) if times else None,
                "p95_ms": _pct(0.95),
                "max_ms": round(times[-1], 2) if times else None,
                "status_code_mismatches": len(mismatches),
            }

            allure.attach(json.dumps(summary, indent=2), name="Load Test Summary",
                          attachment_type=allure.attachment_type.JSON)
            self._log(f"🚦 Load Test Summary: {summary}")

            if errors:
                allure.attach("\n".join(e["error"] for e in errors[:20]),
                              name="Load Test Errors (first 20)",
                              attachment_type=allure.attachment_type.TEXT)

            if expected_status is not None:
                self.validate_equals(
                    actual=len(mismatches),
                    expected=0,
                    action=f"Load test {method_upper} {url} — requests NOT matching "
                           f"expected status {expected_status}",
                )

            return summary

    # ====================== Logging ======================
    def _log(self, message: str):
        timestamp = time.strftime("%H:%M:%S")
        formatted_msg = f"[🕛{timestamp}] {message}"
        self.logs.append(formatted_msg)
        self.logger.info(message)

    def log_info(self, info):
        self._log(f"🟦 Information: {info}")
        with allure.step(f"🟦 Information: {info}"):
            allure.attach(
                body=f"Information: {info}",
                name="Info details",
                attachment_type=allure.attachment_type.TEXT,
            )

    def log_unhandled_exception(self, error_details: str):
        if self.hard_failed:
            return
        self.hard_failed = True
        self.unhandled_error = error_details
        # Broken tests: mark every open parent step broken so the failure origin is obvious.
        self._mark_open_steps(Status.BROKEN, message=error_details)
        with allure.step("❗ Unhandled exception"):
            allure.attach(error_details, name="Unhandled exception details",
                          attachment_type=allure.attachment_type.TEXT)
            self.capture_testproof_screenshot(screenshot_description="UnhandledException")

    # ====================== Utility ======================
    def get_project_root(self,
                         markers=(".git", ".gitignore", "pytest.ini",
                                  "requirements.txt", "README.md")) -> Path:
        here = Path(__file__).resolve()
        for parent in [here, *here.parents]:
            for m in markers:
                if (parent / m).exists():
                    return parent
        return Path(__file__).resolve().parent