from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import SHORT_PASSWORD
from helpers import open_main_page
from locators import LoginPageLocators, MainPageLocators, RegistrationPageLocators


class TestRegistration:
    def test_successful_registration(self, driver, user_name, user_login, user_password):
        """Успешная регистрация: имя не пустое, email в формате login@domain, пароль >= 6 символов."""
        open_main_page(driver)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
        )
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(user_name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(user_login)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(user_password)
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

    def test_registration_with_short_password_shows_error(self, driver, user_name, user_login):
        """При регистрации с паролем короче 6 символов появляется сообщение об ошибке."""
        open_main_page(driver)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
        )
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(user_name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(user_login)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(SHORT_PASSWORD)
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPageLocators.ERROR_MESSAGE)
        )
        assert error.is_displayed()
