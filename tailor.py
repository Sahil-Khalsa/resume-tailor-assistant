# tailor.py

import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def analyze_job_description(jd_text: str, model: str = "gpt-4o-mini") -> str:
    """
    Return a structured markdown analysis of the JD:
    - Summary
    - Core responsibilities
    - Must-have skills
    - Nice-to-have skills
    - Keywords/phrases
    """

    system_prompt = """
You are an expert hiring manager and technical recruiter.

Given a job description, analyze it and produce a structured breakdown in markdown.

Your output MUST use exactly these headings:

# JD Summary
- ...

# Core Responsibilities
- ...

# Must-Have Skills & Requirements
- ...

# Nice-to-Have / Preferred Skills
- ...

# Important Keywords & Phrases
- ...

Be concise but specific. Group similar items together.
""".strip()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": jd_text},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


def analyze_fit(
    jd_text: str,
    resume_text: str,
    model: str = "gpt-4o-mini",
) -> str:
    """
    Compare resume vs JD and return:
    - Strengths
    - Gaps
    - Missing keywords
    - Specific suggestions
    """

    system_prompt = """
You are an experienced recruiter and resume reviewer.

Given a job description and a candidate's resume, you must:

1. Identify areas where the candidate is a strong match.
2. Identify gaps or missing experience.
3. Extract important keywords from the JD that are NOT clearly present in the resume.
4. Suggest concrete, realistic improvements.

Your output MUST use exactly these headings:

# Strengths (Good Match)
- ...

# Gaps / Missing Experience
- ...

# Potentially Missing Keywords
- ...

# Suggestions to Improve Resume
- ...

Be honest, specific, and focus on what would matter for screening and ATS.
""".strip()

    user_content = f"""
[JOB DESCRIPTION]
{jd_text}

[RESUME]
{resume_text}
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


def generate_tailored_bullets(
    jd_text: str,
    resume_text: str,
    target_role: str | None = None,
    num_bullets: int = 4,
    model: str = "gpt-4.1-mini",
) -> str:
    """
    Generate N tailored resume bullets that align with the JD.
    The tone should be professional, concise, and metrics-driven where possible.
    """

    if num_bullets < 1:
        num_bullets = 1
    if num_bullets > 8:
        num_bullets = 8

    role_info = f" for the role '{target_role}'" if target_role else ""

    system_prompt = f"""
You are an expert in writing high-quality, ATS-friendly resume bullets{role_info}.

Given a job description and a resume, write {num_bullets} bullet points that:

- Are realistic based on the resume (don't invent impossible experience).
- Emphasize outcomes, metrics, and impact where possible.
- Use strong verbs (e.g., led, built, optimized, automated).
- Naturally incorporate important skills and keywords from the job description.
- Are 1 line each, concise and focused.

Format requirements:
- Output EXACTLY {num_bullets} bullets.
- Each bullet must start with "- ".
- Do NOT include any headings or extra commentary, only the bullets.
""".strip()

    user_content = f"""
[JOB DESCRIPTION]
{jd_text}

[RESUME]
{resume_text}
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content.strip()
