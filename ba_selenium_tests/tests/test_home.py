import time
from ba_selenium_tests.pages.home_page import HomePage

def test_check_main_header(driver):
    """Verify that the landing page has the correct main H1 header text."""
    home_page = HomePage(driver)
    home_page.load()
    assert home_page.get_header_text() == "Błękitna Armia"

def test_click_panel_button_desktop(driver):
    """Verify that clicking the Desktop Panel link navigates to the /panel page."""
    home_page = HomePage(driver)
    home_page.load()
    home_page.click_desktop_panel_button()
    assert "/panel" in home_page.get_current_url()

def test_faq_accordion_interaction(driver):
    """Verify that FAQ items expand and collapse correctly upon clicking."""
    home_page = HomePage(driver)
    home_page.load()

    # Initially, the first FAQ item should be closed (open attribute is not present)
    assert not home_page.is_faq_item_open(0)

    # Click to open the first FAQ item
    home_page.toggle_faq_item(0)
    assert home_page.is_faq_item_open(0)

    # Click to close it again
    home_page.toggle_faq_item(0)
    assert not home_page.is_faq_item_open(0)

def test_mobile_menu_responsiveness(driver):
    """Verify that the mobile hamburger menu opens and closes correctly on smaller viewports."""
    home_page = HomePage(driver)
    home_page.load()

    # Open mobile menu
    home_page.open_mobile_menu()
    time.sleep(1)  # Allow transition animation to finish
    assert home_page.is_mobile_menu_visible()

    # Close mobile menu
    home_page.close_mobile_menu()
    time.sleep(1)  # Allow transition animation to finish
    assert not home_page.is_mobile_menu_visible()

def test_discord_invite_links(driver):
    """Verify that all Discord buttons contain valid Discord invite links."""
    home_page = HomePage(driver)
    home_page.load()

    invite_urls = home_page.get_discord_invite_urls()
    assert len(invite_urls) > 0, "No Discord invite buttons found on the home page"
    
    for url in invite_urls:
        assert "discord" in url, f"Link '{url}' does not appear to be a Discord invite link"

def test_gallery_navigation(driver):
    """Verify that clicking the next arrow in the gallery navigates to the next slide."""
    home_page = HomePage(driver)
    home_page.load()

    # Verify initial active slide
    initial_label = home_page.get_active_slide_label()
    assert initial_label == "Go to Slide 1"

    # Go to next slide
    home_page.click_next_gallery_slide()
    time.sleep(1)  # Allow slide transition to finish

    # Verify active slide changed
    new_label = home_page.get_active_slide_label()
    assert new_label == "Go to Slide 2"
