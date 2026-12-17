"""
Demo: two windows open at the same time, 1 agent + 1 admin.

  Window 1 (demo_agent) : guest on the public B&B site sends a contact enquiry.
  Window 2 (demo_admin) : B&B admin finds the same enquiry in the Messages inbox,
                          checks every field, then deletes it (clean-up).

Run:  pytest test/test_000_Framework_Demo/test_002_Agent_Admin_Multi_Window.py --env=test
"""
import allure
import pytest

from data_constructor.data_factory import get_variant
from pages.demo_bnb_admin_page import DemoBnbAdminPage
from pages.demo_bnb_home_page import DemoBnbHomePage

# Static labels (not set in a fixture) so skipped tests still get them; the
# `layer` label feeds the Testing pyramid chart configured in allurerc.mjs.
pytestmark = [
    pytest.mark.demo, pytest.mark.multi_app,
    allure.label("layer", "e2e"),
    allure.parent_suite("Framework Demo"),
    allure.suite("Agent and Admin Multi-Window"),
]



@allure.epic("Framework Demo")
@allure.feature("Multi-Window")
@allure.story("Create as agent, verify as admin")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Demo 02 | Test 01 | Agent sends an enquiry, admin verifies it in the inbox")
@allure.tag("demo", "multi-window")
@pytest.mark.dependency(name="test_agent_creates_admin_verifies")
def test_agent_creates_admin_verifies(bot, runtime_data_store, demo_agent, demo_admin):
    # Both fixtures have already opened their own browser context: two windows side by side.
    agent_home = DemoBnbHomePage(demo_agent, bot)
    admin = DemoBnbAdminPage(demo_admin, bot)
    enquiry = get_variant("DemoContactEnquiry")["Demo Contact Enquiry"]
    runtime_data_store.set(["Contact Enquiry"], {"Subject": enquiry["Subject"]})

    with allure.step("Agent | Send a contact enquiry"):
        agent_home.submit_contact_enquiry(enquiry)
        confirmation = agent_home.get_contact_confirmation()
        bot.validate_equals(actual=bool(confirmation), expected=True,
                            action="Agent sees the thank-you confirmation", screenshot_page=demo_agent)
        if not confirmation:
            bot.test_fail("Enquiry was not accepted - nothing for the admin to verify", screenshot_page=demo_agent)
        bot.validate_equals(actual=confirmation["subject"], expected=enquiry["Subject"],
                            action="Confirmation repeats the enquiry subject", screenshot_page=demo_agent)

    with allure.step("Admin | Find the enquiry in the Messages inbox"):
        admin.open_messages()
        listed = admin.is_message_listed(enquiry["Subject"])
        bot.validate_equals(actual=listed, expected=True,
                            action="Enquiry is listed in the admin inbox", screenshot_page=demo_admin)
        if not listed:
            bot.test_fail(f"Enquiry '{enquiry['Subject']}' not found in admin inbox", screenshot_page=demo_admin)

    with allure.step("Admin | Verify the enquiry details"):
        details = admin.read_message(enquiry["Subject"])
        bot.validate_equals(actual=details.get("From"), expected=enquiry["Name"],
                            action="Sender name matches", screenshot_page=demo_admin)
        bot.validate_equals(actual=details.get("Email"), expected=enquiry["Email"],
                            action="Sender email matches", capture_on_pass=False)
        bot.validate_equals(actual=details.get("Phone"), expected=enquiry["Phone"],
                            action="Sender phone matches", capture_on_pass=False)
        bot.validate_is_in(member=enquiry["Subject"], container=details["Body"],
                           action="Subject shown in message detail", capture_on_pass=False)
        bot.validate_is_in(member=enquiry["Message"], container=details["Body"],
                           action="Message text shown in message detail", capture_on_pass=False)
        admin.close_message()

    with allure.step("Admin | Delete the enquiry (clean-up)"):
        admin.delete_message(enquiry["Subject"])
        bot.validate_equals(actual=admin.is_message_removed(enquiry["Subject"]), expected=True,
                            action="Enquiry removed from the admin inbox", screenshot_page=demo_admin)


