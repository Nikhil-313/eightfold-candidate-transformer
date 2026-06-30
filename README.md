# Multi-Source Candidate Data Transformer

## Overview

This project is a solution for the **Eightfold Engineering Intern (Jul–Dec 2026) Assignment**.

The application transforms candidate information collected from multiple sources into a single canonical candidate profile. It demonstrates data parsing, normalization, merging, configurable output generation, confidence scoring, and provenance tracking.

The implementation currently supports:

* **Structured Source:** Recruiter CSV
* **Unstructured Source:** Recruiter Notes (.txt)

The final output is generated as a configurable JSON profile using a runtime configuration file.

---

## Features

* Parse candidate information from multiple sources
* Normalize names, emails, phone numbers, and skills
* Merge information into a canonical candidate profile
* Track confidence for every field
* Track provenance (source of every field)
* Configurable output using `config.json`
* Generate final JSON through a Command Line Interface (CLI)
* Calculate overall confidence score

---

## Project Structure

```
candidate-data-transformer/
│
├── input/
│   ├── recruiter.csv
│   ├── notes.txt
│   └── config.json
│
├── output/
│   └── candidate.json
│
├── parsers/
│   ├── csv_parser.py
│   └── notes_parser.py
│
├── core/
│   ├── normalizer.py
│   ├── merger.py
│   └── projection.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Technologies Used

* Python 3
* Built-in `csv`
* Built-in `json`
* Built-in `argparse`
* Built-in `re`
* `pathlib`

---

## How to Run

### Clone the repository

```bash
git clone <repository-url>
cd candidate-data-transformer
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the environment

Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py --csv input/recruiter.csv --notes input/notes.txt --config input/config.json --output output/candidate.json
```

---

## Sample Output

The generated output contains:

* Canonical candidate profile
* Confidence score for each field
* Source(s) for each field
* Overall confidence score

Example:

```json
{
    "overall_confidence": 0.91,
    "full_name": {
        "value": "Nikhil Akkenapally",
        "confidence": 1.0,
        "sources": ["CSV"]
    }
}
```

---

## Design Decisions

* Used a modular architecture separating parsing, normalization, merging, and projection.
* Created a canonical candidate object before generating the final output.
* Implemented runtime-configurable projection through `config.json`.
* Used deterministic confidence values and provenance tracking for explainability.
* Implemented graceful handling of missing values using configurable behavior.

---

## Assumptions

* Each CSV contains one candidate record.
* Recruiter notes contain free-text information for the same candidate.
* CSV is considered the primary source for contact information.
* Recruiter notes are considered the primary source for skills and experience.

---

## Future Improvements

* Support Resume PDF parsing
* GitHub API integration
* LinkedIn profile parsing
* Automatic candidate ID generation
* Schema validation
* Unit tests for all modules

---

## Author

Nikhil Akkenapally
