from agent import ask_ai


def improve_resume(resume_text, target_role, job=None):
    """
    Improve a resume for a specific target role/job.
    Never invent candidate information.
    """

    job_context = ""

    if job:
        job_context = f"""
TARGET JOB INFORMATION

Job Title: {job.get("job_title", "")}
Company: {job.get("company", "")}
Experience: {job.get("experience", "")}
Skills: {job.get("skills", "")}
Education: {job.get("education", "")}
Keywords: {job.get("keywords", "")}
Responsibilities: {job.get("responsibilities", "")}
Description: {job.get("description", "")}
"""

    prompt = f"""
You are a professional ATS resume writer.

Target role:
{target_role}

{job_context}

Candidate resume:
{resume_text}

Create an improved ATS-friendly resume.

IMPORTANT:
- Do not invent education.
- Do not invent jobs.
- Do not invent internships.
- Do not invent projects.
- Do not invent certifications.
- Do not invent skills that the candidate does not have.
- Preserve factual information from the original resume.
- Improve wording and structure.
- Use relevant keywords from the target job only where they are genuinely supported.
- Use concise professional bullet points.

Return the complete improved resume.
"""

    return ask_ai(prompt)