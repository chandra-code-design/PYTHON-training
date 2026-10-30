
# Story 4: Library Management System
# This file contains reusable input validation functions.


# Validate that an ID is a positive integer
def validate_id(value: str) -> int:
    """Convert an ID to an integer and check that it is positive."""

    try:
        item_id = int(value)

    except (ValueError, TypeError):
        raise ValueError("ID must be a valid whole number.")

    if item_id <= 0:
        raise ValueError("ID must be greater than zero.")

    return item_id


# Validate that a text value is not empty
def validate_text(value: str, field_name: str) -> str:
    """Check that a text value is not empty."""

    if not isinstance(value, str) or not value.strip():
        raise ValueError(field_name + " cannot be empty.")

    return value.strip()


# Validate an email address
def validate_email(email: str) -> str:
    """Check that an email address has a basic valid format."""

    email = validate_text(email, "Email")

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please enter a valid email address.")

    return email


# Test the validation functions
if __name__ == "__main__":
    try:
        print("Validated ID:", validate_id("5"))
        print("Validated name:", validate_text("Chandra", "Name"))
        print("Validated email:", validate_email("chandra@example.com"))

    except ValueError as error:
        print("Validation error:", error)

    print("Validation tests completed!")
