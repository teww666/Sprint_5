import random
import string


BASE_URL = "https://stellarburgers.education-services.ru"


def generate_login(domain: str = "yandex.ru") -> str:
    """
    Генерирует уникальный логин (email) для регистрации.
    Формат: yaroslav_andreev_53_любые3цифры@домен
    Пример: yaroslav_andreev_53_742@yandex.ru
    """
    three_digits = "".join(random.choices(string.digits, k=3))
    return f"yaroslav_andreev_53_{three_digits}@{domain}"


def generate_password(length: int = 8) -> str:
    """Генерирует случайный пароль длиной не менее 6 символов."""
    if length < 6:
        length = 6
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))


def generate_name() -> str:
    """Генерирует случайное имя пользователя."""
    return "Тест" + "".join(random.choices(string.ascii_letters, k=5))
