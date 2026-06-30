from extractors.ats_extractor import extract_ats
from extractors.resume_extractor import extract_resume

from merger.merge import merge_candidates
from projection.projector import project_candidate


def test_projection():

    ats = extract_ats("input/ats.json")
    resume = extract_resume("input/resume.txt")

    candidate = merge_candidates(
        ats,
        resume
    )

    output = project_candidate(
        candidate,
        "config/default_config.json"
    )

    assert output["candidate_name"] == "Tanvi Utreja"
    assert output["primary_email"] == "tanvi.utreja@gmail.com"