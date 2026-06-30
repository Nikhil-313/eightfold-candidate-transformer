from core.normalizer import (
    normalize_name,
    normalize_email,
    normalize_phone,
    normalize_skills,
)


def build_field(value, confidence, source):
    return {
        "value": value,
        "confidence": confidence,
        "sources": [source],
    }

def calculate_confidence(value, default_confidence):
    """
    Returns confidence only if a value exists.
    Missing values receive 0.0 confidence.
    """
    if value is None:
        return 0.0

    if isinstance(value, str) and value.strip() == "":
        return 0.0

    if isinstance(value, list) and len(value) == 0:
        return 0.0

    return default_confidence


def merge_candidate_data(csv_data, notes_data):

    candidate = {}

    name = normalize_name(csv_data.get("full_name"))
    candidate["full_name"] = build_field(
        name,
        calculate_confidence(name, 1.0),
        "CSV"
    )

    email = normalize_email(csv_data.get("email"))
    candidate["email"] = build_field(
        email,
        calculate_confidence(email, 1.0),
        "CSV"
    )

    phone = normalize_phone(csv_data.get("phone"))
    candidate["phone"] = build_field(
        phone,
        calculate_confidence(phone, 0.95),
        "CSV"
    )

    company = csv_data.get("current_company")
    candidate["current_company"] = build_field(
        company,
        calculate_confidence(company, 0.90),
        "CSV"
    )

    skills = normalize_skills(notes_data.get("skills", []))
    candidate["skills"] = build_field(
        skills,
        calculate_confidence(skills, 0.85),
        "Notes"
    )

    experience = notes_data.get("experience")
    candidate["experience"] = build_field(
        experience,
        calculate_confidence(experience, 0.80),
        "Notes"
    )

    education = notes_data.get("education")
    candidate["education"] = build_field(
        education,
        calculate_confidence(education, 0.90),
        "Notes"
    )

    return candidate