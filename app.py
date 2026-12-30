
import streamlit as st

from backend.skills import add_skill, get_skills, update_progress ,delete_skill
from backend.database import create_table

# Create database table
create_table()

# Page configuration
st.set_page_config(
    page_title="Skill Development Tracker",
    page_icon="📚",
    layout="wide"
)

# --------------------------------
# PROFESSIONAL APP DESIGN
# --------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F3F6FC;
}

/* Main headings */
h1 {
    color: #243B64 !important;
    font-weight: 700 !important;
}

h2, h3 {
    color: #315B96 !important;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #172B4D;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: white !important;
}

/* Buttons */
.stButton > button {
    background-color: #315B96;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 20px;
    font-weight: 600;
}

/* Button hover */
.stButton > button:hover {
    background-color: #243B64;
    color: white;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #DCE5F2;
}

/* Input fields */
.stTextInput input,
.stNumberInput input {
    background-color: white;
    border-radius: 7px;
}

/* Progress bar */
.stProgress > div > div > div {
    background-color: #315B96;
}

</style>
""", unsafe_allow_html=True)

# Application title
st.title("📚 Skill Development Tracker")
st.write("Track your learning journey and improve your skills!")

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a Page",
    [
        "Home",
        "Add Skill",
        "My Skills",
        "Update Progress",
        "Dashboard"
    ]
)

# --------------------------------
# HOME PAGE
# --------------------------------

if page == "Home":

    st.header("Welcome to Skill Development Tracker")

    st.write("""
    This application helps you:

    - Add new skills.
    - Track learning hours.
    - Update your progress.
    - View your overall performance.
    """)

# --------------------------------
# ADD SKILL PAGE
# --------------------------------

elif page == "Add Skill":

    st.header("Add New Skill")

    skill_name = st.text_input("Enter Skill Name")

    category = st.selectbox(
        "Select Category",
        ["Programming", "Database", "Web Development", "Other"]
    )

    target_hours = st.number_input(
        "Enter Target Hours",
        min_value=1,
        step=1
    )

    if st.button("Add Skill"):

        if skill_name.strip():

            add_skill(skill_name, category, target_hours)

            st.success("Skill added successfully!")

        else:
            st.warning("Please enter a skill name.")

# --------------------------------

# --------------------------------
# MY SKILLS PAGE
# --------------------------------

elif page == "My Skills":

    st.header("My Skills")

    skills = get_skills()

    if skills:

        for skill in skills:

            st.subheader(skill[1])

            st.write("Category:", skill[2])
            st.write("Target Hours:", skill[3])
            st.write("Completed Hours:", skill[4])

            progress = skill[4] / skill[3]
            progress = min(progress, 1.0)

            st.write(f"Progress: {progress * 100:.1f}%")

            st.progress(progress)

            if st.button("Delete Skill", key=f"delete_{skill[0]}"):

                delete_skill(skill[0])

                st.success("Skill deleted successfully!")

                st.rerun()

            st.divider()

    else:
        st.info("No skills added yet.")


# --------------------------------
# UPDATE PROGRESS PAGE
# --------------------------------

elif page == "Update Progress":

    st.header("Update Learning Progress")

    skills = get_skills()

    if skills:

        skill_options = {
            skill[1]: skill[0]
            for skill in skills
        }

        selected_skill = st.selectbox(
            "Select Skill",
            list(skill_options.keys())
        )

        completed_hours = st.number_input(
            "Enter Completed Hours",
            min_value=0.0,
            step=1.0
        )

        if st.button("Update Progress"):

            skill_id = skill_options[selected_skill]

            update_progress(skill_id, completed_hours)

            st.success("Progress updated successfully!")

    else:
        st.info("Please add a skill first.")

# --------------------------------

# --------------------------------
# DASHBOARD PAGE
# --------------------------------

elif page == "Dashboard":

    st.header("My Learning Dashboard")

    skills = get_skills()

    if skills:

        total_skills = len(skills)

        total_target_hours = sum(skill[3] for skill in skills)

        total_completed_hours = sum(skill[4] for skill in skills)

        overall_progress = (
            total_completed_hours / total_target_hours
            if total_target_hours > 0 else 0
        )

        overall_progress = min(overall_progress, 1.0)

        # Dashboard metrics
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Skills", total_skills)

        col2.metric("Target Hours", total_target_hours)

        col3.metric("Completed Hours", total_completed_hours)

        # Overall progress
        st.subheader("Overall Learning Progress")

        st.write(f"{overall_progress * 100:.1f}% Completed")

        st.progress(overall_progress)

        # Learning progress chart
        st.subheader("Skill-wise Learning Progress")

        import pandas as pd

        chart_data = pd.DataFrame({
            "Skill": [skill[1] for skill in skills],
            "Target Hours": [skill[3] for skill in skills],
            "Completed Hours": [skill[4] for skill in skills]
        })

        st.bar_chart(
            chart_data.set_index("Skill")
        )

    else:

        st.info("Add some skills to view your dashboard.")
