import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from student_management import calculate_average, calculate_grade


class AcademicFunctionsTests(unittest.TestCase):
    def test_average(self):
        self.assertEqual(calculate_average([80, 90, 100]), 90)

    def test_empty_average(self):
        self.assertEqual(calculate_average([]), 0.0)

    def test_grade_thresholds(self):
        cases = [(95, "A"), (85, "B"), (75, "C"), (65, "D"), (55, "E"), (49.9, "F")]
        for average, grade in cases:
            with self.subTest(average=average):
                self.assertEqual(calculate_grade(average), grade)


if __name__ == "__main__":
    unittest.main()
