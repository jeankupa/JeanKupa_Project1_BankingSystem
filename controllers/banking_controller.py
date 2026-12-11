import csv
import math
from datetime import datetime
from pathlib import Path

from PyQt6.QtWidgets import QMessageBox

from models.accounts import Account, SavingAccount
from views.gui import BankingWindow


class BankingController:
    """Manage customer accounts and banking transactions."""

    def __init__(self, window: BankingWindow, username: str) -> None:
        """
        Initialize customer accounts and connect dashboard events.

        Args:
            window (BankingWindow): The main banking dashboard.
            username (str): The logged-in customer's username.

        Returns:
            None: Initializes the banking controller.
        """
        self.window = window
        self.username = username

        self.data_directory = (
                Path(__file__).resolve().parents[1] / "data"
        )

        self.accounts_file = self.data_directory / "accounts.csv"
        self.transactions_file = (
                self.data_directory / "transactions.csv"
        )

        self.data_directory.mkdir(parents=True, exist_ok=True)

        self.checking_account = Account("Checking Account")
        self.savings_account = SavingAccount("Savings Account")

        self.transaction_type = "Deposit"

        self.transactions: list[tuple[str, str, float]] = []

        self.create_data_files()
        self.load_accounts()
        self.load_transactions()

        self.window.depositSelected.connect(self.select_deposit)
        self.window.withdrawSelected.connect(self.select_withdraw)

        self.window.ui.processTransactionButton.clicked.connect(
            self.process_transaction
        )

        self.update_balances()
        self.update_recent_transactions()

    def create_data_files(self) -> None:
        """
        Create account and transaction CSV files if necessary.

        Returns:
            None: Creates the required CSV files.
        """
        if not self.accounts_file.exists():
            with self.accounts_file.open(
                    "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow([
                    "username",
                    "checking_balance",
                    "savings_balance",
                    "savings_deposit_count"
                ])

        if not self.transactions_file.exists():
            with self.transactions_file.open(
                    "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow([
                    "username",
                    "transaction_type",
                    "account_name",
                    "amount",
                    "date"
                ])

    def load_accounts(self) -> None:
        """
        Load the customer's account balances and savings deposit count.

        Returns:
            None: Restores the customer's banking information.
        """
        try:
            with self.accounts_file.open(
                    "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["username"].lower() == self.username.lower():
                        checking_balance = float(
                            row["checking_balance"]
                        )
                        savings_balance = float(
                            row["savings_balance"]
                        )

                        if (
                                not math.isfinite(checking_balance)
                                or not math.isfinite(savings_balance)
                                or checking_balance < 0
                                or savings_balance < 0
                        ):
                            raise ValueError(
                                "Invalid account balance."
                            )

                        self.checking_account.set_balance(
                            checking_balance
                        )

                        self.savings_account.set_balance(
                            savings_balance
                        )

                        deposit_count = int(
                            row.get("savings_deposit_count") or 0
                        )

                        self.savings_account.set_deposit_count(
                            deposit_count
                        )

                        return

            self.save_accounts()

        except (OSError, csv.Error, KeyError, ValueError) as error:
            QMessageBox.critical(
                self.window,
                "Account Error",
                f"Unable to load account information: {error}"
            )

    def save_accounts(self) -> None:
        """
        Save the customer's current account information.

        Returns:
            None: Updates the customer's records in accounts.csv.
        """
        try:
            rows = []

            with self.accounts_file.open(
                    "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["username"].lower() != self.username.lower():
                        rows.append(row)

            rows.append({
                "username": self.username,
                "checking_balance": str(
                    self.checking_account.get_balance()
                ),
                "savings_balance": str(
                    self.savings_account.get_balance()
                ),
                "savings_deposit_count": str(
                    self.savings_account.get_deposit_count()
                )
            })

            fieldnames = [
                "username",
                "checking_balance",
                "savings_balance",
                "savings_deposit_count"
            ]

            with self.accounts_file.open(
                    "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )
                writer.writeheader()
                writer.writerows(rows)

        except (OSError, csv.Error, KeyError) as error:
            QMessageBox.critical(
                self.window,
                "Saving Error",
                f"Unable to save account balances: {error}"
            )

    def load_transactions(self) -> None:
        """
        Load the customer's previous transactions.

        Returns:
            None: Restores the customer's transaction history.
        """
        try:
            with self.transactions_file.open(
                    "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["username"].lower() == self.username.lower():
                        amount = float(row["amount"])

                        if not math.isfinite(amount):
                            continue

                        self.transactions.append((
                            row["transaction_type"],
                            row["account_name"],
                            amount
                        ))

            self.transactions.reverse()

        except (OSError, csv.Error, KeyError, ValueError) as error:
            QMessageBox.warning(
                self.window,
                "Transaction History Error",
                f"Unable to load transaction history: {error}"
            )

    def save_transaction(
            self,
            transaction_type: str,
            account_name: str,
            amount: float
    ) -> None:
        """
        Save a completed transaction to the CSV file.

        Args:
            transaction_type (str): Deposit or Withdraw.
            account_name (str): The account used.
            amount (float): The transaction amount.

        Returns:
            None: Adds the transaction to transactions.csv.
        """
        try:
            with self.transactions_file.open(
                    "a", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)

                writer.writerow([
                    self.username,
                    transaction_type,
                    account_name,
                    amount,
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                ])

        except (OSError, csv.Error) as error:
            QMessageBox.warning(
                self.window,
                "Transaction Saving Error",
                f"Unable to save transaction history: {error}"
            )

    def select_deposit(self) -> None:
        """
        Select Deposit as the current transaction type.

        Returns:
            None: Sets the transaction type to Deposit.
        """
        self.transaction_type = "Deposit"

    def select_withdraw(self) -> None:
        """
        Select Withdraw as the current transaction type.

        Returns:
            None: Sets the transaction type to Withdraw.
        """
        self.transaction_type = "Withdraw"

    def process_transaction(self) -> None:
        """
        Validate and process the selected banking transaction.

        Returns:
            None: Processes the transaction or displays an error.
        """
        amount_text = self.window.ui.amountLineEdit.text().strip()

        try:
            amount = float(amount_text)

            if not math.isfinite(amount) or amount <= 0:
                raise ValueError

            account_name = self.window.ui.accountComboBox.currentText()

            if account_name == "Checking Account":
                account = self.checking_account
            elif account_name == "Savings Account":
                account = self.savings_account
            else:
                QMessageBox.warning(
                    self.window,
                    "Invalid Account",
                    "Please select a valid account."
                )
                return

            if self.transaction_type == "Deposit":
                success = account.deposit(amount)
            else:
                success = account.withdraw(amount)

            if not success:
                QMessageBox.warning(
                    self.window,
                    "Transaction Failed",
                    "Insufficient funds or invalid transaction amount."
                )
                return

            self.transactions.insert(
                0,
                (self.transaction_type, account_name, amount)
            )

            self.save_accounts()

            self.save_transaction(
                self.transaction_type,
                account_name,
                amount
            )

            self.update_balances()
            self.update_recent_transactions()

            self.window.ui.amountLineEdit.clear()

            QMessageBox.information(
                self.window,
                "Transaction Successful",
                f"{self.transaction_type} of ${amount:,.2f} "
                "completed successfully."
            )

        except ValueError:
            QMessageBox.warning(
                self.window,
                "Invalid Amount",
                "Please enter a valid amount greater than zero."
            )

    def update_balances(self) -> None:
        """
        Refresh the checking and savings balance labels.

        Returns:
            None: Updates the dashboard balance labels.
        """
        self.window.ui.checkingAmountLabel.setText(
            f"${self.checking_account.get_balance():,.2f}"
        )

        self.window.ui.savingsAmountLabel.setText(
            f"${self.savings_account.get_balance():,.2f}"
        )

    def update_recent_transactions(self) -> None:
        """
        Display the two most recent banking transactions.

        Returns:
            None: Updates the recent transaction labels.
        """
        labels = [
            (
                self.window.ui.transactionOneLabel,
                self.window.ui.transactionOneAmountLabel
            ),
            (
                self.window.ui.transactionTwoLabel,
                self.window.ui.transactionTwoAmountLabel
            )
        ]

        for index, (description_label, amount_label) in enumerate(labels):
            if index < len(self.transactions):
                transaction_type, account_name, amount = (
                    self.transactions[index]
                )

                description_label.setText(
                    f"{transaction_type} - {account_name}"
                )

                sign = "+" if transaction_type == "Deposit" else "-"
                amount_label.setText(f"{sign}${amount:,.2f}")

            else:
                description_label.clear()
                amount_label.clear()





# REFERENCES AND DISCLOSURE:
#
# Lines 29–38: I consulted Python pathlib documentation
# to understand project file paths and directory creation.
# https://docs.python.org/3/library/pathlib.html
#
# Lines 115–123, 225–226, and 311–312:
# I used AI to help implement additional numeric validation
# using math.isfinite().
#
# Lines 266–272: I consulted Python datetime documentation
# to understand transaction timestamps and date formatting.
# https://docs.python.org/3/library/datetime.html