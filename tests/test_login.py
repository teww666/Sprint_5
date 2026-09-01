from data import BASE_URL
from helpers import login, open_main_page, register_user
from locators import LoginPageLocators, MainPageLocators, RecoveryPageLocators, RegistrationPageLocators


class TestLogin:
    def test_login_via_main_page_button(self, driver, user_name, user_login, user_password):
        """Вход через кнопку «Войти в аккаунт» на главной странице."""
        register_user(driver, user_name, user_login, user_password)
        open_main_page(driver)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        login(driver, user_login, user_password)

        assert driver.current_url == BASE_URL + "/"

    def test_login_via_personal_account_button(self, driver, user_name, user_login, user_password):
        """Вход через кнопку «Личный кабинет» на главной странице."""
        register_user(driver, user_name, user_login, user_password)
        open_main_page(driver)
        driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
        login(driver, user_login, user_password)

        assert driver.current_url == BASE_URL + "/"

    def test_login_via_registration_form_link(self, driver, user_name, user_login, user_password):
        """Вход через ссылку «Войти» на странице регистрации."""
        register_user(driver, user_name, user_login, user_password)
        open_main_page(driver)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()
        login(driver, user_login, user_password)

        assert driver.current_url == BASE_URL + "/"

    def test_login_via_password_recovery_form_link(self, driver, user_name, user_login, user_password):
        """Вход через ссылку «Войти» на странице восстановления пароля."""
        register_user(driver, user_name, user_login, user_password)
        open_main_page(driver)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.RECOVER_PASSWORD_LINK).click()
        driver.find_element(*RecoveryPageLocators.LOGIN_LINK).click()
        login(driver, user_login, user_password)

        assert driver.current_url == BASE_URL + "/"
