from PyQt6.QtCore import QEvent, QObject, Qt, pyqtSignal
from PyQt6.QtWidgets import QMainWindow, QWidget

from views.banking_window_ui import Ui_MainWindow


class BankingWindow(QMainWindow):
    """Create the main graphical window for 1620 National Bank."""

    depositSelected = pyqtSignal()
    withdrawSelected = pyqtSignal()

    def __init__(self) -> None:
        """
        Initialize the banking dashboard and configure clickable cards.

        Returns:
            None: Initializes the banking window.
        """
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self._card_signals = {
            self.ui.depositCard: self.depositSelected,
            self.ui.withdrawCard: self.withdrawSelected
        }

        for card in self._card_signals:
            card.installEventFilter(self)
            card.setCursor(Qt.CursorShape.PointingHandCursor)

            for child in card.findChildren(QWidget):
                child.setAttribute(
                    Qt.WidgetAttribute.WA_TransparentForMouseEvents,
                    True
                )

    def eventFilter(
        self,
        watched: QObject,
        event: QEvent
    ) -> bool:
        """
        Detect left mouse clicks on the Deposit and Withdraw cards.

        Args:
            watched (QObject): The widget receiving the event.
            event (QEvent): The event being processed.

        Returns:
            bool: True if the click was handled, otherwise False.
        """
        if (
            watched in self._card_signals
            and event.type() == QEvent.Type.MouseButtonRelease
            and event.button() == Qt.MouseButton.LeftButton
        ):
            self._card_signals[watched].emit()
            return True

        return super().eventFilter(watched, event)






# REFERENCES AND DISCLOSURE:
#
# Lines 10–11 and 25–38: AI assistance was used to
# implement custom signals and configure clickable
# Deposit and Withdraw cards.
#
# Lines 40–63: AI assistance was used to implement
# custom event filtering and mouse-click handling.
#
# I also use the Qt for Python - Events and Event Filters for reference
# https://doc.qt.io/qtforpython-6/overviews/qtcore-eventsandfilters.html