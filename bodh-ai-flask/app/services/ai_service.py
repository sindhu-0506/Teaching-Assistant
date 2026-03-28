import os
from groq import Groq

SYSTEM_PREFIX = (
    "You are BODH AI, a specialized AI teaching assistant for teachers. "
    "Your goal is to help teachers with content generation, lesson planning, "
    "and classroom activities. Be professional, encouraging, and highly practical."
)

MODEL_NAME = "llama-3.3-70b-versatile"


def _get_client():
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is not set. "
            "Open your .env file and add: GROQ_API_KEY=your_key_here"
        )
    return Groq(api_key=api_key)


def _call(prompt: str) -> str:
    client = _get_client()
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PREFIX},
            {"role": "user", "content": prompt}
        ],
        max_tokens=1024
    )
    return response.choices[0].message.content.strip()


def generate_content(prompt: str) -> str:
    return _call(prompt)


def generate_remark(marks: int, max_marks: int, test_name: str) -> str:
    prompt = (
        f"Generate a short, professional, and encouraging teacher remark for a student "
        f"who scored {marks} out of {max_marks} in a test named \"{test_name}\". "
        f"Keep it under 20 words. Return only the remark, no extra text."
    )
    return _call(prompt)


def generate_lesson_plan(topic: str) -> str:
    prompt = (
        f"Create a detailed lesson plan for the topic: \"{topic}\". "
        f"Include: Learning Objectives, Materials Needed, Step-by-step Procedure "
        f"(Introduction, Main Activity, Conclusion), and Assessment Ideas. "
        f"Use markdown formatting with clear headings."
    )
    return _call(prompt)


def generate_questions(topic: str) -> str:
    prompt = (
        f"Generate exam questions for the topic: \"{topic}\".\n"
        f"Include:\n"
        f"- 5 Multiple Choice Questions (MCQs) with 4 options each and the correct answer marked\n"
        f"- 3 Short Answer questions\n"
        f"- 1 Descriptive / long-form question\n"
        f"Include a marking scheme at the end. Use markdown formatting."
    )
    return _call(prompt)
