import allure

from services.orchestrator import BasePage


class DemoBnbHomePage(BasePage):
    """Restful-Booker Platform public front page: the guest / "agent" side of the demo."""

    # ----- Locators -----
    CONTACT_NAME = "#name"
    CONTACT_EMAIL = "#email"
    CONTACT_PHONE = "#phone"
    CONTACT_SUBJECT = "#subject"
    CONTACT_MESSAGE = "#description"
    CONTACT_SUBMIT = "#contact button:has-text('Submit')"
    CONTACT_SUCCESS_HEADING = "#contact h3:has-text('Thanks for getting in touch')"
    CONTACT_SUCCESS_SUBJECT = "#contact p[style*='bold']"
    CONTACT_ERROR_ALERT = "#contact .alert-danger"

    # ----- Actions -----
    def open(self, url: str) -> "DemoBnbHomePage":
        self.goto(url)
        self.page.locator(self.CONTACT_NAME).wait_for(state="visible")
        return self

    def submit_contact_enquiry(self, enquiry: dict) -> "DemoBnbHomePage":
        with allure.step(f"Submit contact enquiry '{enquiry['Subject']}'"):
            self.fill(self.CONTACT_NAME, enquiry["Name"], "Contact name")
            self.fill(self.CONTACT_EMAIL, enquiry["Email"], "Contact email")
            self.fill(self.CONTACT_PHONE, enquiry["Phone"], "Contact phone")
            self.fill(self.CONTACT_SUBJECT, enquiry["Subject"], "Contact subject")
            self.fill(self.CONTACT_MESSAGE, enquiry["Message"], "Contact message")
            self.click(self.CONTACT_SUBMIT, "Submit enquiry button")
        return self

    def get_contact_confirmation(self, timeout_ms: int = 15_000) -> dict:
        """Returns {'heading', 'subject'} from the thank-you card, or {} if it never appeared."""
        try:
            self.page.locator(self.CONTACT_SUCCESS_HEADING).wait_for(state="visible", timeout=timeout_ms)
        except Exception:
            errors = self.page.locator(self.CONTACT_ERROR_ALERT)
            if errors.count():
                self.log.warning(f"Contact form rejected: {errors.first.inner_text()}")
            return {}
        return {
            "heading": self.get_text(self.CONTACT_SUCCESS_HEADING, "Confirmation heading").strip(),
            "subject": self.get_text(self.CONTACT_SUCCESS_SUBJECT, "Confirmed subject").strip(),
        }
