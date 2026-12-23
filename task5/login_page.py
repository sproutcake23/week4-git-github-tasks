"""Simple login page feature created on branch feature-login-page (Task 5.2)."""

DEMO_USERS = {"alice": "wonderland", "bob": "builder"}


def login(username: str, password: str) -> bool:
    """Return True when the demo user credentials are valid."""
    return DEMO_USERS.get(username) == password


if __name__ == "__main__":
    user = input("Username: ").strip()
    pwd = input("Password: ").strip()
    print("Login successful" if login(user, pwd) else "Invalid credentials")
