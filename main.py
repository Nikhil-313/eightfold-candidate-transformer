import argparse
import json

from parsers.csv_parser import parse_csv
from parsers.notes_parser import parse_notes

from core.merger import merge_candidate_data
from core.projection import load_config, project_candidate


def main():

    parser = argparse.ArgumentParser(
        description="Candidate Data Transformer"
    )

    parser.add_argument("--csv", required=True, help="Recruiter CSV file")
    parser.add_argument("--notes", required=True, help="Recruiter Notes file")
    parser.add_argument("--config", required=True, help="Configuration JSON")
    parser.add_argument("--output", required=True, help="Output JSON file")

    args = parser.parse_args()

    csv_data = parse_csv(args.csv)

    notes_data = parse_notes(args.notes)

    candidate = merge_candidate_data(csv_data, notes_data)

    config = load_config(args.config)

    final_candidate = project_candidate(candidate, config)

    confidence_values = []

    for field in final_candidate.values():

        if isinstance(field, dict) and "confidence" in field:
            confidence_values.append(field["confidence"])

    if confidence_values:
        overall_confidence = round(
            sum(confidence_values) / len(confidence_values),
            2
        )
    else:
        overall_confidence = 0.0

    final_candidate = {
        "overall_confidence": overall_confidence,
        **final_candidate
    }

    with open(args.output, "w", encoding="utf-8") as file:
        json.dump(final_candidate, file, indent=4)

    print(f"Candidate profile written to {args.output}")


if __name__ == "__main__":
    main()