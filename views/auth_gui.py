from PyQt6.QtWidgets import QWidget

from views.login_window_ui import Ui_loginWindow
from views.registration_window_ui import Ui_registrationWindow


class LoginWindow(QWidget):
    """
    Display the 1620 National Bank login interface.
    """

    def __init__(self) -> None:
        """
        Initialize the login window using its generated interface.

        Returns:
            None: Initializes the login window.
        """
        super().__init__()

        self.ui = Ui_loginWindow()
        self.ui.setupUi(self)


class RegistrationWindow(QWidget):
    """
    Display the 1620 National Bank registration interface.
    """

    def __init__(self) -> None:
        """
        Initialize the registration window using its generated interface.

        Returns:
            None: Initializes the registration window.
        """
        super().__init__()

        self.ui = Ui_registrationWindow()
        self.ui.setupUi(self)