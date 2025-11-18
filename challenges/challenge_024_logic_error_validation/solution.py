class PasswordValidator:
    def validate_length(self, password: str, min_length: int = 8) -> bool:
        """Check if password meets minimum length."""
        # FIX: Should be >= not <
        return len(password) >= min_length

    def has_uppercase(self, password: str) -> bool:
        """Check if password has at least one uppercase letter."""
        # FIX: Check if any character is uppercase
        return any(char.isupper() for char in password)

    def has_lowercase(self, password: str) -> bool:
        """Check if password has at least one lowercase letter."""
        # FIX: Check if any character is lowercase
        return any(char.islower() for char in password)

    def has_digit(self, password: str) -> bool:
        """Check if password has at least one digit."""
        # FIX: Return True when digit found, False if none
        return any(char.isdigit() for char in password)

    def has_special_char(self, password: str) -> bool:
        """Check if password has at least one special character."""
        # FIX: Check if any char IS in special_chars
        special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        return any(char in special_chars for char in password)

    def validate(self, password: str) -> dict:
        """Validate password against all rules."""
        # FIX: Use AND logic (all conditions must be True)
        length_ok = self.validate_length(password)
        has_upper = self.has_uppercase(password)
        has_lower = self.has_lowercase(password)
        has_digit = self.has_digit(password)
        has_special = self.has_special_char(password)

        return {
            "valid": (
                length_ok and
                has_upper and
                has_lower and
                has_digit and
                has_special
            ),
            "length_ok": length_ok,
            "has_uppercase": has_upper,
            "has_lowercase": has_lower,
            "has_digit": has_digit,
            "has_special": has_special
        }

    def get_strength(self, password: str) -> str:
        """Get password strength: weak, medium, strong, very_strong."""
        result = self.validate(password)

        if not result["length_ok"]:
            return "weak"

        passed_checks = sum([
            result["has_uppercase"],
            result["has_lowercase"],
            result["has_digit"],
            result["has_special"]
        ])

        if passed_checks == 4:
            if len(password) >= 12:
                return "very_strong"
            return "strong"
        elif passed_checks >= 2:
            return "medium"
        else:
            return "weak"

    def get_missing_requirements(self, password: str) -> list:
        """Get list of missing requirements."""
        result = self.validate(password)
        missing = []

        if not result["length_ok"]:
            missing.append("Password must be at least 8 characters")
        if not result["has_uppercase"]:
            missing.append("Must contain at least one uppercase letter")
        if not result["has_lowercase"]:
            missing.append("Must contain at least one lowercase letter")
        if not result["has_digit"]:
            missing.append("Must contain at least one digit")
        if not result["has_special"]:
            missing.append("Must contain at least one special character")

        return missing
