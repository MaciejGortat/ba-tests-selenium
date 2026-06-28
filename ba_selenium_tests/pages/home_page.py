from selenium.webdriver.common.by import By
from ba_selenium_tests.pages.base_page import BasePage

class HomePage(BasePage):
    URL = "https://blekitna-armia.pl/"
    
    # Locators
    HEADER = (By.TAG_NAME, "h1")
    DESKTOP_PANEL_BUTTON = (By.XPATH, "//div[contains(@class, 'md:flex')]//a[@href='/panel']")
    
    # FAQ Locators
    FAQ_ITEMS = (By.CSS_SELECTOR, "details")
    FAQ_SUMMARIES = (By.CSS_SELECTOR, "details summary")
    
    # Discord Locators
    DISCORD_BUTTONS = (By.CSS_SELECTOR, "a[href*='discord.gg'], a[href*='discord.com']")
    
    # Mobile Menu Locators
    MOBILE_MENU_OPEN_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Open menu']")
    MOBILE_MENU_CLOSE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Close menu']")
    MOBILE_MENU_PANEL = (By.XPATH, "//button[@aria-label='Close menu']/ancestor::div[contains(@class, 'z-50')]")
    
    # Gallery Locators
    GALLERY_NEXT_BUTTON = (By.CSS_SELECTOR, "button.image-gallery-right-nav")
    GALLERY_ACTIVE_SLIDE = (By.CSS_SELECTOR, "div.image-gallery-slide.image-gallery-center")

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

    def toggle_faq_item(self, index):
        """Click on the summary of the FAQ item at the specified index."""
        locator = (By.XPATH, f"(//details/summary)[{index + 1}]")
        self.click(locator)

    def is_faq_item_open(self, index):
        """Check if the FAQ item at the specified index has the 'open' attribute."""
        items = self.driver.find_elements(*self.FAQ_ITEMS)
        return items[index].get_attribute("open") is not None

    def get_discord_invite_urls(self):
        """Get the href attributes from the Discord buttons on the page."""
        buttons = self.driver.find_elements(*self.DISCORD_BUTTONS)
        return [btn.get_attribute("href") for btn in buttons]

    def open_mobile_menu(self):
        """Resize the window to mobile width and open the mobile sidebar menu."""
        self.driver.set_window_size(375, 812)
        self.click(self.MOBILE_MENU_OPEN_BUTTON)

    def close_mobile_menu(self):
        """Click the close button on the mobile sidebar menu."""
        self.click(self.MOBILE_MENU_CLOSE_BUTTON)

    def is_mobile_menu_visible(self):
        """Verify if the mobile menu panel is visible by checking its CSS class."""
        panel = self.find_element(self.MOBILE_MENU_PANEL)
        classes = panel.get_attribute("class")
        # In Tailwind, translate-x-full means offscreen (hidden), translate-x-0 means visible
        return "translate-x-0" in classes or "translate-x-full" not in classes

    def click_next_gallery_slide(self):
        """Click the next button in the image gallery."""
        self.click(self.GALLERY_NEXT_BUTTON)

    def get_active_slide_label(self):
        """Get the aria-label of the currently active slide."""
        slide = self.find_element(self.GALLERY_ACTIVE_SLIDE)
        return slide.get_attribute("aria-label")
