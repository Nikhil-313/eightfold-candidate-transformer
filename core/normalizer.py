import re


def normalize_name(name):
    if not name:
        return None

    return " ".join(name.strip().title().split())


def normalize_email(email):
    if not email:
        return None

    return email.strip().lower()


def normalize_phone(phone):
    if not phone:
        return None

    digits = re.sub(r"\D", "", phone)

    if len(digits) == 10:
        return "+91" + digits

    return digits


def normalize_skills(skills):

    skill_mapping = {
        "js": "JavaScript",
        "javascript": "JavaScript",
        "py": "Python",
        "python": "Python",
        "java": "Java",
        "mongodb": "MongoDB",
        "spring boot": "Spring Boot"
    }

    normalized = []

    for skill in skills:
        key = skill.strip().lower()

        if key in skill_mapping:
            normalized.append(skill_mapping[key])
        else:
            normalized.append(skill.strip())

    return list(dict.fromkeys(normalized))