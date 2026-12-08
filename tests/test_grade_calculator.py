import unittest
from grade_calculator import calculate_grade


class GradeCalculatorTests(unittest.TestCase):
    def test_pass_grade(self):
        result = calculate_grade({
            "English": 78, "Mathematics": 85, "Science": 72,
            "Computer": 90, "Social Studies": 80
        })
        self.assertEqual(result["total"], 405)
        self.assertEqual(result["percentage"], 81.0)
        self.assertEqual(result["grade"], "A")
        self.assertEqual(result["status"], "Pass")

    def test_fail_if_any_subject_below_33(self):
        result = calculate_grade({
            "English": 90, "Mathematics": 90, "Science": 90,
            "Computer": 90, "Social Studies": 20
        })
        self.assertEqual(result["grade"], "F")
        self.assertEqual(result["status"], "Fail")


if __name__ == "__main__":
    unittest.main()
