"""
Модуль для перевірки надійності пароля.
Варіант 3
"""

import os
import re

import sentry_sdk
from dotenv import load_dotenv


def load_config():
    """Ініціалізація Sentry з .env файлу."""
    load_dotenv()
    dsn = os.getenv("SENTRY_DSN")
    if dsn:
        sentry_sdk.init(
            dsn=dsn,
            traces_sample_rate=1.0,
        )


class PasswordError(Exception):
    """Користувацький виняток для помилок пароля."""

    pass


def check_password_strength(password: str) -> dict:
    """
    Перевіряє надійність пароля.

    Args:
        password: Рядок пароля для перевірки

    Returns:
        dict: Словник з результатами перевірки

    Raises:
        PasswordError: Якщо пароль коротший за 6 символів

    Example:
        >>> check_password_strength("Abc123!")['is_strong']
        True
        >>> check_password_strength("weak")['is_strong']
        False
    """
    result = {
        "is_strong": False,
        "length_ok": False,
        "has_uppercase": False,
        "has_lowercase": False,
        "has_digit": False,
        "has_special": False,
        "message": "",
    }

    # Перевірка довжини
    if len(password) < 6:
        raise PasswordError("Пароль занадто короткий! Мінімальна довжина - 6 символів.")

    result["length_ok"] = len(password) >= 6
    result["has_uppercase"] = bool(re.search(r"[A-Z]", password))
    result["has_lowercase"] = bool(re.search(r"[a-z]", password))
    result["has_digit"] = bool(re.search(r"\d", password))
    result["has_special"] = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

    # Підрахунок критеріїв
    criteria_met = sum(
        [
            result["length_ok"],
            result["has_uppercase"],
            result["has_lowercase"],
            result["has_digit"],
            result["has_special"],
        ]
    )

    # Пароль надійний якщо виконано мінімум 4 з 5 критеріїв
    result["is_strong"] = criteria_met >= 4

    if result["is_strong"]:
        result["message"] = "Пароль надійний! ✓"
    else:
        result["message"] = "Пароль недостатньо надійний. Рекомендації:"
        if not result["has_uppercase"]:
            result["message"] += "\n- Додайте великі літери (A-Z)"
        if not result["has_lowercase"]:
            result["message"] += "\n- Додайте малі літери (a-z)"
        if not result["has_digit"]:
            result["message"] += "\n- Додайте цифри (0-9)"
        if not result["has_special"]:
            result["message"] += "\n- Додайте спецсимволи (!@#$%^&*)"

    return result


def get_password_from_user() -> str:
    """
    Отримує пароль від користувача.

    Returns:
        str: Введений пароль
    """
    return input("Введіть пароль для перевірки: ")


def main():
    """Головна функція програми."""
    load_config()

    try:
        password = get_password_from_user()
        result = check_password_strength(password)

        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТИ ПЕРЕВІРКИ:")
        print("=" * 50)
        print(f"Довжина >= 6: {'✓' if result['length_ok'] else '✗'}")
        print(f"Великі літери: {'✓' if result['has_uppercase'] else '✗'}")
        print(f"Малі літери: {'✓' if result['has_lowercase'] else '✗'}")
        print(f"Цифри: {'✓' if result['has_digit'] else '✗'}")
        print(f"Спецсимволи: {'✓' if result['has_special'] else '✗'}")
        print("=" * 50)
        print(result["message"])
        print("=" * 50)

    except PasswordError as e:
        print(f"\n❌ ПОМИЛКА: {e}")
        raise
    except KeyboardInterrupt:
        print("\n\nПрограму перервано користувачем.")
    except Exception as e:
        print(f"\n❌ Невідома помилка: {e}")
        raise


if __name__ == "__main__":
    main()
