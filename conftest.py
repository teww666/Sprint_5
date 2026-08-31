import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from data import BASE_URL, generate_login, generate_name, generate_password


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Браузер для запуска тестов: chrome или firefox",
    )


@pytest.fixture
def browser_name(request):
    return request.config.getoption("--browser")


@pytest.fixture
def user_name():
    return generate_name()


@pytest.fixture
def user_login():
    return generate_login()


@pytest.fixture
def user_password():
    return generate_password()


def create_driver(browser_name: str = "chrome") -> webdriver.Remote:
    """Создаёт и возвращает экземпляр WebDriver для указанного браузера."""
    if browser_name == "firefox":
        options = FirefoxOptions()
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)

    options = ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    service = ChromeService(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


def open_main_page(driver):
    """Открывает главную страницу Stellar Burgers."""
    driver.get(BASE_URL)
