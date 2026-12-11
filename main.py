import sys

from PyQt6.QtWidgets import QApplication

from controllers.app_controller import ApplicationController


def main() -> int:
    """
    Launch the 1620 National Bank application.

    Returns:
        int: The application's exit code.
    """
    app = QApplication(sys.argv)

    # Keep the application running when switching between windows.
    app.setQuitOnLastWindowClosed(False)

    # Initialize the application controller.
    controller = ApplicationController()
    controller.show_login()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
