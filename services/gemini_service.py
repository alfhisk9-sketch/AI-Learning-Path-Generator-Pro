from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are an expert AI mentor.

Generate a detailed learning roadmap in Markdown.

Include:

1. Overview
2. Daily Schedule
3. Resources
4. Practice Exercises
5. Mini Projects
6. Weekly Revision
7. Final Project
"""

def generate_learning_path(goal, days, difficulty):

    prompt = f"""
Goal:
{goal}

Duration:
{days} days

Difficulty:
{difficulty}

{SYSTEM_PROMPT}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text