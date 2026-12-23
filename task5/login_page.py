DEMO_USERS = {"alice": "wonderland", "bob": "builder"}


def login(username: str, password: str) -> bool:
    if not username.strip() or not password.strip():
        return False
    return DEMO_USERS.get(username.strip()) == password.strip()


if __name__ == "__main__":
    user = input("Username: ")
    pwd = input("Password: ")
    print("Login successful" if login(user, pwd) else "Invalid credentials")
