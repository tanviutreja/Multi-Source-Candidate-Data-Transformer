from extractors.ats_extractor import extract_ats
from extractors.resume_extractor import extract_resume

from merger.merge import merge_candidates


def test_merge():

    ats = extract_ats("input/ats.json")
    resume = extract_resume("input/resume.txt")

    merged = merge_candidates(
        ats,
        resume
    )

    assert merged.full_name == "Tanvi Utreja"

    assert len(merged.skills) == 6

    assert merged.overall_confidence == 1.0