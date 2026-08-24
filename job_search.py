import os
import re
import pandas as pd
import streamlit as st


# ============================================================
# DATASET CONFIGURATION
# ============================================================

CSV_PATH = os.path.join(
    "data",
    "job_descriptions.csv"
)


# Exact columns from your uploaded CSV
REQUIRED_COLUMNS = [
    "job_title",
    "company",
    "location",
    "job_type",
    "experience",
    "salary",
    "skills",
    "education",
    "description",
    "responsibilities",
    "keywords"
]


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_jobs():
    """
    Load the job description CSV.

    The CSV is expected to contain:
        job_title
        company
        location
        job_type
        experience
        salary
        skills
        education
        description
        responsibilities
        keywords
    """

    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(
            f"Job dataset not found:\n{CSV_PATH}\n\n"
            "Place job_descriptions.csv inside the data folder."
        )

    df = pd.read_csv(
        CSV_PATH,
        low_memory=False
    )

    # Clean column names
    df.columns = [
        str(column).strip()
        for column in df.columns
    ]

    # Check required columns
    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            "The CSV is missing these required columns:\n"
            + "\n".join(
                f"- {column}"
                for column in missing_columns
            )
        )

    # Replace missing values
    for column in REQUIRED_COLUMNS:
        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    return df


# ============================================================
# TEXT SEARCH HELPER
# ============================================================

def contains_text(
    series,
    search_text
):
    """
    Case-insensitive search.
    """

    if not search_text:
        return pd.Series(
            True,
            index=series.index
        )

    return (
        series
        .fillna("")
        .astype(str)
        .str.contains(
            re.escape(search_text),
            case=False,
            regex=True,
            na=False
        )
    )


# ============================================================
# SEARCH JOBS
# ============================================================

def search_jobs(
    job_role="",
    location="",
    job_type="Any",
    experience="Any",
    education="Any",
    skills="",
    max_results=20
):
    """
    Search jobs using the actual CSV columns.
    """

    df = load_jobs()

    result = df.copy()

    # --------------------------------------------------------
    # Job title / role
    # --------------------------------------------------------

    if job_role.strip():

        role = job_role.strip()

        role_mask = (
            contains_text(
                result["job_title"],
                role
            )
            |
            contains_text(
                result["description"],
                role
            )
            |
            contains_text(
                result["skills"],
                role
            )
            |
            contains_text(
                result["keywords"],
                role
            )
        )

        result = result[role_mask]

    # --------------------------------------------------------
    # Location
    # --------------------------------------------------------

    if location.strip():

        result = result[
            contains_text(
                result["location"],
                location.strip()
            )
        ]

    # --------------------------------------------------------
    # Job Type
    # --------------------------------------------------------

    if (
        job_type
        and job_type != "Any"
    ):

        result = result[
            contains_text(
                result["job_type"],
                job_type
            )
        ]

    # --------------------------------------------------------
    # Experience
    # --------------------------------------------------------

    if (
        experience
        and experience != "Any"
    ):

        result = result[
            contains_text(
                result["experience"],
                experience
            )
        ]

    # --------------------------------------------------------
    # Education
    # --------------------------------------------------------

    if (
        education
        and education != "Any"
    ):

        result = result[
            contains_text(
                result["education"],
                education
            )
        ]

    # --------------------------------------------------------
    # Skills
    # --------------------------------------------------------

    if skills.strip():

        skill_list = [
            skill.strip()
            for skill in skills.split(",")
            if skill.strip()
        ]

        for skill in skill_list:

            skill_mask = (
                contains_text(
                    result["skills"],
                    skill
                )
                |
                contains_text(
                    result["keywords"],
                    skill
                )
                |
                contains_text(
                    result["description"],
                    skill
                )
            )

            result = result[skill_mask]

    # --------------------------------------------------------
    # Limit results
    # --------------------------------------------------------

    return result.head(
        max_results
    ).reset_index(
        drop=True
    )


# ============================================================
# GET JOB
# ============================================================

def get_job_by_index(
    index
):
    """
    Get a single job from the dataset.
    """

    df = load_jobs()

    if index < 0 or index >= len(df):

        return None

    return df.iloc[index]


# ============================================================
# JOB DICTIONARY
# ============================================================

def job_to_dict(row):
    """
    Convert a CSV row into a clean dictionary.
    """

    return {
        "job_title": str(
            row.get(
                "job_title",
                ""
            )
        ),

        "company": str(
            row.get(
                "company",
                ""
            )
        ),

        "location": str(
            row.get(
                "location",
                ""
            )
        ),

        "job_type": str(
            row.get(
                "job_type",
                ""
            )
        ),

        "experience": str(
            row.get(
                "experience",
                ""
            )
        ),

        "salary": str(
            row.get(
                "salary",
                ""
            )
        ),

        "skills": str(
            row.get(
                "skills",
                ""
            )
        ),

        "education": str(
            row.get(
                "education",
                ""
            )
        ),

        "description": str(
            row.get(
                "description",
                ""
            )
        ),

        "responsibilities": str(
            row.get(
                "responsibilities",
                ""
            )
        ),

        "keywords": str(
            row.get(
                "keywords",
                ""
            )
        )
    }


# ============================================================
# DATASET INFORMATION
# ============================================================

def get_dataset_info():

    df = load_jobs()

    return {
        "total_jobs": len(df),
        "columns": list(df.columns),
        "companies": df["company"].nunique(),
        "locations": df["location"].nunique(),
        "job_types": df["job_type"].nunique(),
        "experience_levels": df["experience"].nunique()
    }


# ============================================================
# FILTER OPTIONS
# ============================================================

def get_filter_options():

    df = load_jobs()

    return {
        "job_types": sorted(
            [
                x for x in
                df["job_type"]
                .unique()
                if x
            ]
        ),

        "experience": sorted(
            [
                x for x in
                df["experience"]
                .unique()
                if x
            ]
        ),

        "education": sorted(
            [
                x for x in
                df["education"]
                .unique()
                if x
            ]
        ),

        "locations": sorted(
            [
                x for x in
                df["location"]
                .unique()
                if x
            ]
        )
    }