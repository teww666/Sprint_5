from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import create_driver, open_main_page
from data import BASE_URL, generate_login, generate_name, generate_password
from locators import LoginPageLocators, MainPageLocators, RegistrationPageLocators


def _register_user(driver, name, email, password):
    """Регистрирует пользователя через UI и возвращает на страницу входа."""
    open_main_page(driver)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
    ).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
    )
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )


def test_successful_registration():
    """Успешная регистрация: имя не пустое, email в формате login@domain, пароль >= 6 символов."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    open_main_page(driver)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
    )
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

    driver.quit()


def test_registration_with_short_password_shows_error():
    """При регистрации с паролем короче 6 символов появляется сообщение об ошибке."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    short_password = "12345"

    open_main_page(driver)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationPageLocators.NAME_INPUT)
    )
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(short_password)
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationPageLocators.ERROR_MESSAGE)
    )
    assert error.is_displayed()

    driver.quit()
