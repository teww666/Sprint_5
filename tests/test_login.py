from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import create_driver, open_main_page
from data import BASE_URL, generate_login, generate_name, generate_password
from locators import (
    LoginPageLocators,
    MainPageLocators,
    RecoveryPageLocators,
    RegistrationPageLocators,
)


def _register_user(driver, name, email, password):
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
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))


def _login(driver, email, password):
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
    )
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))


def test_login_via_main_page_button():
    """Вход через кнопку «Войти в аккаунт» на главной странице."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_user(driver, name, email, password)
    open_main_page(driver)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    _login(driver, email, password)

    assert driver.current_url == BASE_URL + "/"
    driver.quit()


def test_login_via_personal_account_button():
    """Вход через кнопку «Личный кабинет» на главной странице."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_user(driver, name, email, password)
    open_main_page(driver)
    driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
    _login(driver, email, password)

    assert driver.current_url == BASE_URL + "/"
    driver.quit()


def test_login_via_registration_form_link():
    """Вход через ссылку «Войти» на странице регистрации."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_user(driver, name, email, password)
    open_main_page(driver)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
    driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()
    _login(driver, email, password)

    assert driver.current_url == BASE_URL + "/"
    driver.quit()


def test_login_via_password_recovery_form_link():
    """Вход через ссылку «Войти» на странице восстановления пароля."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_user(driver, name, email, password)
    open_main_page(driver)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    driver.find_element(*LoginPageLocators.RECOVER_PASSWORD_LINK).click()
    driver.find_element(*RecoveryPageLocators.LOGIN_LINK).click()
    _login(driver, email, password)

    assert driver.current_url == BASE_URL + "/"
    driver.quit()
