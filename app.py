import streamlit as st
from analyzer import analyze_resume
from file_reader import read_pdf, read_docx, read_txt

st.set_page_config(page_title="AI Resume Weakness Detector")

st.title("📄 AI Resume Weakness Detector")

# -------- Resume Upload --------
st.subheader("Upload Resume (PDF / DOCX / TXT)")
resume_file = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx", "txt"]
)

# -------- Job Description --------
st.subheader("Job Description (Paste Text)")
job_text = st.text_area(
    "Paste the job description here",
    height=200
)

def extract_text(file):
    if file.name.endswith(".pdf"):
        return read_pdf(file)
    elif file.name.endswith(".docx"):
        return read_docx(file)
    elif file.name.endswith(".txt"):
        return read_txt(file)

# -------- Analyze Button --------
if st.button("Analyze Resume"):
    if resume_file and job_text.strip():

        resume_text = extract_text(resume_file)

        with st.spinner("Analyzing resume..."):
            result = analyze_resume(resume_text, job_text)

        # -------- RESULT DISPLAY (INSIDE BUTTON ONLY) --------
        if result["mode"] == "llama3":
            st.subheader("🧠 AI Analysis (LLaMA 3)")
            st.write(result["analysis"])

            st.subheader("✍ Improved Resume")
            st.text_area(
                "Copy your improved resume",
                result["improved_resume"],
                height=350
            )

        else:
            st.subheader("⚠ Fallback Analysis")
            st.write(result["analysis"])

    else:
        st.warning("Please upload resume and paste job description")
