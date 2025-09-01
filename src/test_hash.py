import hashlib


def check_password_with_sha256(plain_password, hashed_password_from_php, salt=None):
    """
    Checks a plain-text password against a SHA256 hashed password.
    This assumes the salt is known and used consistently, or not used.

    Args:
        plain_password (str): The password entered by the user.
        hashed_password_from_php (str): The hashed password string.
        salt (str, optional): The salt used during hashing. Defaults to None.

    Returns:
        bool: True if the passwords match, False otherwise.
    """
    if salt:
        # Hash with salt
        combined = (plain_password + salt).encode("utf-8")
    else:
        # Hash without salt
        combined = plain_password.encode("utf-8")

    calculated_hash = hashlib.sha256(combined).hexdigest()
    return calculated_hash == hashed_password_from_php


# Example usage (assuming no salt for simplicity, but you MUST use salt normally)
php_hashed_password_sha256 = "$2y$10$MDtutOwtZc.tNDLWcEvuP.oAtyZT.GWJt9S/M7ABjJbug7VaydJXG"  # Example SHA256 hash for "password"
user_entered_password = "1234"

if check_password_with_sha256(user_entered_password, php_hashed_password_sha256):
    print("Password matches!")
else:
    print("Password does not match.")
