from services.orchestrator import BasePage

class HomePage(BasePage):
    URL = "https://automationteststore.com/"

    # Locators
    LOGO          = "img[title='Online Store Test Automation Site']"
    LOGIN_LINK    = "a[href*='account/login']"
    SEARCH_BOX    = "input[name='filter_name']"
    SEARCH_BUTTON = "button.btn.btn-default.btn-sm"

    def open(self):
        self.goto(self.URL)
        return self

    def go_to_login(self):
        self.click(self.LOGIN_LINK, "Login or Register link")
        return self

    def search(self, term: str):
        self.fill(self.SEARCH_BOX, term, "Search box")
        self.click(self.SEARCH_BUTTON, "Search button")
        return self

    def is_logo_visible(self) -> bool:
        return self.is_visible(self.LOGO, "Store logo")