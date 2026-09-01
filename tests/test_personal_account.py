from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import BASE_URL
from helpers import register_and_login
from locators import MainPageLocators, PersonalAccountLocators


class TestPersonalAccount:
    def test_transition_to_personal_account(self, driver, user_name, user_login, user_password):
        """Переход в личный кабинет по кнопке «Личный кабинет»."""
        register_and_login(driver, user_name, user_login, user_password)
        driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.url_contains("/account"))
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
        )
        assert "/account" in driver.current_url

    def test_transition_from_account_to_constructor_by_logo(
        self, driver, user_name, user_login, user_password
    ):
        """Переход из личного кабинета в конструктор по клику на логотип."""
        register_and_login(driver, user_name, user_login, user_password)
        driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*MainPageLocators.LOGO).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))
        assert driver.current_url == BASE_URL + "/"

    def test_transition_from_account_to_constructor_by_button(
        self, driver, user_name, user_login, user_password
    ):
        """Переход из личного кабинета в конструктор по кнопке «Конструктор»."""
        register_and_login(driver, user_name, user_login, user_password)
        driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*MainPageLocators.CONSTRUCTOR_LINK).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))
        assert driver.current_url == BASE_URL + "/"

    def test_logout_from_personal_account(self, driver, user_name, user_login, user_password):
        """Выход из аккаунта по кнопке «Выход» в личном кабинете."""
        register_and_login(driver, user_name, user_login, user_password)
        driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*PersonalAccountLocators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.url_contains("/login"))
        assert "/login" in driver.current_url
