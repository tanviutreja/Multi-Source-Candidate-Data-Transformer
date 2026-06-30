import re

from models.schema import Candidate

EMAIL_REGEX = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"


def validate_candidate(candidate: Candidate):
    """
    Validate a candidate profile.

    Returns:
        List[str] : Validation errors
    """

    errors = []

    if not candidate.full_name:
        errors.append("Missing full name.")

    for email in candidate.emails:
        if not re.match(EMAIL_REGEX, email):
            errors.append(f"Invalid email: {email}")

    for phone in candidate.phones:
        if not phone.startswith("+"):
            errors.append(f"Phone is not in E.164 format: {phone}")

    if len(candidate.skills) == 0:
        errors.append("Candidate has no skills.")

    return errors