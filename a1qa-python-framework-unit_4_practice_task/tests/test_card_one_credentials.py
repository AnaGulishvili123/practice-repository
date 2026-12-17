from dataclasses import replace

import allure
import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from models.registration_creds import RegistrationCreds
from pages.main_page import MainPage
from pages.sign_up_form import SignUpForm

FIRST_CARD_INDICATOR = "1 / 4"
SECOND_CARD_INDICATOR = "2 / 4"


@allure.epic("User Inyerface Registration")
@allure.feature("Card 1 - Credentials")
@pytest.mark.unit_4
class TestCardOneCredentials:

    @allure.testcase("TC1", name="TC1")
    @allure.story("Password policy")
    @allure.title("Registration - Card 1 Password Policy Compliance")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "Verify that a password meeting the password policy allows "
        "the user to proceed to the second registration card."
    )
    def test_check_password_policy_compliance(
        self,
        browser: Browser,
        first_card_creds: RegistrationCreds,
    ) -> None:

        with allure.step("Open the game page"):
            browser.open_url(TEST_APP_URL)
            main_page = MainPage(browser.page)
            sign_up_form = main_page.sign_up_form
            interests_form = main_page.interests_form

        with allure.step("Verify that the first registration card is displayed"):
            sign_up_form.wait_for_page_to_load()
            assert sign_up_form.get_page_indicator_text() == FIRST_CARD_INDICATOR

        with allure.step("Fill in registration credentials"):
            self._fill_credentials(sign_up_form, first_card_creds)

        with allure.step("Click the Next button"):
            sign_up_form.click_next_button()

        with allure.step("Verify that the second registration card is displayed"):
            assert interests_form.is_interests_title_displayed(), "Interests card should be displayed"
            assert interests_form.get_page_indicator_text() == SECOND_CARD_INDICATOR

    @allure.testcase("TC2", name="TC2")
    @allure.story("Email domain extension")
    @allure.title("Registration - Card 1 Email Domain Extensions")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description(
        "Verify that each supported email domain extension allows "
        "the user to proceed to the second registration card."
    )
    def test_check_email_domain_extensions(
        self,
        browser: Browser,
        second_card_creds: RegistrationCreds,
        domains: tuple[str, ...],
    ) -> None:

        for domain in domains:
            with allure.step(f"Verify email domain extension {domain}"):

                with allure.step("Open the game page"):
                    browser.open_url(TEST_APP_URL)
                    main_page = MainPage(browser.page)
                    sign_up_form = main_page.sign_up_form
                    interests_form = main_page.interests_form

                with allure.step("Verify that the first registration card is displayed"):
                    sign_up_form.wait_for_page_to_load()
                    assert sign_up_form.get_page_indicator_text() == FIRST_CARD_INDICATOR

                with allure.step("Fill in registration credentials"):
                    creds = replace(second_card_creds, domain_extension=domain)
                    self._fill_credentials(sign_up_form, creds)

                with allure.step("Click the Next button"):
                    sign_up_form.click_next_button()

                with allure.step("Verify that the second registration card is displayed"):
                    assert interests_form.is_interests_title_displayed(), "Interests card should be displayed"
                    assert interests_form.get_page_indicator_text() == SECOND_CARD_INDICATOR

    @staticmethod
    def _fill_credentials(sign_up_form: SignUpForm, creds: RegistrationCreds) -> None:

        with allure.step("Enter the password"):
            sign_up_form.type_password(creds.password)

        with allure.step("Enter the email name and domain"):
            sign_up_form.type_email(creds.email_name)
            sign_up_form.type_domain(creds.email_domain)

        with allure.step("Select the email domain extension"):
            sign_up_form.select_domain(creds.domain_extension)

        with allure.step("Accept the Terms and Conditions"):
            sign_up_form.accept_terms_conditions()