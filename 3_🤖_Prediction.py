import streamlit as st

# LOGIN SECURITY
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please login first 🔐")
    st.stop()
import streamlit as st
import joblib
import numpy as np

# Page Title
st.title("🤖 AI Student Performance Prediction")

# Load Model
model = joblib.load("model.pkl")

st.subheader("Enter Student Details")

# ---------------- INPUTS ---------------- #

study_hours = st.slider(
    "📚 Study Hours Per Day",
    1,
    12,
    5
)

attendance = st.slider(
    "🏫 Attendance Percentage",
    50,
    100,
    80
)

assignment = st.slider(
    "📝 Assignment Score",
    0,
    100,
    70
)

midterm = st.slider(
    "📖 Midterm Score",
    0,
    100,
    70
)

participation = st.slider(
    "🙋 Participation Score",
    0,
    100,
    70
)

# ---------------- PREDICTION ---------------- #

if st.button("Predict Performance"):

    features = np.array([
        [
            study_hours,
            attendance,
            assignment,
            midterm,
            participation
        ]
    ])

    prediction = model.predict(features)

    score = prediction[0]

    # ---------------- GRADE ---------------- #

    if score >= 90:
        grade = "A+"
        remark = "Outstanding Performance 🌟"

    elif score >= 80:
        grade = "A"
        remark = "Excellent Performance 🎉"

    elif score >= 70:
        grade = "B"
        remark = "Good Performance 👍"

    elif score >= 60:
        grade = "C"
        remark = "Average Performance 🙂"

    else:
        grade = "D"
        remark = "Needs Improvement ⚠️"

    # ---------------- OUTPUT ---------------- #

    st.success(
        f"Predicted Overall Score: {score:.2f}"
    )

    st.info(f"Predicted Grade: {grade}")

    st.warning(f"Performance Remark: {remark}")

    # Progress Bar
    st.subheader("📊 Performance Meter")

    progress_value = int(score)

    st.progress(progress_value)

    # AI Insights
    st.subheader("🧠 AI Insights")

    if attendance < 75:
        st.error(
            "Low attendance may negatively affect performance."
        )

    if study_hours < 3:
        st.warning(
            "Increasing study hours may improve results."
        )

    if assignment < 60:
        st.warning(
            "Assignment performance needs improvement."
        )

    if score >= 85:
        st.success(
            "Student is predicted to perform exceptionally well."
        )
        st.markdown("---")
st.markdown(
    "### 🚀 Developed by Iram Saleem | AI & ML Dashboard"
)