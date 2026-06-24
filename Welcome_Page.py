import streamlit as st
import sqlite3

# Page Config
st.set_page_config(
    page_title="AI Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Database Connection
conn = sqlite3.connect(
    "users.db",
    check_same_thread=False
)

c = conn.cursor()

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

    st.sidebar.title("🎓 Navigation")
st.sidebar.markdown("---")

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Menu",
    ["Login", "Signup"]
)

# ---------------- SIGNUP ---------------- #

if menu == "Signup":

    st.title("📝 Create New Account")

    new_user = st.text_input("Username")

    new_password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Signup"):

        # Check Existing User
        c.execute(
            "SELECT * FROM users WHERE username=?",
            (new_user,)
        )

        existing_user = c.fetchone()

        if existing_user:

            st.warning("Username already exists!")

        else:

            c.execute(
                "INSERT INTO users(username,password) VALUES(?,?)",
                (new_user, new_password)
            )

            conn.commit()

            st.success(
                "Account Created Successfully ✅"
            )

# ---------------- LOGIN ---------------- #

if menu == "Login":

    st.title("🔐 Login System")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        c.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = c.fetchone()

        if user:

            st.session_state.logged_in = True

            st.session_state.username = username

            st.success(
                f"Welcome {username} 🚀"
            )

        else:
            st.error("Invalid Username or Password")

# ---------------- HOME PAGE ---------------- #

if st.session_state.logged_in:

    st.title("📊 Student Performance Dashboard")
    st.image(
    "https://cdn-icons-png.flaticon.com/512/4140/4140048.png",
    width=120
)
    st.success(
        f"Logged in as: {st.session_state.username}"
    )

    st.markdown("""
    ## 🎓 Professional AI Dashboard

    Features:

    ✅ Multi-Page Dashboard  
    ✅ Interactive Analytics  
    ✅ Random Forest Prediction  
    ✅ AI-Based Insights  
    ✅ Secure Authentication System  
    """)

    # Logout
    if st.button("Logout"):

        st.session_state.logged_in = False

        st.rerun()