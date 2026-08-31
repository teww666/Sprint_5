from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import create_driver, open_main_page
from locators import MainPageLocators


def _get_active_tab_text(driver) -> str:
    active_tab = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(MainPageLocators.ACTIVE_TAB)
    )
    return active_tab.text


def test_open_buns_section():
    """Переход к разделу «Булки» в конструкторе."""
    driver = create_driver()
    open_main_page(driver)

    # «Булки» открыты по умолчанию — переключаемся на другой раздел и обратно
    driver.find_element(*MainPageLocators.SAUCES_TAB).click()
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, "Соусы")
    )
    driver.find_element(*MainPageLocators.BUNS_TAB).click()
    assert _get_active_tab_text(driver) == "Булки"

    driver.quit()


def test_open_sauces_section():
    """Переход к разделу «Соусы» в конструкторе."""
    driver = create_driver()
    open_main_page(driver)

    driver.find_element(*MainPageLocators.SAUCES_TAB).click()
    assert _get_active_tab_text(driver) == "Соусы"

    driver.quit()


def test_open_fillings_section():
    """Переход к разделу «Начинки» в конструкторе."""
    driver = create_driver()
    open_main_page(driver)

    driver.find_element(*MainPageLocators.FILLINGS_TAB).click()
    assert _get_active_tab_text(driver) == "Начинки"

    driver.quit()
