import unittest
from main import student_summary

class Tests(unittest.TestCase):
    def test_percentage(self):
        row = {"name": "Test", "marks": {"A": 80, "B": 100}}
        self.assertEqual(student_summary(row)["percentage"], 90)

if __name__ == "__main__":
    unittest.main()
