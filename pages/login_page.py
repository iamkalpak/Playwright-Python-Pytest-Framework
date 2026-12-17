import allure

from pages.common_page import CommonPage
from pages.locators import GlobalLocators
from services.orchestrator import BasePage

class LoginPage(BasePage):
    """
        Low-level interactions with the Login screen.
    """

    # ----- Locators (page-specific) -----
    PCS_HEADER_MSG = GlobalLocators.PCS_HEADER_MSG
    # USERNAME_INPUT = "//input[@type='email']"
    USERNAME_INPUT = "//input[@placeholder='Email*']"
    PASSWORD_INPUT = "//input[@type='password']"
    LOGIN_BUTTON = "//button[normalize-space()='Login']"

    # Field-level error indicators
    USERNAME_FIELD_ERROR = "//span[@data-test='username-error']"
    PASSWORD_FIELD_ERROR = "//span[@data-test='password-error']"

    # ----- Actions -----
    # ============================================================
    # Atomic ACTIONS
    # ============================================================
    def is_pcs_header_visible(self) -> bool:
        return self.is_visible(self.PCS_HEADER_MSG, "PCS header message")

    def enter_username(self, username: str) -> "LoginPage":
        self.fill(self.USERNAME_INPUT, username, "Username field")
        return self

    def enter_password(self, password: str) -> "LoginPage":
        self.fill(self.PASSWORD_INPUT, password, "Password field", mask=True)
        return self

    def click_login_button(self) -> "LoginPage":
        self.click(self.LOGIN_BUTTON, "Login button")
        return self

    def clear_username(self) -> "LoginPage":
        self.fill(self.USERNAME_INPUT, "", "Clear username")
        return self

    def clear_password(self) -> "LoginPage":
        self.fill(self.PASSWORD_INPUT, "", "Clear password")
        return self

    # ============================================================
    # Atomic QUERIES (used by negative-path flows)
    # ============================================================
    def is_login_button_enabled(self) -> bool:
        return self.is_enabled(self.LOGIN_BUTTON, "Login button")

    def is_username_field_error_visible(self, timeout: int = 3_000) -> bool:
        return self.is_visible(self.USERNAME_FIELD_ERROR, "Username field error", timeout=timeout)

    def is_password_field_error_visible(self, timeout: int = 3_000) -> bool:
        return self.is_visible(self.PASSWORD_FIELD_ERROR, "Password field error", timeout=timeout)

    # ============================================================
    # ✅ POSITIVE FLOWS
    # ============================================================
    @allure.step("Flow | Login successfully as '{username}'")
    def login_successfully(self, username: str, password: str) -> CommonPage:
        """
        Happy-path login. Returns a CommonPage once the user badge is visible.
        Hard-fails the test if the badge never appears.
        """
        self.bot.log_info(f"Attempting login as '{username}'")

        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

        common = CommonPage(self.page, self.bot)
        if not common.is_user_badge_visible():
            self.bot.test_fail(
                f"Login failed for user '{username}' — user badge never appeared."
            )
        self.bot.log_info(f"✅ Login successful for '{username}'")
        return common

    # ============================================================
    # ❌ NEGATIVE FLOWS
    # ============================================================
    @allure.step("Flow | Submit login with empty username")
    def submit_with_empty_username(self, password: str) -> bool:
        """Submit the login form without a username. Returns True if field-level error appears."""
        self.clear_username()
        self.enter_password(password)
        self.click_login_button()
        return self.is_username_field_error_visible()

    @allure.step("Flow | Submit login with empty password")
    def submit_with_empty_password(self, username: str) -> bool:
        """Submit the login form without a password. Returns True if field-level error appears."""
        self.enter_username(username)
        self.clear_password()
        self.click_login_button()
        return self.is_password_field_error_visible()

    @allure.step("Flow | Verify login button state for empty form")
    def is_login_disabled_on_empty_form(self) -> bool:
        """Some apps disable the Login button until both fields are filled."""
        self.clear_username()
        self.clear_password()
        return not self.is_login_button_enabled()