from job_search import (
    search_jobs,
    job_to_dict
)

from agent import ask_ai


def find_jobs(
    role="",
    location="",
    job_type="Any",
    experience="Any",
    education="Any",
    skills="",
    max_results=10
):
    """
    Search jobs from the local CSV.
    """

    results = search_jobs(
        job_role=role,
        location=location,
        job_type=job_type,
        experience=experience,
        education=education,
        skills=skills,
        max_results=max_results
    )

    jobs = []

    for _, row in results.iterrows():

        jobs.append(
            job_to_dict(row)
        )

    return jobs


def generate_interview_questions(
    job
):
    """
    Generate interview questions for a selected job.
    """

    prompt = f"""
You are an expert interview coach.

Prepare interview questions for this job.

JOB TITLE:
{job.get("job_title", "")}

COMPANY:
{job.get("company", "")}

EXPERIENCE:
{job.get("experience", "")}

SKILLS:
{job.get("skills", "")}

EDUCATION:
{job.get("education", "")}

RESPONSIBILITIES:
{job.get("responsibilities", "")}

DESCRIPTION:
{job.get("description", "")}

KEYWORDS:
{job.get("keywords", "")}

Generate:

1. 10 technical questions
2. 5 HR questions
3. 5 behavioral questions
4. Important topics to revise
5. Short guidance for answering each question

Keep the questions relevant to the actual job.
"""

    return ask_ai(prompt)


def career_advice(
    resume,
    target_role
):
    """
    Generate a personalized career plan.
    """

    prompt = f"""
You are an AI career advisor.

Candidate resume:
{resume}

Target career:
{target_role}

Analyze the candidate and provide:

1. Current strengths
2. Skill gaps
3. Skills to learn
4. Recommended projects
5. Recommended certifications
6. Resume improvements
7. Interview preparation
8. Job-search strategy
9. 30-day action plan

Do not invent information about the candidate.
"""

    return ask_ai(prompt)


def explain_job_match(
    resume,
    job
):
    """
    Explain why a job matches the candidate.
    """

    prompt = f"""
Compare this candidate with this job.

CANDIDATE RESUME:
{resume}

JOB:
Title: {job.get("job_title", "")}
Company: {job.get("company", "")}
Experience: {job.get("experience", "")}
Skills: {job.get("skills", "")}
Education: {job.get("education", "")}
Responsibilities: {job.get("responsibilities", "")}
Description: {job.get("description", "")}
Keywords: {job.get("keywords", "")}

Return:

MATCH SCORE:
Give a percentage from 0-100.

STRONG MATCHES:
List them.

SKILL GAPS:
List them.

EDUCATION MATCH:
Explain.

EXPERIENCE MATCH:
Explain.

RECOMMENDATION:
Explain whether the candidate should apply.

Do not invent candidate information.
"""

    return ask_ai(prompt)