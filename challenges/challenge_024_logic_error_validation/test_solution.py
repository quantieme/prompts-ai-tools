import pytest
from solution import PasswordValidator


class TestPasswordValidator:
    """Test suite for password validator logic fixes."""

    def test_validate_length_valid(self):
        """Test length validation with valid passwords."""
        validator = PasswordValidator()

        assert validator.validate_length("password") is True
        assert validator.validate_length("12345678") is True
        assert validator.validate_length("abcdefghijk") is True

    def test_validate_length_invalid(self):
        """Test length validation with invalid passwords."""
        validator = PasswordValidator()

        assert validator.validate_length("pass") is False
        assert validator.validate_length("1234567") is False
        assert validator.validate_length("") is False

    def test_validate_length_custom_min(self):
        """Test length validation with custom minimum."""
        validator = PasswordValidator()

        assert validator.validate_length("pass", min_length=4) is True
        assert validator.validate_length("pass", min_length=5) is False

    def test_has_uppercase_true(self):
        """Test uppercase detection."""
        validator = PasswordValidator()

        assert validator.has_uppercase("Password") is True
        assert validator.has_uppercase("ALLCAPS") is True
        assert validator.has_uppercase("miXed123") is True

    def test_has_uppercase_false(self):
        """Test uppercase detection when none present."""
        validator = PasswordValidator()

        assert validator.has_uppercase("password") is False
        assert validator.has_uppercase("12345") is False
        assert validator.has_uppercase("!@#$%") is False

    def test_has_lowercase_true(self):
        """Test lowercase detection."""
        validator = PasswordValidator()

        assert validator.has_lowercase("Password") is True
        assert validator.has_lowercase("lowercase") is True
        assert validator.has_lowercase("MiXeD123") is True

    def test_has_lowercase_false(self):
        """Test lowercase detection when none present."""
        validator = PasswordValidator()

        assert validator.has_lowercase("PASSWORD") is False
        assert validator.has_lowercase("12345") is False
        assert validator.has_lowercase("!@#$%") is False

    def test_has_digit_true(self):
        """Test digit detection."""
        validator = PasswordValidator()

        assert validator.has_digit("Pass123") is True
        assert validator.has_digit("12345") is True
        assert validator.has_digit("abc1def") is True

    def test_has_digit_false(self):
        """Test digit detection when none present."""
        validator = PasswordValidator()

        assert validator.has_digit("Password") is False
        assert validator.has_digit("!@#$%") is False
        assert validator.has_digit("abcdef") is False

    def test_has_special_char_true(self):
        """Test special character detection."""
        validator = PasswordValidator()

        assert validator.has_special_char("Pass!123") is True
        assert validator.has_special_char("@#$%") is True
        assert validator.has_special_char("test_password") is True

    def test_has_special_char_false(self):
        """Test special character detection when none present."""
        validator = PasswordValidator()

        assert validator.has_special_char("Password123") is False
        assert validator.has_special_char("abcdef") is False
        assert validator.has_special_char("12345") is False

    def test_validate_strong_password(self):
        """Test validation of strong password."""
        validator = PasswordValidator()

        result = validator.validate("StrongPass123!")

        assert result["valid"] is True
        assert result["length_ok"] is True
        assert result["has_uppercase"] is True
        assert result["has_lowercase"] is True
        assert result["has_digit"] is True
        assert result["has_special"] is True

    def test_validate_weak_password_no_uppercase(self):
        """Test validation fails without uppercase."""
        validator = PasswordValidator()

        result = validator.validate("weakpass123!")

        assert result["valid"] is False
        assert result["has_uppercase"] is False

    def test_validate_weak_password_no_digit(self):
        """Test validation fails without digit."""
        validator = PasswordValidator()

        result = validator.validate("WeakPass!")

        assert result["valid"] is False
        assert result["has_digit"] is False

    def test_validate_weak_password_no_special(self):
        """Test validation fails without special character."""
        validator = PasswordValidator()

        result = validator.validate("WeakPass123")

        assert result["valid"] is False
        assert result["has_special"] is False

    def test_validate_weak_password_too_short(self):
        """Test validation fails when too short."""
        validator = PasswordValidator()

        result = validator.validate("Wp1!")

        assert result["valid"] is False
        assert result["length_ok"] is False

    def test_validate_all_requirements_missing(self):
        """Test validation with all requirements missing."""
        validator = PasswordValidator()

        result = validator.validate("abc")

        assert result["valid"] is False
        assert result["length_ok"] is False
        assert result["has_uppercase"] is False
        assert result["has_digit"] is False
        assert result["has_special"] is False

    def test_get_strength_weak(self):
        """Test strength rating for weak passwords."""
        validator = PasswordValidator()

        assert validator.get_strength("pass") == "weak"
        assert validator.get_strength("password") == "weak"

    def test_get_strength_medium(self):
        """Test strength rating for medium passwords."""
        validator = PasswordValidator()

        assert validator.get_strength("Password123") == "medium"
        assert validator.get_strength("password!123") == "medium"

    def test_get_strength_strong(self):
        """Test strength rating for strong passwords."""
        validator = PasswordValidator()

        assert validator.get_strength("Password1!") == "strong"
        assert validator.get_strength("StrongP@ss1") == "strong"

    def test_get_strength_very_strong(self):
        """Test strength rating for very strong passwords."""
        validator = PasswordValidator()

        assert validator.get_strength("VeryStrong123!@#") == "very_strong"
        assert validator.get_strength("Sup3rS3cur3P@ssw0rd") == "very_strong"

    def test_get_missing_requirements_all(self):
        """Test getting all missing requirements."""
        validator = PasswordValidator()

        missing = validator.get_missing_requirements("abc")

        assert len(missing) == 5
        assert any("8 characters" in msg for msg in missing)
        assert any("uppercase" in msg for msg in missing)
        assert any("digit" in msg for msg in missing)
        assert any("special" in msg for msg in missing)

    def test_get_missing_requirements_some(self):
        """Test getting some missing requirements."""
        validator = PasswordValidator()

        missing = validator.get_missing_requirements("Password")

        assert len(missing) == 2
        assert any("digit" in msg for msg in missing)
        assert any("special" in msg for msg in missing)

    def test_get_missing_requirements_none(self):
        """Test getting missing requirements when all met."""
        validator = PasswordValidator()

        missing = validator.get_missing_requirements("StrongPass123!")

        assert len(missing) == 0

    def test_edge_case_empty_string(self):
        """Test validation with empty string."""
        validator = PasswordValidator()

        result = validator.validate("")

        assert result["valid"] is False
        assert result["length_ok"] is False

    def test_edge_case_only_special_chars(self):
        """Test with only special characters."""
        validator = PasswordValidator()

        result = validator.validate("!@#$%^&*()")

        assert result["has_special"] is True
        assert result["has_uppercase"] is False
        assert result["has_lowercase"] is False
        assert result["has_digit"] is False

    def test_edge_case_only_digits(self):
        """Test with only digits."""
        validator = PasswordValidator()

        result = validator.validate("12345678")

        assert result["length_ok"] is True
        assert result["has_digit"] is True
        assert result["has_uppercase"] is False
        assert result["has_lowercase"] is False
        assert result["has_special"] is False

    def test_real_world_passwords(self):
        """Test with realistic password examples."""
        validator = PasswordValidator()

        # Should pass
        assert validator.validate("MyP@ssw0rd")["valid"] is True
        assert validator.validate("Tr0ub4dor&3")["valid"] is True
        assert validator.validate("correct-horse-battery-staple1A!")["valid"] is True

        # Should fail
        assert validator.validate("password")["valid"] is False
        assert validator.validate("12345678")["valid"] is False
        assert validator.validate("Password")["valid"] is False
