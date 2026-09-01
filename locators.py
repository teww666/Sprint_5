from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы (конструктор бургеров)."""

    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")

    # Кнопка «Личный кабинет» в шапке сайта
    ACCOUNT_BUTTON = (By.XPATH, "//a[contains(@href, '/account')]")

    # Логотип Stellar Burgers в шапке
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]//a")

    # Кнопка «Конструктор» в шапке
    CONSTRUCTOR_LINK = (
        By.XPATH,
        "//a[contains(@class, 'AppHeader_header__link') and @href='/']",
    )

    # Раздел «Булки» в конструкторе
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/..")

    # Раздел «Соусы» в конструкторе
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/..")

    # Раздел «Начинки» в конструкторе
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/..")

    # Активный (выбранный) таб конструктора
    ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")

    # Заголовок раздела «Булки»
    BUNS_HEADER = (By.XPATH, "//h2[text()='Булки']")

    # Заголовок раздела «Соусы»
    SAUCES_HEADER = (By.XPATH, "//h2[text()='Соусы']")

    # Заголовок раздела «Начинки»
    FILLINGS_HEADER = (By.XPATH, "//h2[text()='Начинки']")


class LoginPageLocators:
    """Локаторы страницы входа в аккаунт."""

    # Поле ввода Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")

    # Кнопка «Войти»
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")

    # Ссылка «Зарегистрироваться» на странице входа
    REGISTER_LINK = (By.LINK_TEXT, "Зарегистрироваться")

    # Ссылка «Восстановить пароль» на странице входа
    RECOVER_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")


class RegistrationPageLocators:
    """Локаторы страницы регистрации."""

    # Поле ввода имени
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")

    # Поле ввода Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")

    # Кнопка «Зарегистрироваться»
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]")

    # Ссылка «Войти» на странице регистрации
    LOGIN_LINK = (By.LINK_TEXT, "Войти")

    # Сообщение об ошибке валидации
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class, 'input__error')]")


class RecoveryPageLocators:
    """Локаторы страницы восстановления пароля."""

    # Поле ввода Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Кнопка «Восстановить»
    RECOVER_BUTTON = (By.XPATH, "//button[contains(text(), 'Восстановить')]")

    # Ссылка «Войти» под формой восстановления пароля
    LOGIN_LINK = (By.LINK_TEXT, "Войти")


class PersonalAccountLocators:
    """Локаторы страницы личного кабинета."""

    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

    # Ссылка «Профиль» в личном кабинете
    PROFILE_LINK = (By.LINK_TEXT, "Профиль")
