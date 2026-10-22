import unittest
import day5


class TestContactManager(unittest.TestCase):

    def setUp(self):
        day5.contacts = []

    def test_add_contact(self):
        day5.contacts.append({
            "name": "Test User",
            "phone": "1234567890"
        })

        self.assertEqual(len(day5.contacts), 1)
        self.assertEqual(day5.contacts[0]["name"], "Test User")
        self.assertEqual(day5.contacts[0]["phone"], "1234567890")


if __name__ == "__main__":
    unittest.main()