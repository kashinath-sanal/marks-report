import argparse
import csv
from pathlib import Path


def calculate_grade(mark: float) -> str:
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"


def generate_report(input_path: Path, output_path: Path) -> tuple[float, list[dict[str, object]]]:
    results: list[dict[str, object]] = []

    with input_path.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None or "Student Name" not in reader.fieldnames or "Marks" not in reader.fieldnames:
            raise ValueError("CSV must contain 'Student Name' and 'Marks' columns")

        for line_number, row in enumerate(reader, start=2):
            name = (row.get("Student Name") or "").strip()
            mark_text = (row.get("Marks") or "").strip()
            if not name:
                raise ValueError(f"Missing student name on line {line_number}")

            try:
                mark = float(mark_text)
            except ValueError:
                raise ValueError(f"Invalid mark for {name}: {mark_text}") from None

            if not 0 <= mark <= 100:
                raise ValueError(f"Mark for {name} must be between 0 and 100")

            results.append({"Student Name": name, "Marks": mark, "Grade": calculate_grade(mark)})

    if not results:
        raise ValueError("CSV contains no student records")

    average = sum(float(row["Marks"]) for row in results) / len(results)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["Student Name", "Marks", "Grade"])
        writer.writeheader()
        writer.writerows(results)

    return average, results


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate grades and average marks from a CSV file")
    parser.add_argument("input", nargs="?", default="students.csv", type=Path)
    parser.add_argument("output", nargs="?", default="grade-report.csv", type=Path)
    args = parser.parse_args()

    average, results = generate_report(args.input, args.output)
    print(f"Processed {len(results)} students")
    print(f"Class average: {average:.2f}")


if __name__ == "__main__":
    main()
