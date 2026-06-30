import orjson
from normalizers.email import normalize_email
from normalizers.phone import normalize_phone
from normalizers.skills import normalize_skill

from models.schema import (
    Candidate,
    Skill,
    Experience,
    Education,
)


def extract_ats(file_path: str) -> Candidate:
    """
    Reads an ATS JSON file and converts it into a Candidate object.
    """

    with open(file_path, "rb") as file:
        data = orjson.loads(file.read())

    candidate = Candidate(
        candidate_id=data.get("candidate_id"),
        full_name=data.get("full_name"),
        emails=[normalize_email(data["email"])] if data.get("email") else [],
        phones=[normalize_phone(data["phone"])] if data.get("phone") else [],
        location=data.get("location"),
        headline=data.get("headline"),
        years_experience=data.get("years_experience"),
    )

    # Skills
    for skill in data.get("skills", []):
        candidate.skills.append(
            Skill(
                name=normalize_skill(skill),
                confidence=1.0,
                sources=["ATS"]
            )
        )

    # Experience
    for exp in data.get("experience", []):
        candidate.experience.append(
            Experience(**exp)
        )

    # Education
    for edu in data.get("education", []):
        candidate.education.append(
            Education(**edu)
        )

    return candidate