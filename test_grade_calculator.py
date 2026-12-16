import tempfile
import unittest
from pathlib import Path

from grade_calculator import calculate_grade, generate_report


class GradeCalculatorTests(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(59), "F")

    def test_generate_report_calculates_average(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "students.csv"
            output_path = Path(temp_dir) / "grade-report.csv"
            input_path.write_text(
                "Student Name,Marks\nAlice,90\nBob,70\n",
                encoding="utf-8",
            )

            average, results = generate_report(input_path, output_path)

            self.assertEqual(average, 80)
            self.assertEqual(results[0]["Grade"], "A")
            self.assertEqual(results[1]["Grade"], "C")
            self.assertTrue(output_path.exists())


if __name__ == "__main__":
    unittest.main()
