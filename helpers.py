from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import BASE_URL
from locators import LoginPageLocators, MainPageLocators, RegistrationPageLocators


def open_main_page(driver):
    """Открывает главную страницу Stellar Burgers."""
    driver.get(BASE_URL)


def register_user(driver, name, email, password):
    """Регистрирует пользователя через UI и остаётся на странице входа."""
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


def login(driver, email, password):
    """Авторизует пользователя на странице входа."""
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)
    )
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL + "/"))


def register_and_login(driver, name, email, password):
    """Регистрирует пользователя и сразу входит в аккаунт."""
    register_user(driver, name, email, password)
    login(driver, email, password)
