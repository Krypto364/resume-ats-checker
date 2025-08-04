import streamlit as st
from resume_parser import extract_text_from_pdf
from ats_scoring import calculate_ats_score
from utils import convert_pdf_to_jpg

st.set_page_config(page_title="Resume ATS Checker", layout="centered")

# Load custom CSS
with open("static/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>📄 Resume ATS Score Checker</h1>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])

if uploaded_file:
    st.success("✅ File uploaded!")

    # Extract text
    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("📑 Extracted Resume Text:")
    st.text_area("", resume_text, height=250)

    # ATS Score
    if st.button("📊 Check ATS Score"):
        score, missing = calculate_ats_score(resume_text)
        st.metric(label="ATS Score", value=f"{score}/100")

        if missing:
            st.warning("🧩 Missing important keywords:")
            for keyword in missing:
                st.write(f"❌ {keyword}")
        else:
            st.success("✅ All key skills found!")

    # PDF to JPG
    if st.button("🖼️ Convert PDF to Image"):
        images = convert_pdf_to_jpg(uploaded_file)
        for image in images:
            st.image(image, use_column_width=True)
