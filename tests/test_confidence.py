from extractors.ats_extractor import extract_ats
from extractors.resume_extractor import extract_resume

from merger.merge import merge_candidates


def test_confidence():

    ats = extract_ats("input/ats.json")
    resume = extract_resume("input/resume.txt")

    candidate = merge_candidates(
        ats,
        resume
    )

    assert candidate.overall_confidence == 1.0