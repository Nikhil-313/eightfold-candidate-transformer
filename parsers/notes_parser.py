from pathlib import Path
import re


def parse_notes(file_path):
    """
    Reads recruiter notes and extracts basic candidate information.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Notes file not found: {file_path}")

    text = file_path.read_text(encoding="utf-8")

    skills = []
    known_skills = [
        "Java",
        "Python",
        "Spring Boot",
        "MongoDB",
        "JavaScript",
        "React",
        "SQL"
    ]

    for skill in known_skills:
        if skill.lower() in text.lower():
            skills.append(skill)

    experience = None
    match = re.search(r"(\d+)\s+years?", text, re.IGNORECASE)
    if match:
        experience = match.group(1) + " years"

    education = None
    if "B.Tech" in text:
        education = "B.Tech"

    return {
        "skills": skills,
        "experience": experience,
        "education": education
    }