
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from contact import Contact


def test_contact_creation():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")

    assert contact.name == "Chandra"
    assert contact.phone == "9876543210"
    assert contact.email == "chandra@example.com"


def test_contact_name():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    assert contact.name == "Chandra"


def test_contact_phone():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    assert contact.phone == "9876543210"


def test_contact_email():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    assert contact.email == "chandra@example.com"


def test_get_details():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    assert contact.get_details() == "Chandra | 9876543210 | chandra@example.com"


def test_display(capsys):
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.display()
    output = capsys.readouterr().out

    assert "Name: Chandra" in output
    assert "Phone: 9876543210" in output
    assert "Email: chandra@example.com" in output


def test_update_phone():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("9123456780")
    assert contact.phone == "9123456780"


def test_update_phone_another_valid_number():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("9988776655")
    assert contact.phone == "9988776655"


def test_invalid_phone_too_short():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("123")
    assert contact.phone == "9876543210"


def test_invalid_phone_too_long():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("12345678901")
    assert contact.phone == "9876543210"


def test_invalid_phone_with_letters():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("12345abcde")
    assert contact.phone == "9876543210"


def test_invalid_phone_with_spaces():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("123 567890")
    assert contact.phone == "9876543210"


def test_invalid_phone_with_special_characters():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("123-567890")
    assert contact.phone == "9876543210"


def test_invalid_empty_phone():
    contact = Contact("Chandra", "9876543210", "chandra@example.com")
    contact.update_phone("")
    assert contact.phone == "9876543210"
