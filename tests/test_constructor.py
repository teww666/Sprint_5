from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import BUNS_SECTION, FILLINGS_SECTION, SAUCES_SECTION
from helpers import open_main_page
from locators import MainPageLocators


class TestConstructor:
    def test_open_buns_section(self, driver):
        """Переход к разделу «Булки» в конструкторе."""
        open_main_page(driver)

        # «Булки» открыты по умолчанию — переключаемся на другой раздел и обратно
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, SAUCES_SECTION)
        )
        driver.find_element(*MainPageLocators.BUNS_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, BUNS_SECTION)
        )
        header = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.BUNS_HEADER)
        )
        assert header.text == BUNS_SECTION

    def test_open_sauces_section(self, driver):
        """Переход к разделу «Соусы» в конструкторе."""
        open_main_page(driver)

        driver.find_element(*MainPageLocators.SAUCES_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, SAUCES_SECTION)
        )
        header = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.SAUCES_HEADER)
        )
        assert header.text == SAUCES_SECTION

    def test_open_fillings_section(self, driver):
        """Переход к разделу «Начинки» в конструкторе."""
        open_main_page(driver)

        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, FILLINGS_SECTION)
        )
        header = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.FILLINGS_HEADER)
        )
        assert header.text == FILLINGS_SECTION
