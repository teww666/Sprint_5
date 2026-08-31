from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import create_driver, open_main_page
from data import BASE_URL, generate_login, generate_name, generate_password
from locators import (
    LoginPageLocators,
    MainPageLocators,
    PersonalAccountLocators,
    RegistrationPageLocators,
)


def _register_and_login(driver, name, email, password):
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
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))


def test_transition_to_personal_account():
    """Переход в личный кабинет по кнопке «Личный кабинет»."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_and_login(driver, name, email, password)
    driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/account")
    )
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
    )
    assert "/account" in driver.current_url

    driver.quit()


def test_transition_from_account_to_constructor_by_logo():
    """Переход из личного кабинета в конструктор по клику на логотип."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_and_login(driver, name, email, password)
    driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
    )
    driver.find_element(*MainPageLocators.LOGO).click()

    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))
    assert driver.current_url == BASE_URL + "/"

    driver.quit()


def test_transition_from_account_to_constructor_by_button():
    """Переход из личного кабинета в конструктор по кнопке «Конструктор»."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_and_login(driver, name, email, password)
    driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
    )
    driver.find_element(*MainPageLocators.CONSTRUCTOR_LINK).click()

    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))
    assert driver.current_url == BASE_URL + "/"

    driver.quit()


def test_logout_from_personal_account():
    """Выход из аккаунта по кнопке «Выход» в личном кабинете."""
    driver = create_driver()
    name = generate_name()
    email = generate_login()
    password = generate_password()

    _register_and_login(driver, name, email, password)
    driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)
    )
    driver.find_element(*PersonalAccountLocators.LOGOUT_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

    driver.quit()
