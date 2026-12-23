"""Simple login page feature created on branch feature-login-page (Task 5.2).

Addressing review feedback from User 2: validates non-empty credentials.
"""

DEMO_USERS = {"alice": "wonderland", "bob": "builder"}


def login(username: str, password: str) -> bool:
    """Return True when the demo user credentials are valid and non-empty."""
    if not username.strip() or not password.strip():
        return False
    return DEMO_USERS.get(username.strip()) == password.strip()


if __name__ == "__main__":
    user = input("Username: ")
    pwd = input("Password: ")
    print("Login successful" if login(user, pwd) else "Invalid credentials")
