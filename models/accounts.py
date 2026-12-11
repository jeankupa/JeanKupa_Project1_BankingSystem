import math

class Account:
    """
    Represent a standard bank account.

    This class manages account information, deposits, withdrawals,
    and balance updates using private instance variables.
    """

    def __init__(self, name: str, balance: float = 0) -> None:
        """
        Initialize a bank account with a name and starting balance.

        Args:
            name (str): The name associated with the account.
            balance (float): The initial account balance. Defaults to 0.

        Returns:
            None: Initializes the account object.
        """
        self.__account_name: str = name
        self.__account_balance: float = 0
        self.set_balance(balance)

    def deposit(self, amount: float) -> bool:
        """
        Deposit a positive amount into the account.

        Args:
            amount (float): The amount of money to deposit.

        Returns:
            bool: True if the deposit succeeds, otherwise False.
        """
        if math.isfinite(amount) and amount > 0:
            self.set_balance(self.get_balance() + amount)
            return True

        return False

    def withdraw(self, amount: float) -> bool:
        """
        Withdraw money if the amount is positive and available.

        Args:
            amount (float): The amount of money to withdraw.

        Returns:
            bool: True if the withdrawal succeeds, otherwise False.
        """
        if (
            math.isfinite(amount)
            and 0 < amount <= self.get_balance()
        ):
            self.set_balance(self.get_balance() - amount)
            return True

        return False

    def get_balance(self) -> float:
        """
        Retrieve the current account balance.

        Returns:
            float: The current account balance.
        """
        return self.__account_balance

    def get_name(self) -> str:
        """
        Retrieve the account name.

        Returns:
            str: The name associated with the account.
        """
        return self.__account_name

    def set_balance(self, value: float) -> None:
        """
        Update the account balance while preventing negative values.

        Args:
            value (float): The new account balance.

        Returns:
            None: Updates the account balance.
        """
        if not math.isfinite(value) or value < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = value

    def set_name(self, value: str) -> None:
        """
        Update the account name.

        Args:
            value (str): The new account name.

        Returns:
            None: Updates the account name.
        """
        self.__account_name = value

    def __str__(self) -> str:
        """
        Return the account name and current balance.

        Returns:
            str: The account name and formatted account balance.
        """
        return (
            f"Account name = {self.get_name()}, "
            f"Account balance = ${self.get_balance():.2f}"
        )


class SavingAccount(Account):
    """
    Represent a savings account that inherits from Account.

    This class applies 2% interest after every five successful deposits.
    """

    RATE: float = 0.02

    def __init__(self, name: str) -> None:
        """
        Initialize a savings account with a zero balance.

        Args:
            name (str): The name associated with the account.

        Returns:
            None: Initializes the savings account and deposit counter.
        """
        super().__init__(name)
        self.__deposit_count: int = 0

    def apply_interest(self) -> None:
        """
        Apply the savings account interest rate to the current balance.

        Returns:
            None: Updates the account balance with interest.
        """
        new_balance = self.get_balance() * (1 + SavingAccount.RATE)
        self.set_balance(new_balance)

    def deposit(self, amount: float) -> bool:
        """
        Deposit money and apply interest after every five successful deposits.

        Args:
            amount (float): The amount of money to deposit.

        Returns:
            bool: True if the deposit succeeds, otherwise False.
        """
        if super().deposit(amount):
            self.__deposit_count += 1

            if self.__deposit_count % 5 == 0:
                self.apply_interest()

            return True

        return False

    def withdraw(self, amount: float) -> bool:
        """
        Withdraw money without allowing the balance to become negative.

        Args:
            amount (float): The amount of money to withdraw.

        Returns:
            bool: True if the withdrawal succeeds, otherwise False.
        """
        return super().withdraw(amount)

    def get_deposit_count(self) -> int:
        """
        Retrieve the number of successful savings deposits.

        Returns:
            int: The total number of successful deposits.
        """
        return self.__deposit_count

    def set_deposit_count(self, value: int) -> None:
        """
        Restore the savings deposit counter.

        Args:
            value (int): The saved number of successful deposits.

        Returns:
            None: Updates the deposit counter.
        """
        if isinstance(value, int) and value >= 0:
            self.__deposit_count = value
        else:
            self.__deposit_count = 0

    def set_balance(self, value: float) -> None:
        """
        Update the savings balance without allowing negative values.

        Args:
            value (float): The new account balance.

        Returns:
            None: Updates the savings account balance.
        """
        super().set_balance(value)

    def __str__(self) -> str:
        """
        Return the savings account details in a readable format.

        Returns:
            str: The savings account label and inherited account details.
        """
        return f"SAVING ACCOUNT: {super().__str__()}"




# REFERENCES AND DISCLOSURE:
#
# Lines 36–40, 53–59, and 89–93: AI assistance was used
# to implement additional numeric validation using
# math.isfinite() to prevent invalid account balances
# and transaction amounts.