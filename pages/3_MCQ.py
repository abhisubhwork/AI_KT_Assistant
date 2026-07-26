import json
import streamlit as st

from utils.groq_helper import generate_mcqs

# ---------------------------------------
# Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="AI MCQ Generator",
    page_icon="❓",
    layout="wide"
)

st.title("❓ AI MCQ Generator")

# ---------------------------------------
# Check PDF
# ---------------------------------------

if "pdf_text" not in st.session_state:

    st.warning("Please upload and process a PDF first.")

    st.stop()

# ---------------------------------------
# Sidebar
# ---------------------------------------

st.sidebar.header("Quiz Settings")

question_count = st.sidebar.selectbox(
    "Number of Questions",
    [10, 15, 20],
    index=0
)

# ---------------------------------------
# Generate Quiz
# ---------------------------------------

if st.button("🚀 Generate Quiz"):

    with st.spinner("Generating Quiz..."):

        quiz = generate_mcqs(
            st.session_state["pdf_text"],
            question_count
        )

    if isinstance(quiz, dict) and "error" in quiz:

        st.error(quiz["error"])

        with st.expander("Raw AI Response"):

            st.code(quiz["raw_response"])

        st.stop()

    st.session_state["quiz"] = quiz

    # Reset previous answers
    st.session_state["submitted"] = False

# ---------------------------------------
# Display Quiz
# ---------------------------------------

if "quiz" in st.session_state:

    quiz = st.session_state["quiz"]

    st.divider()

    st.header("📝 Quiz")

    for index, q in enumerate(quiz):

        st.markdown(f"## Question {index+1}")

        st.write(q["question"])

        options = [
            f"A. {q['options']['A']}",
            f"B. {q['options']['B']}",
            f"C. {q['options']['C']}",
            f"D. {q['options']['D']}"
        ]

        selected = st.radio(
            "Choose your answer",
            options,
            key=f"question_{index}"
        )

        st.write("---")

# ---------------------------------------
# Submit Quiz
# ---------------------------------------

if "quiz" in st.session_state:

    if st.button("✅ Submit Quiz"):

        st.session_state["submitted"] = True

# ---------------------------------------
# Results
# ---------------------------------------

if st.session_state.get("submitted", False):

    quiz = st.session_state["quiz"]

    score = 0

    st.divider()

    st.header("📊 Results")

    for index, q in enumerate(quiz):

        user_answer = st.session_state[f"question_{index}"][0]

        correct_answer = q["correct_answer"]

        if user_answer == correct_answer:

            score += 1

    percentage = (score / len(quiz)) * 100

    if percentage >= 90:

        grade = "A+"

    elif percentage >= 80:

        grade = "A"

    elif percentage >= 70:

        grade = "B"

    elif percentage >= 60:

        grade = "C"

    else:

        grade = "Needs Improvement"

    col1, col2, col3 = st.columns(3)

    col1.metric("Score", f"{score}/{len(quiz)}")

    col2.metric("Percentage", f"{percentage:.1f}%")

    col3.metric("Grade", grade)

    st.divider()

    st.header("📖 Answer Review")

    for index, q in enumerate(quiz):

        user_answer = st.session_state[f"question_{index}"][0]

        correct_answer = q["correct_answer"]

        if user_answer == correct_answer:

            st.success(f"Question {index+1} ✅ Correct")

        else:

            st.error(f"Question {index+1} ❌ Incorrect")

        st.write(f"**Question:** {q['question']}")

        st.write(f"**Your Answer:** {user_answer}")

        st.write(f"**Correct Answer:** {correct_answer}")

        st.info(q["explanation"])

        st.write("---")

# ---------------------------------------
# Download Quiz
# ---------------------------------------

if "quiz" in st.session_state:

    quiz_text = ""

    for index, q in enumerate(st.session_state["quiz"]):

        quiz_text += f"Question {index+1}\n"

        quiz_text += q["question"] + "\n\n"

        quiz_text += f"A. {q['options']['A']}\n"

        quiz_text += f"B. {q['options']['B']}\n"

        quiz_text += f"C. {q['options']['C']}\n"

        quiz_text += f"D. {q['options']['D']}\n\n"

        quiz_text += f"Correct Answer: {q['correct_answer']}\n"

        quiz_text += f"Explanation: {q['explanation']}\n"

        quiz_text += "\n"

        quiz_text += "=" * 60

        quiz_text += "\n\n"

    st.download_button(

        label="⬇ Download Quiz",

        data=quiz_text,

        file_name="AI_MCQ_Quiz.txt",

        mime="text/plain"

    )