from PyQt6.QtWidgets import QMessageBox

from controllers.authentication import AuthenticationController
from controllers.banking_controller import BankingController
from views.auth_gui import LoginWindow, RegistrationWindow
from views.gui import BankingWindow


class ApplicationController:
    """Control the different windows of the banking application."""

    def __init__(self) -> None:
        """
        Create application windows and connect their buttons.

        Returns:
            None: Initializes the application controller.
        """
        self.authentication = AuthenticationController()

        self.login_window = LoginWindow()
        self.registration_window = RegistrationWindow()

        self.dashboard: BankingWindow | None = None
        self.banking_controller: BankingController | None = None

        self.login_window.ui.loginButton.clicked.connect(
            self.login_customer
        )

        self.login_window.ui.registerButton.clicked.connect(
            self.show_registration
        )

        self.registration_window.ui.createAccountButton.clicked.connect(
            self.register_customer
        )

        self.registration_window.ui.backToLoginButton.clicked.connect(
            self.show_login
        )

    def show_login(self) -> None:
        """
        Display the login screen.

        Returns:
            None: Shows the login window.
        """
        self.login_window.show()
        self.registration_window.hide()

    def show_registration(self) -> None:
        """
        Display the registration screen.

        Returns:
            None: Shows the registration window.
        """
        self.registration_window.show()
        self.login_window.hide()

    def register_customer(self) -> None:
        """
        Register a customer using the registration form.

        Returns:
            None: Displays the registration result.
        """
        full_name = self.registration_window.ui.fullNameLineEdit.text()
        username = self.registration_window.ui.usernameLineEdit.text()
        email = self.registration_window.ui.emailLineEdit.text()
        password = self.registration_window.ui.passwordLineEdit.text()

        confirm_password = (
            self.registration_window.ui.confirmPasswordLineEdit.text()
        )

        success, message = self.authentication.register_customer(
            full_name,
            username,
            email,
            password,
            confirm_password
        )

        if success:
            QMessageBox.information(
                self.registration_window,
                "Registration Successful",
                message
            )

            self.registration_window.hide()
            self.login_window.show()

            self.registration_window.ui.fullNameLineEdit.clear()
            self.registration_window.ui.usernameLineEdit.clear()
            self.registration_window.ui.emailLineEdit.clear()
            self.registration_window.ui.passwordLineEdit.clear()
            self.registration_window.ui.confirmPasswordLineEdit.clear()

        else:
            QMessageBox.warning(
                self.registration_window,
                "Registration Error",
                message
            )

    def login_customer(self) -> None:
        """
        Authenticate a customer and open the banking dashboard.

        Returns:
            None: Opens the dashboard or displays an error.
        """
        username = self.login_window.ui.usernameLineEdit.text()
        password = self.login_window.ui.passwordLineEdit.text()

        success, message, customer_name = (
            self.authentication.authenticate_customer(
                username,
                password
            )
        )

        if success:
            self.dashboard = BankingWindow()

            self.dashboard.ui.welcomeLabel.setText(
                f"Welcome, {customer_name}!"
            )

            self.banking_controller = BankingController(
                self.dashboard,
                username.strip()
            )

            self.dashboard.ui.signOffButton.clicked.connect(
                self.logout_customer
            )

            self.login_window.hide()
            self.dashboard.show()

            self.login_window.ui.passwordLineEdit.clear()

        else:
            QMessageBox.warning(
                self.login_window,
                "Login Error",
                message
            )

    def logout_customer(self) -> None:
        """
        Log out the current customer and return to the login screen.

        Returns:
            None: Closes the dashboard and displays the login window.
        """
        if self.dashboard is not None:
            self.dashboard.hide()

        self.dashboard = None
        self.banking_controller = None

        self.login_window.ui.usernameLineEdit.clear()
        self.login_window.ui.passwordLineEdit.clear()

        self.login_window.show()


# DISCLOSURE:
#
# Lines 139–141 and 155–171: AI assistance was used
# to implement the Sign-Off button connection and
# logout process, including returning the user to
# the login screen.