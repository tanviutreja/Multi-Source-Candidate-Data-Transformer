from models.schema import Candidate


def test_candidate_creation():
    candidate = Candidate(
        full_name="Tanvi Utreja",
        emails=["tanvi@gmail.com"]
    )

    assert candidate.full_name == "Tanvi Utreja"
    assert candidate.emails == ["tanvi@gmail.com"]