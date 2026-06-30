from extractors.ats_extractor import extract_ats


def test_ats_extraction():
    candidate = extract_ats("input/ats.json")

    assert candidate.full_name == "Tanvi Utreja"
    assert candidate.location == "Noida, India"
    assert candidate.headline == "Software Engineer"

    assert len(candidate.skills) == 3
    assert candidate.skills[0].name == "Python"