import pytest

from app import PasswordError, check_password_strength


class TestPasswordLength:
    """Тести перевірки довжини пароля."""

    def test_password_too_short(self):
        """Пароль коротший за 6 символів викликає помилку."""
        with pytest.raises(PasswordError) as exc_info:
            check_password_strength("abc")
        assert "занадто короткий" in str(exc_info.value)

    def test_password_exactly_6_chars(self):
        """Пароль рівно 6 символів приймається."""
        result = check_password_strength("Abc123")
        assert result["length_ok"] is True

    def test_password_long_enough(self):
        """Довгий пароль приймається."""
        result = check_password_strength("Abc123!@#")
        assert result["length_ok"] is True


class TestPasswordStrength:
    """Тести перевірки надійності пароля."""

    def test_strong_password(self):
        """Надійний пароль має всі критерії."""
        result = check_password_strength("Abc123!")
        assert result["is_strong"] is True
        assert result["has_uppercase"] is True
        assert result["has_lowercase"] is True
        assert result["has_digit"] is True
        assert result["has_special"] is True

    def test_weak_no_uppercase(self):
        """Пароль без великих літер недостатньо надійний."""
        result = check_password_strength("abc123!")
        assert result["has_uppercase"] is False

    def test_weak_no_lowercase(self):
        """Пароль без малих літер недостатньо надійний."""
        result = check_password_strength("ABC123!")
        assert result["has_lowercase"] is False

    def test_weak_no_digits(self):
        """Пароль без цифр недостатньо надійний."""
        result = check_password_strength("Abcdef!")
        assert result["has_digit"] is False

    def test_weak_no_special(self):
        """Пароль без спецсимволів може бути недостатньо надійним."""
        result = check_password_strength("Abc123")
        assert result["has_special"] is False


class TestPasswordCriteria:
    """Тести окремих критеріїв."""

    def test_detects_uppercase(self):
        """Виявляє великі літери."""
        result = check_password_strength("A12345")
        assert result["has_uppercase"] is True

    def test_detects_lowercase(self):
        """Виявляє малі літери."""
        result = check_password_strength("a12345")
        assert result["has_lowercase"] is True

    def test_detects_digits(self):
        """Виявляє цифри."""
        result = check_password_strength("Abcdef1")
        assert result["has_digit"] is True

    def test_detects_special_chars(self):
        """Виявляє спецсимволи."""
        result = check_password_strength("Abcdef!")
        assert result["has_special"] is True


class TestPasswordMessage:
    """Тести повідомлень."""

    def test_strong_password_message(self):
        """Повідомлення для надійного пароля."""
        result = check_password_strength("Abc123!")
        assert "надійний" in result["message"]

    def test_weak_password_message(self):
        """Повідомлення для слабкого пароля містить рекомендації."""
        result = check_password_strength("abc123")
        assert "недостатньо надійний" in result["message"]
