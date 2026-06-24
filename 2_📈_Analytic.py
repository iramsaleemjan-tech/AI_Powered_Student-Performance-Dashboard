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
import seaborn as sns
import matplotlib.pyplot as plt

# Page Title
st.title("📈 Advanced Analytics Dashboard")

# Load Dataset
df = pd.read_csv("student_performance_data.csv")

# ---------------- GRADE DISTRIBUTION ---------------- #

st.subheader("🎓 Grade Distribution")

fig1 = px.histogram(
    df,
    x="grade",
    color="grade",
    title="Grade Distribution"
)

st.plotly_chart(fig1)

# ---------------- STUDY HOURS VS SCORE ---------------- #

st.subheader("📚 Study Hours vs Overall Score")

fig2 = px.scatter(
    df,
    x="study_hours_per_day",
    y="overall_score",
    color="grade",
    size="attendance_percentage",
    hover_data=["attendance_percentage"],
    title="Study Hours Impact"
)

st.plotly_chart(fig2)

# ---------------- ATTENDANCE ANALYSIS ---------------- #

st.subheader("🏫 Attendance vs Performance")

fig3 = px.box(
    df,
    x="grade",
    y="attendance_percentage",
    color="grade",
    title="Attendance Analysis"
)

st.plotly_chart(fig3)

# ---------------- CORRELATION HEATMAP ---------------- #

st.subheader("🔥 Correlation Heatmap")

numeric_df = df.select_dtypes(include="number")

corr = numeric_df.corr()

fig, ax = plt.subplots(figsize=(10, 6))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    ax=ax
)

st.pyplot(fig)

# ---------------- TOP PERFORMERS ---------------- #

st.subheader("🏆 Top 10 Students")

top_students = df.sort_values(
    by="overall_score",
    ascending=False
).head(10)

st.dataframe(top_students)
st.markdown("---")
st.markdown(
    "### 🚀 Developed by Iram Saleem | AI & ML Dashboard"
)