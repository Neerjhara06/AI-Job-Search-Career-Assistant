from agent import ask_ai


def generate_cover_letter(
    resume_text,
    company,
    job_title,
    job_description,
    job=None
):
    """
    Generate a personalized cover letter.
    """

    job_details = ""

    if job:
        job_details = f"""
Company:
{job.get("company", company)}

Job Title:
{job.get("job_title", job_title)}

Location:
{job.get("location", "")}

Job Type:
{job.get("job_type", "")}

Experience:
{job.get("experience", "")}

Skills:
{job.get("skills", "")}

Education:
{job.get("education", "")}

Responsibilities:
{job.get("responsibilities", "")}

Keywords:
{job.get("keywords", "")}

Description:
{job.get("description", job_description)}
"""

    else:
        job_details = f"""
Company:
{company}

Job Title:
{job_title}

Job Description:
{job_description}
"""

    prompt = f"""
Write a professional job application cover letter.

{job_details}

Candidate resume:
{resume_text}

Requirements:

- Address the position professionally.
- Explain why the candidate is interested.
- Highlight relevant skills from the resume.
- Connect the candidate's background to the job.
- Do not invent experience.
- Do not invent qualifications.
- Do not make unsupported claims.
- Keep it approximately 300-400 words.
- Make it suitable for an internship or entry-level application when appropriate.
"""

    return ask_ai(prompt)