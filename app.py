import streamlit as st

from career_logic import recommend_career

from database import (
    create_db,
    save_chat
)

create_db()

st.title(
    "AI Career Counseling Chatbot"
)

name = st.text_input(
    "Enter Your Name"
)

education = st.selectbox(
    "Education",
    [
        "10th",
        "12th",
        "Diploma",
        "Degree",
        "B.Tech"
    ]
)

skill = st.text_input(
    "Enter Your Skill"
)

if st.button(
    "Get Career Suggestion"
):

    result = recommend_career(
        skill
    )

    save_chat(
        name,
        skill,
        result["career"],
        result["salary"]
    )

    st.success(
        f"Career: {result['career']}"
    )

    st.write(
        f"Salary: {result['salary']}"
    )

    st.write(
        f"Scope: {result['scope']}"
    )