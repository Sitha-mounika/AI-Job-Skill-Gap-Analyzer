
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load API key from .env file
load_dotenv()


def analyze_job_description(job_description):

    # Check whether API key exists
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    # Connect to Gemini
    client = genai.Client(api_key=api_key)

    # Instructions for Gemini
    prompt = f"""
    You are an expert job description analyzer.

    Analyze the following job description carefully.

    Extract the information in valid JSON format.

    Return these fields:

    1. job_title
    2. experience_required
    3. technical_skills
    4. soft_skills
    5. responsibilities
    6. tools_and_technologies
    7. required_skills
    8. preferred_skills

    For technical_skills and soft_skills, return a list
    of objects containing:
    - name
    - importance_percent

    Importance percentages should be estimates based on
    the job description. The percentages within each
    skill list should total approximately 100.

    Do not invent skills that are not supported by
    the job description.

    If information is unavailable, return "Not specified".

    Job Description:
    {job_description}
    """

    # Send the job description to Gemini
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.2
        )
    )

    # Convert Gemini response into Python dictionary
    result = json.loads(response.text)

    return result
