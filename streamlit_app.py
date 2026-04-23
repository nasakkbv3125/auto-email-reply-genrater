import streamlit as st
from langchain_ai import process_email

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(layout="wide")
st.title("🤖 AI Email Automation Dashboard")

# ==============================
# SESSION STATE
# ==============================
if "emails" not in st.session_state:
    st.session_state.emails = []

if "selected_emails" not in st.session_state:
    st.session_state.selected_emails = []

if "results" not in st.session_state:
    st.session_state.results = {}

if "logs" not in st.session_state:
    st.session_state.logs = []

# ==============================
# LOAD EMAILS (TEST MODE)
# ==============================
if st.button("📥 Load Emails"):
    st.session_state.emails = [
        "Can you send me the report?",
        "Let's schedule a meeting tomorrow.",
        "Thanks for your support!",
        "I am facing issues with the system."
    ]
    st.session_state.logs.append("📥 Emails loaded")

# ==============================
# ACTION BUTTONS
# ==============================
colA, colB, colC = st.columns(3)

auto_btn = colA.button("⚡ Auto Reply")
review_btn = colB.button("🔍 Review")
send_btn = colC.button("📤 Send Selected")

st.divider()

# ==============================
# LAYOUT
# ==============================
left, center, right = st.columns([1, 2, 1])

# ==============================
# LEFT: EMAIL SELECTION
# ==============================
with left:
    st.subheader("📩 Email Queue")

    st.session_state.selected_emails = []

    for i, email in enumerate(st.session_state.emails):
        if st.checkbox(email[:40], key=f"check_{i}"):
            st.session_state.selected_emails.append(email)

# ==============================
# AUTO MODE
# ==============================
if auto_btn:
    for email in st.session_state.selected_emails:
        process_email(email)
        st.session_state.logs.append("⚡ Auto reply sent")

# ==============================
# REVIEW MODE
# ==============================
if review_btn:
    for email in st.session_state.selected_emails:
        result = process_email(email)
        st.session_state.results[email] = result
        st.session_state.logs.append("🔍 Email processed for review")

# ==============================
# CENTER: REVIEW PANEL
# ==============================
with center:
    st.subheader("📄 Review Panel")

    for email, result in st.session_state.results.items():

        st.markdown("### Email")
        st.info(email)

        if "Reply:" in result:
            intent = result.split("Reply:")[0]
            reply = result.split("Reply:")[1]
        else:
            intent = "Unknown"
            reply = result

        st.success(intent.strip())

        edited_reply = st.text_area(
            "✏️ Edit Reply", reply.strip(), key=email
        )

# ==============================
# SEND MODE
# ==============================
if send_btn:
    for email in st.session_state.results:
        st.session_state.logs.append("📤 Reply sent")
    st.success("Selected replies sent!")

# ==============================
# RIGHT: LOGS
# ==============================
with right:
    st.subheader("📡 Activity Log")

    if st.session_state.logs:
        for log in reversed(st.session_state.logs[-10:]):
            st.write("•", log)
    else:
        st.write("No activity yet")