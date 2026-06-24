


import streamlit as st

# LOGIN SECURITY
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please login first 🔐")
    st.stop()
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Title
st.title("📊 Student Performance Dashboard")

# Load Dataset
df = pd.read_csv("student_performance_data.csv")

# ---------------- SIDEBAR FILTER ---------------- #

st.sidebar.header("Filter Students")

selected_grade = st.sidebar.multiselect(
    "Select Grade",
    options=df["grade"].unique(),
    default=df["grade"].unique()
)

filtered_df = df[
    df["grade"].isin(selected_grade)
]

# ---------------- KPI CARDS ---------------- #

st.subheader("Dashboard KPIs")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Students",
    len(filtered_df)
)

col2.metric(
    "Average Score",
    round(
        filtered_df["overall_score"].mean(),
        2
    )
)

col3.metric(
    "Average Attendance",
    round(
        filtered_df[
            "attendance_percentage"
        ].mean(),
        2
    )
)
st.markdown("""
### 📌 Project Overview

This AI-powered dashboard analyzes student performance
using Machine Learning and Interactive Data Analytics.

The system predicts student overall performance using
a Random Forest Regressor model.
""")

# ---------------- TOP STUDENTS ---------------- #

st.subheader("🏆 Top 5 Students")

top_students = filtered_df.sort_values(
    by="overall_score",
    ascending=False
).head(5)

st.dataframe(top_students)

# ---------------- LOWEST STUDENTS ---------------- #

st.subheader("⚠️ Lowest Performers")

low_students = filtered_df.sort_values(
    by="overall_score"
).head(5)

st.dataframe(low_students)

# ---------------- PIE CHART ---------------- #

st.subheader("📈 Grade Distribution")

fig = px.pie(
    filtered_df,
    names="grade",
    title="Student Grades"
)

st.plotly_chart(fig)

# ---------------- DOWNLOAD BUTTON ---------------- #

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="filtered_students.csv",
    mime="text/csv"
)
st.markdown("---")
st.markdown(
    "### 🚀 Developed by Iram Saleem | AI & ML Dashboard"
)