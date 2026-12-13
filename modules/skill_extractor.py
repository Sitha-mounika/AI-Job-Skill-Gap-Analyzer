
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load API key from .env file
load_dotenv()


def extract_candidate_skills(resume_text):

    """
    Extract technical and soft skills from resume text
    using Gemini AI.
    """

    # Step 1: Validate resume text

    if not resume_text or not resume_text.strip():

        raise ValueError("Resume text is empty.")

    # Step 2: Get Gemini API key

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:

        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    # Step 3: Connect to Gemini

    client = genai.Client(api_key=api_key)

    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    # Step 4: Create AI prompt

    prompt = f"""
    You are an expert resume analyzer.

    Analyze the following resume and extract all skills
    explicitly mentioned by the candidate.

    Identify:
    1. Technical skills
    2. Programming languages
    3. Databases
    4. Frameworks and libraries
    5. Tools and technologies
    6. Soft skills

    Return only a valid JSON array of skill names.

    Example:
    [
        "Python",
        "SQL",
        "MySQL",
        "Pandas",
        "Communication",
        "Problem Solving"
    ]

    Do not invent skills.
    Do not include explanations.
    Return only the JSON array.

    Resume:
    {resume_text[:25000]}
    """

    # Step 5: Send resume text to Gemini

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.1
        )
    )

    # Step 6: Convert JSON response into Python list

    try:

        skills = json.loads(response.text)

    except (json.JSONDecodeError, TypeError):

        raise ValueError(
            "Gemini returned an invalid skills response."
        )

    # Step 7: Validate response

    if not isinstance(skills, list):

        raise ValueError(
            "Unexpected response. Expected a list of skills."
        )

    # Step 8: Clean the skills list

    candidate_skills = []

    for skill in skills:

        if isinstance(skill, str) and skill.strip():

            candidate_skills.append(skill.strip())

    # Step 9: Return candidate skills

    return candidate_skills
