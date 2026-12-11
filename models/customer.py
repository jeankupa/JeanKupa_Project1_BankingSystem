class Customer:
    """Represent a bank customer and store their personal information."""

    def __init__(
        self,
        full_name: str,
        username: str,
        email: str
    ) -> None:
        """
        Initialize a customer with their registration information.

        Args:
            full_name (str): The customer's full name.
            username (str): The customer's chosen username.
            email (str): The customer's email address.

        Returns:
            None: Initializes the customer object.
        """
        self.__full_name: str = full_name
        self.__username: str = username
        self.__email: str = email

    def get_full_name(self) -> str:
        """
        Retrieve the customer's full name.

        Returns:
            str: The customer's full name.
        """
        return self.__full_name

    def get_username(self) -> str:
        """
        Retrieve the customer's username.

        Returns:
            str: The customer's username.
        """
        return self.__username

    def get_email(self) -> str:
        """
        Retrieve the customer's email address.

        Returns:
            str: The customer's email address.
        """
        return self.__email
