from agent import ask_ai


def match_resume_with_jd(
    resume_text,
    job
):

    prompt = f"""
You are an AI career matching assistant.

Compare the candidate's resume with the
provided job information.

JOB TITLE:
{job.get("job_title", "")}

COMPANY:
{job.get("company", "")}

LOCATION:
{job.get("location", "")}

JOB TYPE:
{job.get("job_type", "")}

EXPERIENCE:
{job.get("experience", "")}

SALARY:
{job.get("salary", "")}

SKILLS:
{job.get("skills", "")}

EDUCATION:
{job.get("education", "")}

DESCRIPTION:
{job.get("description", "")}

RESPONSIBILITIES:
{job.get("responsibilities", "")}

KEYWORDS:
{job.get("keywords", "")}


CANDIDATE RESUME:

{resume_text}


Provide:

1. Overall match percentage
2. Matching skills
3. Missing skills
4. Matching education
5. Experience compatibility
6. Matching keywords
7. Important gaps
8. Recommendations
9. Final suitability verdict

Do not invent candidate information.
"""

    return ask_ai(
        prompt
    )