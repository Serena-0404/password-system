import hashlib

# -----------------------------
# Password Security Component
# -----------------------------
class PasswordSecurity:
    """
    Handles password strength checking and hashing.
    """

    def check_strength(self, password):
        # Minimum length check
        if len(password) < 8:
            return False, "Password must be at least 8 characters long."

        # Uppercase check
        if not any(char.isupper() for char in password):
            return False, "Password must contain at least one uppercase letter."

        # Lowercase check
        if not any(char.islower() for char in password):
            return False, "Password must contain at least one lowercase letter."

        # Digit check
        if not any(char.isdigit() for char in password):
            return False, "Password must contain at least one number."

        return True, "Password is strong."

    def hash_password(self, password):
        """
        Hashes the password using SHA-256.
        """
        return hashlib.sha256(password.encode()).hexdigest()


# -----------------------------
# User Component
# -----------------------------
class User:
    """
    Represents a system user.
    """

    def __init__(self, username, hashed_password):
        self.username = username
        self.hashed_password = hashed_password


# -----------------------------
# Authentication System
# -----------------------------
class AuthenticationSystem:
    """
    Handles user registration and login.
    """

    def __init__(self):
        self.users = {}  # Stores users securely

    def register_user(self, username, password):
        security = PasswordSecurity()

        # Validate password strength
        is_strong, message = security.check_strength(password)
        if not is_strong:
            print("Registration Failed:", message)
            return

        # Hash password before storage
        hashed_password = security.hash_password(password)

        # Create user and store securely
        self.users[username] = User(username, hashed_password)
        print("User registered successfully.")

    def login(self, username, password):
        if username not in self.users:
            print("Authentication Failed: User does not exist.")
            return

        security = PasswordSecurity()
        hashed_input = security.hash_password(password)

        # Compare hashed passwords
        if hashed_input == self.users[username].hashed_password:
            print("Authentication Successful: Access Granted.")
        else:
            print("Authentication Failed: Incorrect password.")


# -----------------------------
# Main Program Execution
# -----------------------------
auth_system = AuthenticationSystem()

print("=== User Registration ===")
username = input("Enter username: ")
password = input("Enter password: ")
auth_system.register_user(username, password)

print("\n=== User Login ===")
login_username = input("Enter username: ")
login_password = input("Enter password: ")
auth_system.login(login_username, login_password)