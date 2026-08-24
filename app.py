import streamlit as st
from dotenv import load_dotenv

from resume_parser import extract_resume_text

from job_search import (
    search_jobs,
    get_dataset_info,
    get_filter_options,
    job_to_dict
)

from ats_checker import (
    calculate_ats_score
)

from jd_matcher import (
    match_resume_with_jd
)

from resume_builder import (
    improve_resume
)

from cover_letter import (
    generate_cover_letter
)

from tools import (
    generate_interview_questions,
    career_advice,
    explain_job_match
)


# =========================================================
# CONFIGURATION
# =========================================================

load_dotenv()

st.set_page_config(
    page_title="AI Job Search & Career Assistant",
    page_icon="💼",
    layout="wide"
)


# =========================================================
# SESSION STATE
# =========================================================

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "selected_job" not in st.session_state:
    st.session_state.selected_job = None


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title(
    "💼 Career Assistant"
)

menu = st.sidebar.radio(
    "Choose a feature",
    [
        "🏠 Dashboard",
        "🔍 Job Search",
        "📄 Resume Analyzer",
        "🎯 ATS Checker",
        "🔎 Resume-JD Match",
        "✍️ Resume Improver",
        "📝 Cover Letter",
        "🎤 Interview Preparation",
        "🎓 Career Advisor"
    ]
)


# =========================================================
# DASHBOARD
# =========================================================

