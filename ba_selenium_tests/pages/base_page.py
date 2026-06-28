from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator, timeout=10):
        """Wait for an element to be present and return it."""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def click(self, locator, timeout=10):
        """Wait for an element to be clickable and click it. Falls back to JS click if intercepted."""
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator, timeout=10):
        """Wait for an element to be visible and return its text."""
        element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        return element.text

    def wait_for_url_contains(self, text, timeout=10):
        """Wait until the current URL contains the specified text."""
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )

    def get_current_url(self):
        """Return the current browser URL."""
        return self.driver.current_url
