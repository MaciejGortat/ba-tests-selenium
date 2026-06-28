from ba_selenium_tests.pages.home_page import HomePage

def test_check_main_header(driver):
    home_page = HomePage(driver)
    home_page.load()
    assert home_page.get_header_text() == "Błękitna Armia"

def test_click_panel_button_desktop(driver):
    home_page = HomePage(driver)
    home_page.load()
    home_page.click_desktop_panel_button()
    assert "/panel" in home_page.get_current_url()