from models.schema import Candidate, Provenance
from confidence.scorer import calculate_confidence

def merge_candidates(ats: Candidate, resume: Candidate) -> Candidate:
    merged = Candidate()

    # ---------- Basic Fields ----------

    if ats.candidate_id:
        merged.candidate_id = ats.candidate_id
        merged.provenance.append(
            Provenance(field="candidate_id", source="ATS", method="direct")
        )
    elif resume.candidate_id:
        merged.candidate_id = resume.candidate_id
        merged.provenance.append(
            Provenance(field="candidate_id", source="Resume", method="direct")
        )

    if ats.full_name:
        merged.full_name = ats.full_name
        merged.provenance.append(
            Provenance(field="full_name", source="ATS", method="preferred")
        )
    elif resume.full_name:
        merged.full_name = resume.full_name
        merged.provenance.append(
            Provenance(field="full_name", source="Resume", method="preferred")
        )

    if ats.location:
        merged.location = ats.location
        merged.provenance.append(
            Provenance(field="location", source="ATS", method="preferred")
        )
    elif resume.location:
        merged.location = resume.location
        merged.provenance.append(
            Provenance(field="location", source="Resume", method="preferred")
        )

    if ats.headline:
        merged.headline = ats.headline
        merged.provenance.append(
            Provenance(field="headline", source="ATS", method="preferred")
        )
    elif resume.headline:
        merged.headline = resume.headline
        merged.provenance.append(
            Provenance(field="headline", source="Resume", method="preferred")
        )

    merged.years_experience = (
        ats.years_experience
        if ats.years_experience is not None
        else resume.years_experience
    )

    if ats.years_experience is not None:
        merged.provenance.append(
            Provenance(field="years_experience", source="ATS", method="preferred")
        )
    elif resume.years_experience is not None:
        merged.provenance.append(
            Provenance(field="years_experience", source="Resume", method="preferred")
        )

    # ---------- Emails ----------

    merged.emails = list(set(ats.emails + resume.emails))

    if merged.emails:
        source = "ATS+Resume" if ats.emails and resume.emails else ("ATS" if ats.emails else "Resume")
        merged.provenance.append(
            Provenance(field="emails", source=source, method="merged")
        )

    # ---------- Phones ----------

    merged.phones = list(set(ats.phones + resume.phones))

    if merged.phones:
        source = "ATS+Resume" if ats.phones and resume.phones else ("ATS" if ats.phones else "Resume")
        merged.provenance.append(
            Provenance(field="phones", source=source, method="merged")
        )

    # ---------- Skills ----------

    skill_map = {}

    for skill in ats.skills:
        skill_map[skill.name] = skill

    for skill in resume.skills:
        if skill.name in skill_map:
            existing = skill_map[skill.name]

            existing.sources = sorted(
                list(set(existing.sources + skill.sources))
            )

            existing.confidence = max(
                existing.confidence or 0,
                skill.confidence or 0
            )
        else:
            skill_map[skill.name] = skill

    merged.skills = list(skill_map.values())

    merged.provenance.append(
        Provenance(
            field="skills",
            source="ATS+Resume",
            method="union"
        )
    )

    # ---------- Experience ----------

    merged.experience = ats.experience + resume.experience

    if merged.experience:
        merged.provenance.append(
            Provenance(field="experience", source="ATS+Resume", method="merged")
        )

    # ---------- Education ----------

    merged.education = ats.education + resume.education

    if merged.education:
        merged.provenance.append(
            Provenance(field="education", source="ATS+Resume", method="merged")
        )
    merged.overall_confidence = calculate_confidence(merged)
    return merged