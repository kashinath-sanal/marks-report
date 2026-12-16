# Marks Report

A Python student grade calculator that reads `students.csv`, calculates each student's grade, and prints the class average.

## Grading scale

- A: 90–100
- B: 80–89
- C: 70–79
- D: 60–69
- F: Below 60

## Run locally

```powershell
python grade_calculator.py students.csv grade-report.csv
```

Run tests:

```powershell
python -m unittest -v
```

The program creates `grade-report.csv` with student names, marks, and grades. GitHub Actions runs the tests and calculator automatically, then uploads the report as an artifact.