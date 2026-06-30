import csv
from pathlib import Path


def parse_csv(file_path):
    """
    Reads recruiter CSV data and returns it as a dictionary.
    Assumes the CSV contains a single candidate record.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    with open(file_path, mode="r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            return dict(row)

    return {}