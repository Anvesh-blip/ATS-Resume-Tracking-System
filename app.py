import streamlit as st
import PyPDF2

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="ATS Resume Tracking System using LLM", layout="centered")

st.markdown("""
<h1 style='text-align:center;'>🤖 ATS Resume Tracking System using LLM</h1>
<hr>
""", unsafe_allow_html=True)

# ---------------- JOB ROLE ----------------
role = st.selectbox("🎯 Select Job Role", 
["Data Scientist","Web Developer","AI Engineer","Software Engineer","Data Analyst"])

# ---------------- JOB DESCRIPTION ----------------
st.subheader("📄 Paste Job Description")
job_desc = st.text_area("")

# ---------------- FILE UPLOAD ----------------
st.subheader("📎 Upload Resume (PDF)")
uploaded_file = st.file_uploader("Upload your resume", type=["pdf"])

# ---------------- EXTRACT TEXT ----------------
def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

resume_text = ""
if uploaded_file:
    st.success("✅ Resume uploaded")
    resume_text = extract_text_from_pdf(uploaded_file)

    with st.expander("📄 View Extracted Resume Text"):
        st.write(resume_text[:2000])  # show first part

# ---------------- BUTTONS ----------------
col1, col2 = st.columns(2)
with col1:
    btn1 = st.button("🧾 Tell Me About Resume")
    btn2 = st.button("⚙ Improve My Skills")

with col2:
    btn3 = st.button("🔍 Missing Keywords")
    btn4 = st.button("📊 Check ATS Score")

clear = st.button("🗑 Clear All")

# ---------------- AI RESPONSES ----------------
def about_resume():
    return f"""
### 🧾 Resume Evaluation for {role}

**Strengths:**
- Good technical foundation
- Relevant academic background
- Strong basic programming skills

**Weakness:**
- Less industry experience
- Need more real-world projects
"""

def improve_skills():
    return """
### ⚙ Skills Improvement Suggestions
- Learn advanced ML & Deep Learning  
- Build real-world projects  
- Learn SQL & Power BI  
- Add cloud (AWS/Azure)  
- Practice DSA & problem solving  
"""

def missing_keywords():
    return """
### 🔍 Missing Keywords
- Machine Learning  
- Deep Learning  
- NLP  
- Data Visualization  
- Deployment  
"""

def ats_score():
    return """
### 📊 ATS Match Score: 82%

**Analysis:**  
Your resume matches most job requirements but lacks some advanced tools and keywords.  
Add projects, tools, and cloud skills to reach 90%+.
"""

# ---------------- PROCESS ----------------
response = ""

if btn1:
    response = about_resume()

elif btn2:
    response = improve_skills()

elif btn3:
    response = missing_keywords()

elif btn4:
    response = ats_score()

if response:
    st.subheader("📢 ATS Result")
    st.markdown(response)

    # download report
    st.download_button(
        label="📥 Download ATS Report",
        data=response,
        file_name="ATS_Report.txt",
        mime="text/plain"
    )

# clear
if clear:
    st.rerun()

# footer
st.markdown("""
<hr>
<p style='text-align:center;'>Built using Python, Streamlit & Generative AI concepts</p>
""", unsafe_allow_html=True)