@allure.epic("Framework Demo")
@allure.feature("Multi-Window")
@allure.story("Screenshots of both windows")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Demo 02 | Test 02 | Both windows in one test: each validation captures agent + admin screenshots")
@allure.tag("demo", "multi-window", "screenshots")
def test_both_windows_captured_on_validation(bot, demo_agent, demo_admin):
    # screenshot_page is left at its default (False), so every validation screenshots
    # ALL open windows: one PNG for demo_agent and one for demo_admin.
    agent_home = DemoBnbHomePage(demo_agent, bot)
    admin = DemoBnbAdminPage(demo_admin, bot)
    enquiry = get_variant("DemoContactEnquiry")["Demo Contact Enquiry"]

    with allure.step("Agent + Admin | Both windows are open and ready"):
        bot.validate_equals(actual=demo_agent.locator(DemoBnbHomePage.CONTACT_NAME).is_visible(), expected=True,
                            action="Agent window shows the contact form")
        bot.validate_equals(actual=admin.is_logged_in(), expected=True,
                            action="Admin window is logged in")

    with allure.step("Agent | Send a contact enquiry"):
        agent_home.submit_contact_enquiry(enquiry)
        confirmation = agent_home.get_contact_confirmation()
        if not confirmation:
            bot.test_fail("Enquiry was not accepted - nothing for the admin to verify")

    with allure.step("Admin | Open the enquiry while the agent confirmation is still on screen"):
        admin.open_messages()
        if not admin.is_message_listed(enquiry["Subject"]):
            bot.test_fail(f"Enquiry '{enquiry['Subject']}' not found in admin inbox")
        details = admin.read_message(enquiry["Subject"])
        # Screenshot pair: agent thank-you card + admin message detail, side by side in Allure.
        bot.validate_equals(actual=details.get("From"), expected=enquiry["Name"],
                            action="Admin sees the sender the agent submitted")
        admin.close_message()

    with allure.step("Admin | Delete the enquiry (clean-up)"):
        admin.delete_message(enquiry["Subject"])
        bot.validate_equals(actual=admin.is_message_removed(enquiry["Subject"]), expected=True,
                            action="Enquiry removed from the admin inbox")


@allure.epic("Framework Demo")
@allure.feature("Multi-Window")
@allure.story("Screenshots of both windows")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Demo 02 | Test 03 | Failing validation captures screenshots of both windows (fails on purpose)")
@allure.tag("demo", "multi-window", "screenshots", "soft-fail")
def test_both_windows_captured_on_failure(bot, demo_agent, demo_admin):
    # Fails ON PURPOSE: the admin-side check uses a wrong expected value. The failed
    # validation attaches a screenshot of BOTH windows, and because it is a soft failure
    # the test carries on and still cleans up the enquiry it created.
    agent_home = DemoBnbHomePage(demo_agent, bot)
    admin = DemoBnbAdminPage(demo_admin, bot)
    enquiry = get_variant("DemoContactEnquiry")["Demo Contact Enquiry"]

    with allure.step("Agent | Send a contact enquiry"):
        agent_home.submit_contact_enquiry(enquiry)
        if not agent_home.get_contact_confirmation():
            bot.test_fail("Enquiry was not accepted - nothing for the admin to verify")

    with allure.step("Admin | Open the enquiry"):
        admin.open_messages()
        if not admin.is_message_listed(enquiry["Subject"]):
            bot.test_fail(f"Enquiry '{enquiry['Subject']}' not found in admin inbox")
        details = admin.read_message(enquiry["Subject"])

    with allure.step("Admin | Verify sender email (fails on purpose, both windows captured)"):
        bot.validate_equals(actual=details.get("Email"), expected="someone.else@example.com",
                            action="Sender email matches a different address (deliberate failure)")
        admin.close_message()

    with allure.step("Admin | Delete the enquiry (clean-up still runs after the soft failure)"):
        admin.delete_message(enquiry["Subject"])
        bot.validate_equals(actual=admin.is_message_removed(enquiry["Subject"]), expected=True,
                            action="Enquiry removed from the admin inbox", capture_on_pass=False)
