# Challenge 24: Fix Logic Errors in Password Validator

**Difficulty**: Medium
**Category**: Debugging
**Estimated Time**: 20 minutes

## Problem

The provided `PasswordValidator` class has logic errors in validation rules. Fix all bugs so password validation works correctly.

## Buggy Code

```python
class PasswordValidator:
    def validate_length(self, password: str, min_length: int = 8) -> bool:
        """Check if password meets minimum length."""
        # BUG: Wrong comparison
        return len(password) < min_length

    def has_uppercase(self, password: str) -> bool:
        """Check if password has at least one uppercase letter."""
        # BUG: Wrong logic
        return password.lower() == password

    def has_lowercase(self, password: str) -> bool:
        """Check if password has at least one lowercase letter."""
        # BUG: Wrong logic
        return password.upper() == password

    def has_digit(self, password: str) -> bool:
        """Check if password has at least one digit."""
        # BUG: Wrong logic
        for char in password:
            if char.isdigit():
                return False  # Wrong!
        return True

    def has_special_char(self, password: str) -> bool:
        """Check if password has at least one special character."""
        # BUG: Wrong logic
        special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        for char in password:
            if char not in special_chars:
                return True  # Wrong!
        return False

    def validate(self, password: str) -> dict:
        """Validate password against all rules."""
        # BUG: Wrong boolean logic
        return {
            "valid": (
                self.validate_length(password) or  # Should be AND
                self.has_uppercase(password) or    # Should be AND
                self.has_lowercase(password) or    # Should be AND
                self.has_digit(password) or        # Should be AND
                self.has_special_char(password)
            ),
            "length_ok": self.validate_length(password),
            "has_uppercase": self.has_uppercase(password),
            "has_lowercase": self.has_lowercase(password),
            "has_digit": self.has_digit(password),
            "has_special": self.has_special_char(password)
        }
```

## Requirements

Fix all logic errors so that:
1. `validate_length()` returns True if password is >= min_length
2. `has_uppercase()` returns True if password contains at least one uppercase letter
3. `has_lowercase()` returns True if password contains at least one lowercase letter
4. `has_digit()` returns True if password contains at least one digit
5. `has_special_char()` returns True if password contains at least one special character
6. `validate()` returns valid=True only if ALL conditions are met (AND logic, not OR)

## Example Bugs

```python
validator = PasswordValidator()

# BUG: Should return True but returns False
print(validator.validate_length("password123"))

# BUG: Should return True but returns False
print(validator.has_uppercase("Password123"))

# BUG: Should return True but returns False
print(validator.has_digit("Pass123"))

# BUG: Should have valid=True but returns valid=False
result = validator.validate("StrongPass123!")
print(result["valid"])
```

## Evaluation Criteria

1. **Correctness**: All validation methods work correctly
2. **Logic**: Proper boolean logic (AND vs OR)
3. **Edge Cases**: Handle empty strings, strings with only one type
4. **Clear Code**: Easy to understand validation logic
