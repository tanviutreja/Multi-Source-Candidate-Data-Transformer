from extractors.resume_extractor import extract_resume


def test_resume_extraction():

    candidate = extract_resume("input/resume.txt")

    assert candidate.full_name == "Tanvi Utreja"
    assert candidate.location == "Noida, India"

    assert len(candidate.skills) == 6

    assert candidate.experience[0].company == "ABC Technologies"

    assert candidate.education[0].institution == \
        "Jaypee University of Information Technology"