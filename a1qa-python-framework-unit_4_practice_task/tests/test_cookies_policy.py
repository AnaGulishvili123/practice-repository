import allure
import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage


@allure.epic("User Inyerface Legal")
@allure.feature("Cookies Policy")
@pytest.mark.unit_4
class TestCookiesPolicy:

    @allure.testcase("TC3", name="TC3")
    @allure.story("Dismiss cookies banner")
    @allure.title("Cookies Consent - Dismiss Cookies Banner")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description(
        "Verify that the cookies banner disappears when the user "
        "clicks the 'Not really, no' button."
    )
    def test_dismiss_cookies_banner(self, browser: Browser) -> None:

        with allure.step("Open the game page"):
            browser.open_url(TEST_APP_URL)

        with allure.step("Wait for the cookies banner to appear"):
            cookies_form = MainPage(browser.page).cookies_form
            cookies_form.wait_for_page_to_load()

        with allure.step("Verify that the cookies banner is displayed"):
            assert cookies_form.is_page_open()

        with allure.step("Click the 'Not really, no' button"):
            cookies_form.click_accept_cookies_button()

        with allure.step("Verify that the cookies banner is dismissed"):
            assert not cookies_form.is_page_open()