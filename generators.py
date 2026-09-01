import random
import string

from data import COHORT, EMAIL_DOMAIN, USER_NAME, USER_SURNAME


def generate_login() -> str:
    """
    Генерирует уникальный логин (email) для регистрации.
    Формат: name_surname_cohort_любые3цифры@домен
    Пример: yaroslav_andreev_53_742@yandex.ru
    """
    three_digits = "".join(random.choices(string.digits, k=3))
    return f"{USER_NAME}_{USER_SURNAME}_{COHORT}_{three_digits}@{EMAIL_DOMAIN}"


def generate_password(length: int = 8) -> str:
    """Генерирует случайный пароль длиной не менее 6 символов."""
    if length < 6:
        length = 6
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))


def generate_name() -> str:
    """Генерирует случайное имя пользователя."""
    return "Ярослав" + "".join(random.choices(string.ascii_letters, k=5))
