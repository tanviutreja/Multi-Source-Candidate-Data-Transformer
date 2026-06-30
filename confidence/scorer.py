from models.schema import Candidate


def calculate_confidence(candidate: Candidate) -> float:
    """
    Calculate an overall confidence score for a merged candidate profile.
    """

    score = 0.0

    if candidate.full_name:
        score += 0.15

    if candidate.emails:
        score += 0.15

    if candidate.phones:
        score += 0.15

    if candidate.location:
        score += 0.10

    if candidate.experience:
        score += 0.15

    if candidate.education:
        score += 0.10

    if candidate.skills:
        score += 0.20

    return round(min(score, 1.0), 2)