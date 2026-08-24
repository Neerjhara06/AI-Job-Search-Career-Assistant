import re

from agent import ask_ai


def calculate_ats_score(
    resume_text,
    job_description
):

    prompt = f"""
You are an expert Applicant Tracking System (ATS)
resume evaluator.

Analyze the resume against the job description.

Return the following sections:

ATS SCORE:
Give a score from 0 to 100.

MATCHED SKILLS:
List skills present in both.

MISSING SKILLS:
List important skills missing from the resume.

MATCHED KEYWORDS:
List matching keywords.

MISSING KEYWORDS:
List important missing keywords.

EXPERIENCE MATCH:
Explain the match.

EDUCATION MATCH:
Explain the match.

IMPROVEMENTS:
Give specific recommendations.

FINAL VERDICT:
Explain how suitable the resume is.

Do not invent information.

========================
RESUME
========================

{resume_text}

========================
JOB DESCRIPTION
========================

{job_description}
"""

    result = ask_ai(
        prompt
    )

    score = 0

    match = re.search(
        r"(?:ATS SCORE|SCORE)"
        r"\s*[:\-]?\s*(\d{1,3})",
        result,
        re.IGNORECASE
    )

    if match:

        score = min(
            int(match.group(1)),
            100
        )

    return {
        "score": score,
        "analysis": result
    }