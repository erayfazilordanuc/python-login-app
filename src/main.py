from ui.app import App
from ui.screens.login import LoginScreen
from ui.screens.home import HomeScreen
from domain.services import AuthService
from infra.repositories import JsonUserRepository
from infra.crypto import PBKDF2Crypto


def main():
    repo = JsonUserRepository("data/users.json")
    crypto = PBKDF2Crypto()
    auth = AuthService(users=repo, crypto=crypto)

    app = App(auth_service=auth)
    app.register_screen("login", LoginScreen)
    app.register_screen("home", HomeScreen)

    app.show("login")
    app.mainloop()


if __name__ == "__main__":
    main()
