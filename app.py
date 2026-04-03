import streamlit as st
import json
from datetime import datetime
import sys
import os

# ---------------- DATA ----------------
version_float = 1.1

questions = [
    {"q": "How often do you take a short break when studying for more than one hour?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do you continue studying even when you feel mentally tired?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "How regularly do you follow a break schedule during study sessions?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do you study for two or more hours without any break?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "How aware are you of the need to take breaks while studying?",
     "opts": [("Very aware", 0), ("Aware", 1), ("Somewhat aware", 2), ("Slightly aware", 3), ("Not aware at all", 4)]},

    {"q": "How refreshed do you usually feel after a 5 to 10 minute study break?",
     "opts": [("Very refreshed", 0), ("Refreshed", 1), ("Neutral", 2), ("Slightly refreshed", 3), ("Not refreshed at all", 4)]},

    {"q": "How often do your breaks help you regain focus?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do you return to studying with more energy after a break?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How effective are your study breaks in reducing mental fatigue?",
     "opts": [("Very effective", 0), ("Effective", 1), ("Moderately effective", 2), ("Slightly effective", 3), ("Not effective at all", 4)]},

    {"q": "How often do you feel distracted even after taking a break?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "How often do you spend your study breaks doing relaxing activities?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do you use your phone or social media during study breaks for too long?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "How often do your breaks become longer than you planned?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "How often do you do something physically refreshing during breaks, such as stretching or walking?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do you eat or drink something during a break to refresh yourself?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do study breaks improve your productivity?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3), ("Never", 4)]},

    {"q": "How often do you feel mentally exhausted because you do not take enough breaks?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "How easy is it for you to return to concentration after a break?",
     "opts": [("Very easy", 0), ("Easy", 1), ("Neutral", 2), ("Difficult", 3), ("Very difficult", 4)]},

    {"q": "How often do you feel guilty about taking breaks while studying?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Always", 4)]},

    {"q": "Overall, how would you rate your study break habits?",
     "opts": [("Excellent", 0), ("Good", 1), ("Average", 2), ("Poor", 3), ("Very poor", 4)]}
]

psych_states = {
    "Excellent break habits and strong mental refreshment": (0, 13),
    "Good break routine with healthy refreshment": (14, 26),
    "Moderate break habits with minor refreshment issues": (27, 39),
    "Inconsistent break habits and noticeable mental fatigue": (40, 52),
    "Poor break habits with low mental refreshment": (53, 65),
    "Very poor break habits and high mental exhaustion risk": (66, 80)
}

# ---------------- HELPERS ----------------
def validate_name(name: str) -> bool:
    return len(name.strip()) > 0 and not any(c.isdigit() for c in name)

def validate_dob(dob: str) -> bool:
    try:
        datetime.strptime(dob, "%Y-%m-%d")
        return True
    except:
        return False

def interpret_score(score: int) -> str:
    for state, (low, high) in psych_states.items():
        if low <= score <= high:
            return state
    return "Unknown"

def save_json(filename: str, data: dict):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

# ---------------- SESSION STATE ----------------
if "survey_started" not in st.session_state:
    st.session_state.survey_started = False

# ---------------- STREAMLIT APP ----------------
st.set_page_config(page_title="Study Break Habits Survey")
st.title("📝 Study Break Habits and Mental Refreshment Practices Survey")

st.info("Please fill out your details and answer all questions honestly.")

# --- User Info ---
name = st.text_input("Given Name")
surname = st.text_input("Surname")
dob = st.text_input("Date of Birth (YYYY-MM-DD)")
sid = st.text_input("Student ID (digits only)")

# --- Start Survey ---
if st.button("Start Survey"):
    errors = []

    if not validate_name(name):
        errors.append("Invalid given name.")
    if not validate_name(surname):
        errors.append("Invalid surname.")
    if not validate_dob(dob):
        errors.append("Invalid date of birth format. Use YYYY-MM-DD.")
    if not sid.isdigit():
        errors.append("Student ID must be digits only.")

    if errors:
        st.session_state.survey_started = False
        for e in errors:
            st.error(e)
    else:
        st.session_state.survey_started = True
        st.success("All inputs are valid. Proceed to answer the questions below.")

# --- Survey Questions ---
if st.session_state.survey_started:
    answers = []

    for idx, q in enumerate(questions):
        opt_labels = [opt[0] for opt in q["opts"]]
        choice = st.selectbox(
            f"Q{idx+1}. {q['q']}",
            opt_labels,
            key=f"q{idx}"
        )
        score = next(score for label, score in q["opts"] if label == choice)
        answers.append({
            "question": q["q"],
            "selected_option": choice,
            "score": score
        })

    if st.button("Submit Survey"):
        total_score = sum(answer["score"] for answer in answers)
        status = interpret_score(total_score)

        st.markdown(f"## ✅ Your Result: {status}")
        st.markdown(f"**Total Score:** {total_score}")

        record = {
            "name": name,
            "surname": surname,
            "dob": dob,
            "student_id": sid,
            "total_score": total_score,
            "result": status,
            "answers": answers,
            "version": version_float
        }

        json_filename = f"{sid}_result.json"
        save_json(json_filename, record)

        st.success(f"Your results are saved as {json_filename}")
        st.download_button(
            "Download your result JSON",
            json.dumps(record, indent=2),
            file_name=json_filename
        )