if menu == "🏠 Dashboard":

    st.title(
        "💼 AI Job Search & Career Assistant"
    )

    st.write(
        "Find jobs, analyze your resume, "
        "check ATS compatibility and prepare "
        "for your career using AI."
    )

    st.divider()

    try:

        info = get_dataset_info()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Jobs",
                f"{info['total_jobs']:,}"
            )

        with col2:
            st.metric(
                "Companies",
                f"{info['companies']:,}"
            )

        with col3:
            st.metric(
                "Locations",
                f"{info['locations']:,}"
            )

        with col4:
            st.metric(
                "Job Types",
                f"{info['job_types']:,}"
            )

        st.success(
            "Your job-description CSV is connected."
        )

    except Exception as error:

        st.error(
            str(error)
        )

    st.divider()

    st.subheader(
        "🚀 What can you do?"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info(
            """
            🔍 **Job Search**

            Search the uploaded CSV by:
            - Role
            - Location
            - Experience
            - Job type
            - Education
            - Skills
            """
        )

    with col2:

        st.info(
            """
            📄 **Resume Analysis**

            Upload your resume and:
            - Extract text
            - Calculate ATS score
            - Find missing skills
            - Match jobs
            """
        )

    with col3:

        st.info(
            """
            🤖 **AI Career Tools**

            Generate:
            - Improved resume
            - Cover letters
            - Interview questions
            - Career plans
            """
        )

    st.divider()

    st.subheader(
        "📋 Dataset Columns"
    )

    try:

        info = get_dataset_info()

        st.code(
            "\n".join(
                info["columns"]
            )
        )

    except Exception:
        pass


# =========================================================
# JOB SEARCH
# =========================================================

elif menu == "🔍 Job Search":

    st.title(
        "🔍 Job Search"
    )

    st.caption(
        "Search directly from your job_descriptions.csv"
    )

    try:

        options = get_filter_options()

    except Exception as error:

        st.error(
            str(error)
        )

        st.stop()

    col1, col2 = st.columns(2)

    with col1:

        role = st.text_input(
            "Job Title / Skill",
            placeholder="Data Scientist"
        )

    with col2:

        location = st.text_input(
            "Location",
            placeholder="Kolkata"
        )

    col3, col4 = st.columns(2)

    with col3:

        job_type = st.selectbox(
            "Job Type",
            ["Any"] + options["job_types"]
        )

    with col4:

        experience = st.selectbox(
            "Experience",
            ["Any"] + options["experience"]
        )

    col5, col6 = st.columns(2)

    with col5:

        education = st.selectbox(
            "Education",
            ["Any"] + options["education"]
        )

    with col6:

        skills = st.text_input(
            "Skills",
            placeholder="Python, SQL, Machine Learning"
        )

    number = st.slider(
        "Maximum results",
        min_value=5,
        max_value=50,
        value=20
    )

    if st.button(
        "🔍 Search Jobs",
        type="primary"
    ):

        with st.spinner(
            "Searching the job database..."
        ):

            try:

                results = search_jobs(
                    job_role=role,
                    location=location,
                    job_type=job_type,
                    experience=experience,
                    education=education,
                    skills=skills,
                    max_results=number
                )

                if results.empty:

                    st.warning(
                        "No matching jobs found. "
                        "Try broader search terms."
                    )

                else:

                    st.success(
                        f"{len(results)} jobs found."
                    )

                    for index, row in results.iterrows():

                        job = job_to_dict(
                            row
                        )

                        title = (
                            job["job_title"]
                            or "Job Position"
                        )

                        company = (
                            job["company"]
                            or "Company not specified"
                        )

                        with st.expander(
                            f"💼 {title} | {company}"
                        ):

                            c1, c2, c3 = st.columns(3)

                            with c1:

                                st.write(
                                    f"📍 **Location:** "
                                    f"{job['location']}"
                                )

                                st.write(
                                    f"💼 **Job Type:** "
                                    f"{job['job_type']}"
                                )

                            with c2:

                                st.write(
                                    f"🧑‍💻 **Experience:** "
                                    f"{job['experience']}"
                                )

                                st.write(
                                    f"💰 **Salary:** "
                                    f"{job['salary']}"
                                )

                            with c3:

                                st.write(
                                    f"🎓 **Education:** "
                                    f"{job['education']}"
                                )

                            st.divider()

                            st.subheader(
                                "🛠 Skills"
                            )

                            st.write(
                                job["skills"]
                                or "Not specified"
                            )

                            st.subheader(
                                "📋 Description"
                            )

                            st.write(
                                job["description"]
                                or "Not specified"
                            )

                            st.subheader(
                                "📌 Responsibilities"
                            )

                            st.write(
                                job["responsibilities"]
                                or "Not specified"
                            )

                            st.subheader(
                                "🔑 Keywords"
                            )

                            st.write(
                                job["keywords"]
                                or "Not specified"
                            )

                            if st.button(
                                "Use this job",
                                key=f"use_{index}"
                            ):

                                st.session_state.selected_job = job

                                st.success(
                                    "Job selected. "
                                    "You can now use it in "
                                    "Resume-JD Match, Resume "
                                    "Improver and Cover Letter."
                                )
            except Exception as error:

             st.error(
                f"Error while searching jobs: {error}"
            )

# =========================================================
# RESUME ANALYZER
# =========================================================

elif menu == "📄 Resume Analyzer":

    st.title(
        "📄 Resume Analyzer"
    )

    resume_file = st.file_uploader(
        "Upload your resume",
        type=[
            "pdf",
            "docx",
            "txt"
        ]
    )

    if resume_file:

        if st.button(
            "📄 Extract Resume"
        ):

            try:

                text = extract_resume_text(
                    resume_file
                )

                st.session_state.resume_text = text

                st.success(
                    "Resume successfully extracted."
                )

                st.text_area(
                    "Resume Content",
                    text,
                    height=500
                )

            except Exception as error:

                st.error(
                    str(error)
                )


# =========================================================
# ATS CHECKER
# =========================================================

elif menu == "🎯 ATS Checker":

    st.title(
        "🎯 ATS Resume Checker"
    )

    resume_file = st.file_uploader(
        "Upload Resume",
        type=[
            "pdf",
            "docx",
            "txt"
        ],
        key="ats_resume"
    )

    jd = st.text_area(
        "Paste Job Description",
        height=350
    )

    if st.button(
        "🎯 Calculate ATS Score",
        type="primary"
    ):

        if not resume_file:

            st.error(
                "Please upload your resume."
            )

        elif not jd.strip():

            st.error(
                "Please enter a job description."
            )

        else:

            with st.spinner(
                "Analyzing resume..."
            ):

                try:

                    resume = extract_resume_text(
                        resume_file
                    )

                    result = calculate_ats_score(
                        resume,
                        jd
                    )

                    score = result["score"]

                    st.metric(
                        "ATS Score",
                        f"{score}%"
                    )

                    st.progress(
                        min(
                            max(
                                score,
                                0
                            ),
                            100
                        )
                        / 100
                    )

                    st.divider()

                    st.markdown(
                        result["analysis"]
                    )

                except Exception as error:

                    st.error(
                        str(error)
                    )


# =========================================================
# RESUME-JD MATCH
# =========================================================

elif menu == "🔎 Resume-JD Match":

    st.title(
        "🔎 Resume & Job Matching"
    )

    if st.session_state.selected_job:

        job = st.session_state.selected_job

        st.info(
            f"Selected Job: "
            f"{job['job_title']} — "
            f"{job['company']}"
        )

        use_selected = st.checkbox(
            "Use selected CSV job"
        )

    else:

        use_selected = False
        job = None

    resume_file = st.file_uploader(
        "Upload Resume",
        type=[
            "pdf",
            "docx",
            "txt"
        ],
        key="match_resume"
    )

    if not use_selected:

        jd = st.text_area(
            "Paste Job Description",
            height=350
        )

        if st.button(
            "🔎 Analyze Match"
        ):

            if not resume_file:
                st.error(
                    "Upload a resume."
                )

            elif not jd.strip():
                st.error(
                    "Enter a job description."
                )

            else:

                resume = extract_resume_text(
                    resume_file
                )

                custom_job = {
                    "job_title": "Custom Job",
                    "company": "",
                    "description": jd,
                    "skills": "",
                    "education": "",
                    "experience": "",
                    "responsibilities": "",
                    "keywords": ""
                }

                with st.spinner(
                    "Analyzing match..."
                ):

                    result = match_resume_with_jd(
                        resume,
                        custom_job
                    )

                st.markdown(
                    result
                )

    else:

        if st.button(
            "🔎 Analyze Selected Job"
        ):

            if not resume_file:

                st.error(
                    "Upload a resume."
                )

            else:

                resume = extract_resume_text(
                    resume_file
                )

                with st.spinner(
                    "Comparing resume with job..."
                ):

                    result = explain_job_match(
                        resume,
                        job
                    )

                st.markdown(
                    result
                )


# =========================================================
# RESUME IMPROVER
# =========================================================

elif menu == "✍️ Resume Improver":

    st.title(
        "✍️ AI Resume Improver"
    )

    resume_file = st.file_uploader(
        "Upload Resume",
        type=[
            "pdf",
            "docx",
            "txt"
        ],
        key="improve_resume"
    )

    target_role = st.text_input(
        "Target Job Role",
        placeholder="Data Analyst"
    )

    selected_job = st.session_state.selected_job

    if selected_job:

        st.info(
            f"Selected job: "
            f"{selected_job['job_title']} — "
            f"{selected_job['company']}"
        )

    if st.button(
        "✍️ Improve Resume",
        type="primary"
    ):

        if not resume_file:

            st.error(
                "Upload a resume."
            )

        elif not target_role.strip():

            st.error(
                "Enter your target job role."
            )

        else:

            with st.spinner(
                "AI is improving your resume..."
            ):

                try:

                    resume = extract_resume_text(
                        resume_file
                    )

                    improved = improve_resume(
                        resume,
                        target_role,
                        selected_job
                    )

                    st.subheader(
                        "Improved Resume"
                    )

                    st.text_area(
                        "Resume",
                        improved,
                        height=700
                    )

                except Exception as error:

                    st.error(
                        str(error)
                    )


# =========================================================
# COVER LETTER
# =========================================================

elif menu == "📝 Cover Letter":

    st.title(
        "📝 AI Cover Letter Generator"
    )

    selected_job = st.session_state.selected_job

    if selected_job:

        st.success(
            f"Selected job: "
            f"{selected_job['job_title']} — "
            f"{selected_job['company']}"
        )

        use_job = st.checkbox(
            "Use selected CSV job",
            value=True
        )

    else:

        use_job = False

    resume_file = st.file_uploader(
        "Upload Resume",
        type=[
            "pdf",
            "docx",
            "txt"
        ],
        key="cover_resume"
    )

    if use_job:

        company = selected_job["company"]

        job_title = selected_job["job_title"]

        job_description = selected_job["description"]

        st.write(
            f"**Company:** {company}"
        )

        st.write(
            f"**Position:** {job_title}"
        )

    else:

        company = st.text_input(
            "Company Name"
        )

        job_title = st.text_input(
            "Job Title"
        )

        job_description = st.text_area(
            "Job Description",
            height=300
        )

    if st.button(
        "📝 Generate Cover Letter",
        type="primary"
    ):

        if not resume_file:

            st.error(
                "Upload your resume."
            )

        elif not company.strip():

            st.error(
                "Enter company name."
            )

        elif not job_title.strip():

            st.error(
                "Enter job title."
            )

        elif not job_description.strip():

            st.error(
                "Enter job description."
            )

        else:

            with st.spinner(
                "Generating cover letter..."
            ):

                try:

                    resume = extract_resume_text(
                        resume_file
                    )

                    letter = generate_cover_letter(
                        resume,
                        company,
                        job_title,
                        job_description,
                        selected_job
                        if use_job
                        else None
                    )

                    st.subheader(
                        "Generated Cover Letter"
                    )

                    st.text_area(
                        "Cover Letter",
                        letter,
                        height=600
                    )

                except Exception as error:

                    st.error(
                        str(error)
                    )


# =========================================================
# INTERVIEW PREPARATION
# =========================================================

elif menu == "🎤 Interview Preparation":

    st.title(
        "🎤 Interview Preparation"
    )

    selected_job = st.session_state.selected_job

    if selected_job:

        st.success(
            f"Preparing for: "
            f"{selected_job['job_title']} — "
            f"{selected_job['company']}"
        )

        if st.button(
            "🎤 Generate Interview Questions"
        ):

            with st.spinner(
                "Preparing questions..."
            ):

                try:

                    result = generate_interview_questions(
                        selected_job
                    )

                    st.markdown(
                        result
                    )

                except Exception as error:

                    st.error(
                        str(error)
                    )

    else:

        st.info(
            "Search for a job first and click "
            "'Use this job', or enter a job manually."
        )

        title = st.text_input(
            "Job Title"
        )

        skills = st.text_area(
            "Required Skills"
        )

        description = st.text_area(
            "Job Description",
            height=300
        )

        if st.button(
            "🎤 Generate Questions"
        ):

            if not title or not description:

                st.error(
                    "Enter job title and description."
                )

            else:

                manual_job = {
                    "job_title": title,
                    "company": "",
                    "experience": "",
                    "skills": skills,
                    "education": "",
                    "responsibilities": "",
                    "description": description,
                    "keywords": ""
                }

                with st.spinner(
                    "Preparing questions..."
                ):

                    result = generate_interview_questions(
                        manual_job
                    )

                st.markdown(
                    result
                )


# =========================================================
# CAREER ADVISOR
# =========================================================

elif menu == "🎓 Career Advisor":

    st.title(
        "🎓 AI Career Advisor"
    )

    st.write(
        "Get a personalized career improvement plan."
    )

    resume_text = st.text_area(
        "Paste your resume",
        height=400
    )

    target_role = st.text_input(
        "Target Career",
        placeholder="Data Scientist"
    )

    if st.button(
        "🎓 Get Career Advice",
        type="primary"
    ):

        if not resume_text.strip():

            st.error(
                "Please enter your resume."
            )

        elif not target_role.strip():

            st.error(
                "Please enter your target career."
            )

        else:

            with st.spinner(
                "Creating your career plan..."
            ):

                try:

                    result = career_advice(
                        resume_text,
                        target_role
                    )

                    st.markdown(
                        result
                    )

                except Exception as error:

                    st.error(
                        str(error)
                    )


# =========================================================
# FOOTER
# =========================================================

st.sidebar.divider()

st.sidebar.caption(
    "AI Job Search & Career Assistant"
)

st.sidebar.caption(
    "Local Job CSV + Gemini AI"
)