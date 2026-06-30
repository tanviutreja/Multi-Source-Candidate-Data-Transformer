import re

from models.schema import (
    Candidate,
    Skill,
    Experience,
    Education
)

from normalizers.email import normalize_email
from normalizers.phone import normalize_phone
from normalizers.skills import normalize_skill


EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
PHONE_REGEX = r"(\+?\d[\d\s\-]{8,}\d)"

KNOWN_SKILLS = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Docker",
    "Git",
    "C++",
    "JavaScript",
    "React",
    "Node.js",
    "AWS"
]


def extract_resume(file_path: str) -> Candidate:
    """
    Reads a resume text file and converts it into a Candidate object.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    candidate = Candidate()

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # -------------------------
    # Name
    # -------------------------

    if lines:
        candidate.full_name = lines[0]

    # -------------------------
    # Email
    # -------------------------

    email = re.search(EMAIL_REGEX, text)

    if email:
        candidate.emails.append(
            normalize_email(email.group())
        )

    # -------------------------
    # Phone
    # -------------------------

    phone = re.search(PHONE_REGEX, text)

    if phone:
        candidate.phones.append(
            normalize_phone(phone.group())
        )

    # -------------------------
    # Location
    # -------------------------

    for line in lines:
        if line.lower().startswith("location"):
            candidate.location = line.split(":", 1)[1].strip()
            break

    # -------------------------
    # Skills
    # -------------------------

    lower_text = text.lower()

    for skill in KNOWN_SKILLS:

        if skill.lower() in lower_text:

            candidate.skills.append(
                Skill(
                    name=normalize_skill(skill),
                    confidence=0.8,
                    sources=["Resume"]
                )
            )

    # =====================================================
    # Experience Extraction
    # =====================================================

    if "Experience" in lines:

        idx = lines.index("Experience")

        try:
            title = lines[idx + 1]
            company = lines[idx + 2]
            duration = lines[idx + 3]

            start = None
            end = None

            if "-" in duration:
                parts = [p.strip() for p in duration.split("-")]

                if len(parts) == 2:
                    start = parts[0]
                    end = parts[1]

            candidate.experience.append(
                Experience(
                    company=company,
                    title=title,
                    start=start,
                    end=end,
                    summary=None
                )
            )

        except IndexError:
            pass

    # =====================================================
    # Education Extraction
    # =====================================================

    if "Education" in lines:

        idx = lines.index("Education")

        try:
            institution = lines[idx + 1]
            degree = lines[idx + 2]
            field = lines[idx + 3]

            candidate.education.append(
                Education(
                    institution=institution,
                    degree=degree,
                    field=field,
                    end_year=None
                )
            )

        except IndexError:
            pass

    return candidate