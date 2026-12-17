import allure
import pytest
from playwright.sync_api import expect
from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage

EXPECTED_TIMER_VALUE = "00:00:00"



@allure.epic("User Inyerface Game Flow")
@allure.feature("Session Timer")
@pytest.mark.unit_4
class TestSessionTimer:

    @allure.testcase("TC4", name="TC4")
    @allure.story("Timer initialization")
    @allure.title("Game Session - Timer Start and Increment")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "Verify that the session timer displays 00:00:00 "
        "during the first second after opening the game page."
    )
    def test_check_timer_initial_value(self, browser: Browser) -> None:

        with allure.step("Open the game page"):
            browser.open_url(TEST_APP_URL)

        with allure.step("Verify that the timer starts at 00:00:00"):
            timer = browser.page.locator("div.timer--white")
            expect(timer).to_be_visible()
            expect(timer).to_have_text(EXPECTED_TIMER_VALUE)

        with allure.step("Verify that the timer increments"):
            expect(timer).to_have_text("00:00:01", timeout=3000)
            expect(timer).to_have_text("00:00:02", timeout=3000)
