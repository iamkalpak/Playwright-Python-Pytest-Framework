"""
Demo: how each test outcome looks in Allure.

  * Soft fail -> several failed checks are collected; the test keeps running and
                 is marked FAILED at the end with every failure listed.
  * Hard fail -> bot.test_fail() stops the test immediately; later steps never run.
  * Skipped   -> static skip, runtime skip after a precondition check, and a skip
                 caused by pytest-dependency when the test it depends on failed.
  * Broken    -> the test stops on an unexpected error (not a failed check), shown
                 yellow in Allure instead of red.

The fail and broken tests do so ON PURPOSE. They carry the `demo` marker (no `ui`/`smoke`),
so the PCS/PMIS runs (`-m ui`) never pick them up; the Demo Tests CI workflow expects them.

Run:  pytest test/test_000_Framework_Demo/test_001_Allure_Outcomes.py --env=test
"""
import allure
import pytest

from config.base import BaseConfig
from pages.demo_bnb_admin_page import DemoBnbAdminPage

# Static labels (not set in a fixture) so skipped tests still get them; the
# `layer` label feeds the Testing pyramid chart configured in allurerc.mjs.
pytestmark = [
    pytest.mark.demo,
    allure.label("layer", "ui"),
    allure.parent_suite("Framework Demo"),
    allure.suite("Allure Outcomes"),
]

# The dependency-skip demo relies on test order and shared outcome, so keep these on one xdist worker.
CHAIN = "demo_allure_outcomes"



@allure.epic("Framework Demo")
@allure.feature("Allure Outcomes")
@allure.story("Soft fail")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Demo 01 | Test 01 | Soft fail: failed checks are collected and the test continues")
@allure.tag("demo", "soft-fail")
@pytest.mark.xdist_group(name=CHAIN)
def test_soft_fail_collects_failures_and_continues(bot, demo_agent):
    with allure.step("Agent | Check front page title (passes)"):
        bot.validate_is_in(member="Restful-booker-platform demo", container=demo_agent.title(),
                           action="Front page title")

    with allure.step("Agent | Check page URL scheme (fails on purpose, test continues)"):
        bot.validate_equals(actual=demo_agent.url.split(":")[0], expected="ftp",
                            action="Front page served over FTP (deliberate soft failure)")

    with allure.step("Agent | Check contact form is present (passes, proves the test kept running)"):
        bot.validate_equals(actual=demo_agent.locator("#contact").count() > 0, expected=True,
                            action="Contact section present")

    with allure.step("Agent | Check page language (fails on purpose)"):
        bot.validate_equals(actual=demo_agent.locator("html").get_attribute("lang"), expected="fr",
                            action="Page language is French (deliberate soft failure)")


@allure.epic("Framework Demo")
@allure.feature("Allure Outcomes")
@allure.story("Hard fail")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Demo 01 | Test 02 | Hard fail: admin login with a wrong password stops the test")
@allure.tag("demo", "hard-fail")
@pytest.mark.xdist_group(name=CHAIN)
@pytest.mark.dependency(name="test_hard_fail_stops_test")
def test_hard_fail_stops_test(bot, settings, demo_admin_login_page):
    admin = DemoBnbAdminPage(demo_admin_login_page, bot)

    with allure.step("Admin | Log in with a deliberately wrong password"):
        admin.login(settings.BNB_APP["users"]["default_bnb_admin"]["Username"], "deliberately-wrong-password")
        bot.validate_equals(actual=admin.is_login_error_shown(), expected=True,
                            action="'Invalid credentials' message shown")

    with allure.step("Admin | Verify dashboard is reached (hard fail if not)"):
        if not admin.is_logged_in(timeout_ms=5_000):
            # Critical precondition: nothing after this can work, so stop the test now.
            bot.test_fail("Admin dashboard not reached after login - stopping test (deliberate hard failure)")

    with allure.step("Admin | Open Messages (never runs)"):
        admin.open_messages()


@allure.epic("Framework Demo")
@allure.feature("Allure Outcomes")
@allure.story("Skipped")
@allure.title("Demo 01 | Test 03 | Skipped: depends on the hard-fail test")
@allure.tag("demo", "skipped")
@pytest.mark.xdist_group(name=CHAIN)
@pytest.mark.dependency(depends=["test_hard_fail_stops_test"])
def test_skipped_because_dependency_failed(bot, demo_admin):
    # pytest-dependency skips this before it starts, because test_hard_fail_stops_test failed.
    DemoBnbAdminPage(demo_admin, bot).open_messages()


@allure.epic("Framework Demo")
@allure.feature("Allure Outcomes")
@allure.story("Skipped")
@allure.title("Demo 01 | Test 04 | Skipped: static skip marker")
@allure.tag("demo", "skipped")
@pytest.mark.xdist_group(name=CHAIN)
@pytest.mark.skip(reason="Feature not yet delivered in this release (static skip demo)")
def test_skipped_static_marker(bot):
    pass


@allure.epic("Framework Demo")
@allure.feature("Allure Outcomes")
@allure.story("Skipped")
@allure.title("Demo 01 | Test 05 | Skipped: precondition checked at runtime")
@allure.tag("demo", "skipped")
@pytest.mark.xdist_group(name=CHAIN)
def test_skipped_at_runtime(bot, demo_agent):
    with allure.step("Check precondition: mobile viewport (<= 768px)"):
        if BaseConfig.VIEWPORT_WIDTH > 768:
            pytest.skip(f"Mobile layout check needs VIEWPORT_WIDTH <= 768 (current: {BaseConfig.VIEWPORT_WIDTH})")

    with allure.step("Agent | Check mobile navigation toggle is shown"):
        bot.validate_equals(actual=demo_agent.locator(".navbar-toggler").first.is_visible(), expected=True,
                            action="Mobile navigation toggle visible")


@allure.epic("Framework Demo")
@allure.feature("Allure Outcomes")
@allure.story("Broken")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Demo 01 | Test 06 | Broken: an unexpected error stops the test (shown yellow)")
@allure.tag("demo", "broken")
@pytest.mark.xdist_group(name=CHAIN)
def test_broken_unexpected_error(bot, demo_agent):
    # Allure marks a test BROKEN (yellow) when it stops on an exception other than a failed
    # check, e.g. a page element that no longer exists. A failed check (AssertionError, or
    # bot.test_fail) is FAILED (red) instead. This test breaks ON PURPOSE.
    with allure.step("Agent | Check front page loaded (passes)"):
        bot.validate_is_in(member="Restful-booker-platform demo", container=demo_agent.title(),
                           action="Front page title", capture_on_pass=False)

    with allure.step("Agent | Open the booking calendar (element does not exist, raises TimeoutError)"):
        # Raw Playwright call with a short timeout so the demo breaks in seconds; the BasePage
        # wrappers would wait the full DEFAULT_TIMEOUT first.
        demo_agent.locator("#booking-calendar-that-does-not-exist").click(timeout=3_000)

    with allure.step("Agent | Pick check-in date (never runs)"):
        pass
