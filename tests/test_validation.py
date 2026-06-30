from extractors.ats_extractor import extract_ats
from extractors.resume_extractor import extract_resume

from merger.merge import merge_candidates
from validator.validator import validate_candidate


def test_validation():

    ats = extract_ats("input/ats.json")
    resume = extract_resume("input/resume.txt")

    candidate = merge_candidates(
        ats,
        resume
    )

    errors = validate_candidate(candidate)

    assert len(errors) == 0