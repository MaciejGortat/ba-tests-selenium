from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_check_main_header(driver):
    driver.get("https://blekitna-armia.pl/")
    header = driver.find_element(By.TAG_NAME, "h1")
    assert header.text == "Błękitna Armia"

def test_click_panel_button_desktop(driver):
    driver.get("https://blekitna-armia.pl/")
    desktop_panel_locator = (By.XPATH, "//div[contains(@class, 'md:flex')]//a[@href='/panel']")
    wait = WebDriverWait(driver, 10)
    panel_link = wait.until(EC.element_to_be_clickable(desktop_panel_locator))
    panel_link.click()
    wait.until(EC.url_contains("/panel"))
    assert "/panel" in driver.current_url