
import unittest
import importlib.util
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).with_name("day5(23).py")

spec = importlib.util.spec_from_file_location("day5_project", MODULE_PATH)
day5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day5)


class TestContactManager(unittest.TestCase):

    def test_load_contacts_missing_file(self):
        with patch.object(day5, "FILE_NAME", "missing_test_contacts.json"):
            with patch("builtins.open", side_effect=FileNotFoundError):
                self.assertEqual(day5.load_contacts(), [])

    def test_add_contact_invalid_name(self):
        contacts = []

        with patch("builtins.input", side_effect=["", "1234567890", "test@example.com"]):
            day5.add_contact(contacts)

        self.assertEqual(contacts, [])

    def test_add_contact_invalid_phone(self):
        contacts = []

        with patch("builtins.input", side_effect=["Test User", "123", "test@example.com"]):
            day5.add_contact(contacts)

        self.assertEqual(contacts, [])

    def test_add_contact_invalid_email(self):
        contacts = []

        with patch("builtins.input", side_effect=["Test User", "1234567890", "invalid-email"]):
            day5.add_contact(contacts)

        self.assertEqual(contacts, [])

    def test_add_contact_success(self):
        contacts = []

        with patch("builtins.input", side_effect=["Test User", "1234567890", "test@example.com"]):
            with patch.object(day5, "save_contacts"):
                day5.add_contact(contacts)

        self.assertEqual(len(contacts), 1)
        self.assertEqual(contacts[0]["name"], "Test User")
        self.assertEqual(contacts[0]["phone"], "1234567890")
        self.assertEqual(contacts[0]["email"], "test@example.com")

    def test_add_contact_save_failure(self):
        contacts = []

        with patch("builtins.input", side_effect=["Test User", "1234567890", "test@example.com"]):
            with patch.object(day5, "save_contacts", side_effect=OSError):
                day5.add_contact(contacts)

        self.assertEqual(contacts, [])

    def test_view_contacts_empty(self):
        with patch("builtins.print") as mock_print:
            day5.view_contacts([])

        mock_print.assert_called_with("No contacts found.")

    def test_view_contacts_displays_contact(self):
        contacts = [{
            "name": "Test User",
            "phone": "1234567890",
            "email": "test@example.com"
        }]

        with patch("builtins.print") as mock_print:
            day5.view_contacts(contacts)

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )
        self.assertIn("Test User", printed_text)
        self.assertIn("1234567890", printed_text)
        self.assertIn("test@example.com", printed_text)


if __name__ == "__main__":
    unittest.main()
