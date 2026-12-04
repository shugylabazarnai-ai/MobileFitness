import unittest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from user import User


class TestUser(unittest.TestCase):

    def test_user_creation(self):
        user = User("101", "Ali", 20, 8000)

        self.assertEqual(user.user_id, "101")
        self.assertEqual(user.name, "Ali")
        self.assertEqual(user.age, 20)
        self.assertEqual(user.steps, 8000)

    def test_user_display(self):
        user = User("102", "Dana", 19, 6000)

        result = user.display()

        self.assertIn("Dana", result)
        self.assertIn("6000", result)


if __name__ == "__main__":
    unittest.main()