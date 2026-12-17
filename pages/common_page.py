from services.orchestrator import BasePage
from pages.locators import GlobalLocators

class CommonPage(BasePage):
    """
    Shared UI elements present on every page after login —
    user badge, global nav, toasts, etc.
    """

    # ----- Locators (page-specific) -----


    # ----- Actions -----
    def is_user_badge_visible(self) -> bool:
        try:
            self.page.locator(GlobalLocators.USER_BADGE).first.wait_for(
                state="visible", timeout=15_000
            )
            return True
        except Exception:
            return False

    def click_user_badge(self):
        self.page.locator(GlobalLocators.USER_BADGE).first.click()