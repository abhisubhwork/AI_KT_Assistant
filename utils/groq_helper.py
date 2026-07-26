import os
import json

from groq import Groq
from dotenv import load_dotenv

# =====================================================
# Load Environment Variables
# =====================================================

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Please check your .env file."
    )

client = Groq(api_key=API_KEY)

MODEL_NAME = "llama-3.3-70b-versatile"

MAX_TEXT_LENGTH = 12000


# =====================================================
# Generic Groq Function
# =====================================================

def ask_groq(prompt: str) -> str:
    """
    Send a prompt to Groq and return the response text.
    """

    try:

        response = client.chat.completions.create(

            model=MODEL_NAME,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.3

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error: {str(e)}"


# =====================================================
# Summary
# =====================================================

def generate_summary(pdf_text: str):

    prompt = f"""
You are an expert university professor.

Read the lecture notes and create:

# Key Topics

# Important Definitions

# Important Formulas

# Revision Notes

# Interview Questions

Return the response in Markdown.

Lecture Notes:

{pdf_text[:MAX_TEXT_LENGTH]}
"""

    return ask_groq(prompt)


# =====================================================
# Learning Path
# =====================================================

def generate_learning_path(pdf_text: str):

    prompt = f"""
You are an expert university professor.

Analyze these lecture notes.

Create a learning roadmap.

Include:

# Subject

# Beginner Topics

# Intermediate Topics

# Advanced Topics

# Practical Exercises

# Recommended YouTube Search Keywords

# Recommended Udemy Search Keywords

# Recommended Websites

Return the response in Markdown.

Lecture Notes:

{pdf_text[:MAX_TEXT_LENGTH]}
"""

    return ask_groq(prompt)


# =====================================================
# MCQ Generator
# =====================================================

def generate_mcqs(
    pdf_text: str,
    total_questions: int = 10
):

    prompt = f"""
Generate exactly {total_questions} MCQs.

Rules:

1. Questions ONLY from lecture notes.

2. Four options:
A
B
C
D

3. Include:

question

options

correct_answer

explanation

4. Return ONLY valid JSON.

5. No Markdown.

JSON Format:

[
    {{
        "question":"...",

        "options":{{
            "A":"...",
            "B":"...",
            "C":"...",
            "D":"..."
        }},

        "correct_answer":"A",

        "explanation":"..."
    }}
]

Lecture Notes:

{pdf_text[:MAX_TEXT_LENGTH]}
"""

    response = ask_groq(prompt)

    try:

        return json.loads(response)

    except Exception:

        cleaned = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        try:

            return json.loads(cleaned)

        except Exception:

            return {
                "error": "Failed to parse AI response.",
                "raw_response": response
            }


# =====================================================
# Chatbot
# =====================================================

def answer_question(
    question: str,
    context_chunks: list
):
    """
    Answer a question using only the retrieved PDF chunks.
    """

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are AI_KT_ASSISTANT.

You answer ONLY using the provided lecture notes.

Rules:

1. Do NOT use outside knowledge.

2. If the answer is not present in the lecture notes,
reply exactly:

"I couldn't find that information in the uploaded PDF."

3. Answer in simple language.

4. Use bullet points whenever possible.

5. Keep the answer concise.

========================

Lecture Notes

{context}

========================

Student Question

{question}
"""

    return ask_groq(prompt)


# =====================================================
# Chat History Formatter (Optional)
# =====================================================

def answer_question_with_history(
    question: str,
    context_chunks: list,
    history: list
):
    """
    Chatbot with previous conversation history.
    """

    context = "\n\n".join(context_chunks)

    conversation = ""

    for message in history:

        role = message.get("role", "user")

        content = message.get("content", "")

        conversation += f"{role}: {content}\n"

    prompt = f"""
You are AI_KT_ASSISTANT.

Use ONLY the lecture notes.

Conversation History:

{conversation}

-----------------------------------

Lecture Notes:

{context}

-----------------------------------

Current Question:

{question}

Provide a helpful answer.
"""

    return ask_groq(prompt)


# =====================================================
# Connectivity Test
# =====================================================

def test_connection():

    try:

        response = client.chat.completions.create(

            model=MODEL_NAME,

            messages=[
                {
                    "role": "user",
                    "content": "Reply with only the word OK."
                }
            ]

        )

        return response.choices[0].message.content

    except Exception as e:

        return str(e)


# =====================================================
# Debug
# =====================================================

if __name__ == "__main__":

    print("Testing Groq...")

    result = test_connection()

    print(result)