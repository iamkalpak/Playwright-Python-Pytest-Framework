import allure

from services.orchestrator import BasePage


class DemoBnbAdminPage(BasePage):
    """Restful-Booker Platform admin portal (/admin): login and the Messages inbox."""

    # ----- Locators -----
    USERNAME_INPUT = "#username"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#doLogin"
    LOGIN_ERROR_ALERT = ".alert:has-text('Invalid credentials')"
    MESSAGES_NAV_LINK = "a.nav-link[href='/admin/message']"
    MESSAGE_ROW_BY_SUBJECT = "//div[contains(@class,'detail')][.//p[normalize-space()='{subject}']]"
    MESSAGE_MODAL = "[data-testid='message']"
    MESSAGE_MODAL_CLOSE = "[data-testid='message'] button:has-text('Close')"

    # ----- Helpers -----
    def _wait_visible(self, selector: str, timeout_ms: int) -> bool:
        # Locator.is_visible() does not wait, so poll with wait_for instead.
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout_ms)
            return True
        except Exception:
            return False

    def _message_row(self, subject: str) -> str:
        return self.MESSAGE_ROW_BY_SUBJECT.format(subject=subject)

    # ----- Login -----
    def open_login(self, url: str) -> "DemoBnbAdminPage":
        self.goto(url)
        self.page.locator(self.USERNAME_INPUT).wait_for(state="visible")
        return self

    def login(self, username: str, password: str) -> "DemoBnbAdminPage":
        with allure.step("Admin | Log in"):
            self.fill(self.USERNAME_INPUT, username, "Admin username", mask=True)
            self.fill(self.PASSWORD_INPUT, password, "Admin password", mask=True)
            self.click(self.LOGIN_BUTTON, "Admin login button")
        return self

    def is_logged_in(self, timeout_ms: int = 15_000) -> bool:
        # The Logout button is rendered even on the login screen, so use the admin nav instead.
        return self._wait_visible(self.MESSAGES_NAV_LINK, timeout_ms)

    def is_login_error_shown(self, timeout_ms: int = 10_000) -> bool:
        return self._wait_visible(self.LOGIN_ERROR_ALERT, timeout_ms)

    # ----- Messages inbox -----
    def open_messages(self) -> "DemoBnbAdminPage":
        self.click(self.MESSAGES_NAV_LINK, "Messages menu")
        self.page.wait_for_url("**/admin/message")
        return self

    def is_message_listed(self, subject: str, timeout_ms: int = 15_000) -> bool:
        return self._wait_visible(self._message_row(subject), timeout_ms)

    def read_message(self, subject: str) -> dict:
        """Opens the message and returns {'From', 'Phone', 'Email', 'Body'} parsed from the detail modal."""
        with allure.step(f"Admin | Open message '{subject}'"):
            self.click(f"({self._message_row(subject)}//p)[1]", f"Message row '{subject}'")
            text = self.get_text(self.MESSAGE_MODAL, "Message detail")
        details = {"Body": text}
        for line in text.splitlines():
            key, sep, value = line.partition(":")
            if sep and key.strip() in ("From", "Phone", "Email"):
                details[key.strip()] = value.strip()
        return details

    def close_message(self) -> "DemoBnbAdminPage":
        self.click(self.MESSAGE_MODAL_CLOSE, "Close message")
        return self

    def delete_message(self, subject: str) -> "DemoBnbAdminPage":
        self.click(f"{self._message_row(subject)}//*[starts-with(@data-testid,'DeleteMessage')]",
                   f"Delete message '{subject}'")
        return self

    def is_message_removed(self, subject: str, timeout_ms: int = 10_000) -> bool:
        try:
            self.page.locator(self._message_row(subject)).wait_for(state="detached", timeout=timeout_ms)
            return True
        except Exception:
            return False
