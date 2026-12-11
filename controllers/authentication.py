import csv
import hashlib
import hmac
import os
from pathlib import Path

from models.customer import Customer


class AuthenticationController:
    """Handle customer registration and login."""

    def __init__(self) -> None:
        """
        Set up the customer CSV file.

        Returns:
            None: Creates the file if it does not exist.
        """
        self.__data_file = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "customers.csv"
        )

        self.__data_file.parent.mkdir(parents=True, exist_ok=True)

        if (
            not self.__data_file.exists()
            or self.__data_file.stat().st_size == 0
        ):
            with self.__data_file.open(
                "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow([
                    "full_name",
                    "username",
                    "email",
                    "salt",
                    "password_hash"
                ])

    def register_customer(
        self,
        full_name: str,
        username: str,
        email: str,
        password: str,
        confirm_password: str
    ) -> tuple[bool, str]:
        """
        Check registration details and save a new customer.

        Args:
            full_name (str): Customer's full name.
            username (str): Chosen username.
            email (str): Customer's email.
            password (str): Chosen password.
            confirm_password (str): Password confirmation.

        Returns:
            tuple[bool, str]: Registration result and message.
        """
        full_name = full_name.strip()
        username = username.strip()
        email = email.strip().lower()

        if not all([
            full_name, username, email, password, confirm_password
        ]):
            return False, "Please complete all fields."

        if (
            "@" not in email
            or email.count("@") != 1
            or "." not in email.split("@")[-1]
        ):
            return False, "Please enter a valid email address."

        if password != confirm_password:
            return False, "Passwords do not match."

        if len(password) < 8:
            return False, "Password must contain at least 8 characters."

        try:
            with self.__data_file.open(
                "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["username"].lower() == username.lower():
                        return False, "Username already exists."

                    if row["email"].lower() == email:
                        return False, "Email is already registered."

            customer = Customer(full_name, username, email)

            salt = os.urandom(16).hex()

            password_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt.encode("utf-8"),
                100000
            ).hex()

            with self.__data_file.open(
                "a", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow([
                    customer.get_full_name(),
                    customer.get_username(),
                    customer.get_email(),
                    salt,
                    password_hash
                ])

            return True, "Account created successfully."

        except (OSError, csv.Error, KeyError) as error:
            return False, f"Unable to save account: {error}"

    def authenticate_customer(
        self,
        username: str,
        password: str
    ) -> tuple[bool, str, str]:
        """
        Check a customer's username and password.

        Args:
            username (str): Customer's username.
            password (str): Customer's password.

        Returns:
            tuple[bool, str, str]: Login result, message, and customer name.
        """
        if not username.strip() or not password:
            return False, "Enter your username and password.", ""

        try:
            with self.__data_file.open(
                "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["username"].lower() == username.strip().lower():
                        password_hash = hashlib.pbkdf2_hmac(
                            "sha256",
                            password.encode("utf-8"),
                            row["salt"].encode("utf-8"),
                            100000
                        ).hex()

                        if hmac.compare_digest(
                            password_hash,
                            row["password_hash"]
                        ):
                            return (
                                True,
                                "Login successful.",
                                row["full_name"]
                            )

                        return False, "Incorrect password.", ""

            return False, "Username not found.", ""

        except (OSError, csv.Error, KeyError) as error:
            return False, f"Unable to log in: {error}", ""






# REFERENCES AND DISCLOSURE

## Lines 20–42: Consulted Python pathlib documentation
# to understand file path handling and directory management.
# https://docs.python.org/3/library/pathlib.html

# Lines 102–109: AI assistance was used to generate the
# password security implementation using PBKDF2-HMAC
# and random salt generation.
#
# Lines 154–164: AI assistance was used to implement
# password hashing and secure password comparison.
#
