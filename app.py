
import os
import json
import logging

import streamlit as st
from dotenv import load_dotenv
from openai import (
    OpenAI,
    OpenAIError,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIStatusError,
)


# Configuration

load_dotenv()

# Configure application logging
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

API_KEY = os.getenv("DEEPSEEK_API_KEY")
MODEL_NAME = "deepseek-flash"
BASE_URL = "https://api.deepseek.com"


# JD Skill Analysis

def analyze_jd(jd):

    if not API_KEY:
        raise ValueError("DEEPSEEK_API_KEY is not configured")

    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    system_prompt = """
    You are a professional job description analyst.

    Your task is to analyze job descriptions for any job role.

    Follow these rules:

    1. Identify the job title if explicitly mentioned.
    Otherwise, return null.

    2. Extract skills explicitly required or preferred in the JD.

    3. Classify each skill into one category:
    - technical: Technical knowledge and tools
    - product: Product management and business skills
    - soft: Communication, teamwork and other soft skills
    - domain: Industry-specific knowledge
    - other: Skills not covered above

    4. Classify each skill's requirement level:
    - required: Explicitly mandatory skills
    - preferred: Nice-to-have or bonus skills
    - unspecified: Requirement level is unclear

    5. Do not invent skills that are not supported by the JD.

    6. Merge duplicate skills and use consistent skill names.

    7. Include a short evidence quote copied exactly
    from the original JD for every extracted skill.
    Do not paraphrase or rewrite the evidence.

    8. Do not extract skills explicitly stated as
    not required or unnecessary.

    9. Pay attention to negation and context.
    For example, "Python is not required" does not
    mean Python is a required skill.

    10. Return valid JSON only, with this structure:

    {
        "job_title": null,
        "skills": [
            {
                "name": "Python",
                "category": "technical",
                "requirement": "required",
                "evidence": "Proficiency in Python is required"
            }
        ]
    }

    Use Chinese for explanations when applicable,
    but preserve standard technical skill names in English.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": jd
            }
        ],
        reasoning_effort="none",
        response_format={"type": "json_object"}
    )

    if not response.choices:
        raise ValueError("Model returned no choices")

    choice = response.choices[0]

    if choice.finish_reason == "length":
        raise ValueError("Model output was truncated")

    raw_result = choice.message.content

    if not raw_result or not raw_result.strip():
        raise ValueError("Model returned empty content")

    data = json.loads(raw_result)

    # Validate the response structure before accessing its fields.
    if not isinstance(data, dict):
        raise ValueError("Response must be a JSON object")

    job_title = data.get("job_title")
    skills = data.get("skills")

    if job_title is not None and not isinstance(job_title, str):
        raise ValueError("Invalid job title type")

    if not isinstance(skills, list):
        raise ValueError("Skills must be a list")

    valid_categories = {
        "technical",
        "product",
        "soft",
        "domain",
        "other"
    }

    valid_requirements = {
        "required",
        "preferred",
        "unspecified"
    }

    verified_skills = []
    rejected_skills = []

    for skill in skills:

        if not isinstance(skill, dict):
            rejected_skills.append({
                "data": skill,
                "reason": "Invalid skill structure"
            })
            continue

        name = skill.get("name")
        category = skill.get("category")
        requirement = skill.get("requirement")
        evidence = skill.get("evidence")

        if (
            not isinstance(name, str)
            or not name.strip()
            or not isinstance(evidence, str)
            or not evidence.strip()
        ):
            rejected_skills.append({
                "data": skill,
                "reason": "Invalid skill name or evidence"
            })
            continue

        if (
            not isinstance(category, str)
            or category not in valid_categories
        ):
            rejected_skills.append({
                "data": skill,
                "reason": "Invalid skill category"
            })
            continue

        if (
            not isinstance(requirement, str)
            or requirement not in valid_requirements
        ):
            rejected_skills.append({
                "data": skill,
                "reason": "Invalid requirement level"
            })
            continue

        # Exact quote matching verifies existence, not semantic correctness.
        if evidence not in jd:
            rejected_skills.append({
                "data": skill,
                "reason": "Evidence not found in original JD"
            })
            continue

        verified_skills.append(skill)

    return job_title, verified_skills, rejected_skills


# Streamlit Interface

st.set_page_config(
    page_title="Career Copilot",
    page_icon="🎯",
    layout="wide"
)

st.title("Career Copilot")
st.write("Your AI-powered career assistant")

job_description = st.text_area(
    "Enter Job Description",
    placeholder="Paste any job description here...",
    height=200
)


# Skill Analysis Results

if st.button("Analyze Skills"):

    if not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            with st.spinner("Analyzing job requirements..."):
                job_title, verified, rejected = analyze_jd(
                    job_description
                )

            st.subheader("Skill Analysis")

            if job_title:
                st.write("**Job Title:**", job_title)
            else:
                st.write("**Job Title:** Not specified")

            if verified:
                st.success(
                    f"{len(verified)} skills passed evidence verification."
                )

                for skill in verified:

                    st.subheader(skill["name"])

                    st.write(
                        "**Category:**",
                        skill["category"]
                    )

                    st.write(
                        "**Requirement:**",
                        skill["requirement"]
                    )

                    st.caption(
                        f"Evidence: {skill['evidence']}"
                    )

                    st.caption(
                        "Evidence quote verified; "
                        "semantic correctness not yet verified."
                    )

                    st.divider()

            else:
                st.info(
                    "No skills passed evidence verification."
                )

            if rejected:

                st.warning(
                    f"{len(rejected)} skills need review."
                )

                with st.expander("Review rejected skills"):

                    for item in rejected:
                        st.write(
                            "**Reason:**",
                            item["reason"]
                        )

                        st.json(item["data"])


        # Response validation errors
        except ValueError as e:
            logger.warning(
                "Analysis validation failed: %s",
                type(e).__name__
            )

            st.error(
                "The analysis could not be completed. "
                "Please try again."
            )

        # API authentication errors
        except AuthenticationError:
            logger.error("API authentication failed")

            st.error(
                "AI service is temporarily unavailable."
            )

        # API rate limits
        except RateLimitError:
            logger.warning("API rate limit reached")

            st.warning(
                "Too many requests. Please try again later."
            )

        # Network errors
        except APIConnectionError:
            logger.error("API connection failed")

            st.error(
                "Unable to connect to the AI service. "
                "Please try again later."
            )

        # Other API status errors
        except APIStatusError as e:

            if e.status_code == 402:
                logger.error("API account balance insufficient")

                st.error(
                    "AI service is temporarily unavailable."
                )

            elif e.status_code >= 500:
                logger.error(
                    "API server error: %s",
                    e.status_code
                )

                st.error(
                    "AI service is temporarily busy. "
                    "Please try again later."
                )

            else:
                logger.error(
                    "API request failed with status %s",
                    e.status_code
                )

                st.error(
                    "AI service request failed. "
                    "Please try again later."
                )

        # Other SDK errors
        except OpenAIError:
            logger.error("Unexpected OpenAI SDK error")

            st.error(
                "An AI service error occurred. "
                "Please try again later."
            )

        # Unexpected application errors
        except Exception:
            logger.exception("Unexpected application error")

            st.error(
                "An unexpected error occurred. "
                "Please try again later."
            )
