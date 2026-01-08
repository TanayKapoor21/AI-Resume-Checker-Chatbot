import streamlit as st
from resume_parser import extract_text
from resume_analyzer import analyze_resume
from chatbot import chatbot_response

st.set_page_config(page_title="AI Resume Checker", layout="wide")

st.title("📄 AI Resume Checker & Chatbot")

uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])

if uploaded_file:
    resume_text = extract_text(uploaded_file)

    st.subheader("📊 Resume Analysis")
    score, feedback = analyze_resume(resume_text)

    st.metric("Resume Score", f"{score}/100")

    if feedback:
        for f in feedback:
            st.warning(f)
    else:
        st.success("Great resume structure!")

    st.subheader("🤖 Ask Resume Chatbot")
    user_query = st.text_input("Ask anything about your resume")

    if user_query:
        response = chatbot_response(user_query, resume_text)
        st.write(response)
