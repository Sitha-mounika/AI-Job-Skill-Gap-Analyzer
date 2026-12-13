
import re


def normalize_skill(skill):

    """
    Convert skill names into a standard format
    for comparison.
    """

    skill = skill.lower().strip()

    skill = re.sub(
        r"[^a-z0-9+#. ]",
        " ",
        skill
    )

    skill = re.sub(
        r"\s+",
        " ",
        skill
    )

    return skill


def compare_skills(job_analysis, candidate_skills):

    """
    Compare job requirements with candidate skills.

    Returns:
    - Matched skills
    - Missing skills
    - Match percentage
    """

    # Step 1: Get skills from job description

    job_skills = []

    # Required skills

    required_skills = job_analysis.get(
        "required_skills",
        []
    )

    # Preferred skills

    preferred_skills = job_analysis.get(
        "preferred_skills",
        []
    )

    job_skills.extend(required_skills)
    job_skills.extend(preferred_skills)

    # Technical skills

    technical_skills = job_analysis.get(
        "technical_skills",
        []
    )

    for skill in technical_skills:

        if isinstance(skill, dict):

            job_skills.append(
                skill.get("name", "")
            )

    # Soft skills

    soft_skills = job_analysis.get(
        "soft_skills",
        []
    )

    for skill in soft_skills:

        if isinstance(skill, dict):

            job_skills.append(
                skill.get("name", "")
            )

    # Step 2: Remove empty and duplicate skills

    unique_job_skills = []

    seen = set()

    for skill in job_skills:

        if not isinstance(skill, str):
            continue

        normalized = normalize_skill(skill)

        if normalized and normalized not in seen:

            unique_job_skills.append(skill)

            seen.add(normalized)

    # Step 3: Normalize candidate skills

    candidate_normalized = [
        normalize_skill(skill)
        for skill in candidate_skills
    ]

    # Step 4: Compare skills

    matched_skills = []

    missing_skills = []

    for job_skill in unique_job_skills:

        normalized_job_skill = normalize_skill(
            job_skill
        )

        found = any(
            normalized_job_skill == candidate_skill
            or (
                len(normalized_job_skill) >= 4
                and normalized_job_skill in candidate_skill
            )
            or (
                len(candidate_skill) >= 4
                and candidate_skill in normalized_job_skill
            )
            for candidate_skill in candidate_normalized
        )

        if found:

            matched_skills.append(job_skill)

        else:

            missing_skills.append(job_skill)

    # Step 5: Calculate match percentage

    total_skills = len(unique_job_skills)

    if total_skills > 0:

        match_percentage = (
            len(matched_skills) / total_skills
        ) * 100

    else:

        match_percentage = 0

    # Step 6: Return results

    return {

        "match_percentage": round(
            match_percentage,
            2
        ),

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "total_job_skills": total_skills

    }
