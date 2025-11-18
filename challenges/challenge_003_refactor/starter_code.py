import hashlib
from typing import Optional, Dict

# Messy, duplicated code that needs refactoring
class UserAuth:
    def __init__(self):
        self.users: Dict[str, str] = {}  # username -> hashed_password

    def register_user(self, username: str, password: str) -> bool:
        """Register a new user."""
        # Validation duplicated
        if username == "" or username is None:
            return False
        if password == "" or password is None:
            return False
        if len(password) < 8:
            return False
        if len(username) < 3:
            return False

        if username in self.users:
            return False

        # Password hashing duplicated
        hashed = hashlib.sha256()
        hashed.update(password.encode('utf-8'))
        hashed_password = hashed.hexdigest()

        self.users[username] = hashed_password
        return True

    def login_user(self, username: str, password: str) -> bool:
        """Login existing user."""
        # Validation duplicated again
        if username == "" or username is None:
            return False
        if password == "" or password is None:
            return False

        if username not in self.users:
            return False

        # Password hashing duplicated again
        hashed = hashlib.sha256()
        hashed.update(password.encode('utf-8'))
        hashed_password = hashed.hexdigest()

        if self.users[username] == hashed_password:
            return True
        else:
            return False

    def change_password(self, username: str, old_password: str, new_password: str) -> bool:
        """Change user password."""
        # Validation duplicated yet again
        if username == "" or username is None:
            return False
        if old_password == "" or old_password is None:
            return False
        if new_password == "" or new_password is None:
            return False
        if len(new_password) < 8:
            return False

        if username not in self.users:
            return False

        # Check old password - hash duplicated
        hashed = hashlib.sha256()
        hashed.update(old_password.encode('utf-8'))
        old_hashed = hashed.hexdigest()

        if self.users[username] != old_hashed:
            return False

        # Hash new password - duplicated again
        hashed2 = hashlib.sha256()
        hashed2.update(new_password.encode('utf-8'))
        new_hashed = hashed2.hexdigest()

        self.users[username] = new_hashed
        return True
