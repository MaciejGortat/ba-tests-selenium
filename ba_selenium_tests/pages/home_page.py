from selenium.webdriver.common.by import By
from ba_selenium_tests.pages.base_page import BasePage

class HomePage(BasePage):
    URL = "https://blekitna-armia.pl/"
    
    # Locators
    HEADER = (By.TAG_NAME, "h1")
    DESKTOP_PANEL_BUTTON = (By.XPATH, "//div[contains(@class, 'md:flex')]//a[@href='/panel']")

    def load(self):
        """Navigate to the home page URL."""
        self.driver.get(self.URL)

    def get_header_text(self):
        """Retrieve the text of the main header."""
        return self.get_text(self.HEADER)

    def click_desktop_panel_button(self):
        """Click the desktop panel button and wait for the panel URL transition."""
        self.click(self.DESKTOP_PANEL_BUTTON)
        self.wait_for_url_contains("/panel")
