import streamlit as st
import numpy as np
import joblib

# -----------------------------
# Load model & scaler
# -----------------------------
model = joblib.load("scholarship_model.pkl")
scaler = joblib.load("scaler.pkl")

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Scholarship Eligibility Predictor",
    layout="centered",
    page_icon="🎓"
)

# -----------------------------
# Custom CSS for styling
# -----------------------------
st.markdown("""
<style>
/* Background Gradient */
.stApp {
    background: linear-gradient(135deg, #f9f8ff, #e0f7ff, #fff0f0);
    font-family: 'Segoe UI', sans-serif;
}

/* Main content cards */
div.stExpander {
    background: rgba(255,255,255,0.9);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

/* Headings */
h1 {
    color: #3b5bdb;
    font-weight: 700;
    text-align: center;
}
h3 {
    color: #555;
    border-left: 5px solid #748ffc;
    padding-left: 10px;
    margin-top: 25px;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg,#748ffc,#91a7ff);
    color: white;
    font-size: 18px;
    font-weight: 600;
    border-radius: 12px;
    padding: 12px;
    width: 100%;
    transition: 0.3s;
}
.stButton>button:hover {
    background: linear-gradient(90deg,#5c7cfa,#748ffc);
    transform: scale(1.03);
    box-shadow: 0px 6px 18px rgba(116,143,252,0.4);
}

/* Input fields & dropdowns */
input, textarea, select {
    border-radius: 10px !important;
    border: 1px solid #d0d7ff !important;
    padding: 8px !important;
}

/* Success / error messages */
.stSuccess {
    border-radius: 12px;
    background-color: #e6fcf5;
}
.stError {
    border-radius: 12px;
    background-color: #fff5f5;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.title("🎓 Foreign Scholarship Eligibility Predictor")
st.markdown("<p style='text-align:center; color:#555;'>Enter your details to check your eligibility for foreign scholarships.</p>", unsafe_allow_html=True)

# -----------------------------
# About Section
# -----------------------------
st.subheader("📘 About This Scholarship")
with st.expander("Click here to read about the scholarship program"):
    st.markdown("""
Welcome to the *Foreign Scholarship Eligibility Predictor*!  

This app helps you determine if you are eligible for various *need-based or merit-based scholarships* abroad.

*Scholarship Highlights:*
- Covers tuition, accommodation, and sometimes living expenses
- Requires academic performance and/or financial need
- Documents: transcripts, SOPs, recommendation letters
""")

# -----------------------------
# Scholarship Highlights
# -----------------------------
st.subheader("✨ Scholarship Highlights & Perks")
with st.expander("Click here to view scholarship highlights and advantages"):
    st.markdown('<div style="border-radius:12px;padding:15px;margin-bottom:10px;background:linear-gradient(90deg,#fef9f9,#f0f4ff)"><h4>Fully Funded</h4><p>Covers tuition, living expenses, travel, and more.</p></div>', unsafe_allow_html=True)
    st.markdown('<div style="border-radius:12px;padding:15px;margin-bottom:10px;background:linear-gradient(90deg,#f0f4ff,#fef9f9)"><h4>International Exposure</h4><p>Study at top universities abroad with networking opportunities.</p></div>', unsafe_allow_html=True)
    st.markdown('<div style="border-radius:12px;padding:15px;margin-bottom:10px;background:linear-gradient(90deg,#fef9f9,#f0f4ff)"><h4>Merit Recognition</h4><p>Rewarding academic excellence, leadership, and extracurricular achievements.</p></div>', unsafe_allow_html=True)
    st.markdown('<div style="border-radius:12px;padding:15px;margin-bottom:10px;background:linear-gradient(90deg,#f0f4ff,#fef9f9)"><h4>Career & Mentorship Support</h4><p>Guidance for internships, research, and career development opportunities.</p></div>', unsafe_allow_html=True)

# -----------------------------
# Eligibility Criteria
# -----------------------------
st.subheader("✅ Eligibility Criteria")
with st.expander("Click here to view the eligibility requirements"):
    st.markdown("""
- *Academic Excellence:* High GPA and relevant achievements
- *Language Proficiency:* IELTS, TOEFL, or PTE
- *Required Documents:* SOP, recommendation letters, transcripts, CV, passport, financial documents
- *Other Factors:* Research/Extracurricular experience, early application
""")

# -----------------------------
# How to Apply
# -----------------------------
st.subheader("📝 How to Apply")
with st.expander("Click here for step-by-step application guidance"):
    st.markdown("""
1. Search government, university, and private programs
2. Check eligibility (citizenship, degree, language)
3. Prepare documents (SOP, transcripts, CV, recommendation letters)
4. Submit applications to multiple scholarships
5. Track deadlines and follow-up
""")

# -----------------------------
# Subject Priorities
# -----------------------------
st.subheader("📚 Subject Priorities")
with st.expander("Select your preferred subjects / field of study"):
    subjects = ["Engineering", "Computer Science", "Business", "Medical & Health",
                "Arts & Humanities", "Social Sciences", "Law", "Education", "Natural Sciences", "Other"]
    selected_subjects = st.multiselect("Select subjects (multiple allowed)", subjects)
    if selected_subjects:
        st.markdown(f"Selected: {', '.join(selected_subjects)}")
    else:
        st.info("No subjects selected yet.")

# -----------------------------
# Personal Information
# -----------------------------
st.subheader("👤 Personal Information")
full_name = st.text_input("Full Name")
dob = st.date_input("Date of Birth")
nationality = st.text_input("Nationality")
residency = st.selectbox("Residency Status", ["Resident", "Non-Resident", "Other"])

# -----------------------------
# Academic Background
# -----------------------------
st.subheader("🎓 Academic Background")
hs_gpa = st.slider("High School / Undergraduate GPA (2.5 - 4.0)", 2.5, 4.0, 3.5, 0.01)
ielts_score = st.slider("High School IELTS Score (5.5 - 9.0)", 5.5, 9.0, 7.0, 0.1)

# -----------------------------
# Financial Situation
# -----------------------------
st.subheader("💰 Financial Situation")
family_income = st.number_input("Family Monthly Income (USD)", 2000, 15000, 5000, step=100)

# -----------------------------
# Additional Info
# -----------------------------
st.subheader("📌 Additional Information")
research = st.selectbox("Research Experience", ["No", "Yes"])
extracurricular = st.selectbox("Extracurricular Activities", ["No", "Yes"])
research_val = 1 if research=="Yes" else 0
extra_val = 1 if extracurricular=="Yes" else 0

# -----------------------------
# Check Eligibility
# -----------------------------
st.subheader("🔍 Check Eligibility")
if st.button("Check Eligibility"):
    user_data = np.array([[hs_gpa, ielts_score, family_income, research_val, extra_val]])
    user_data_scaled = scaler.transform(user_data)
    prediction = model.predict(user_data_scaled)
    probability = model.predict_proba(user_data_scaled)[0][1]
    
    if prediction[0]==1:
        st.success(f"🎉 Eligible! Confidence: {probability*100:.2f}%")
    else:
        st.error(f"❌ Not eligible. Confidence: {(1-probability)*100:.2f}%")

# -----------------------------
# Contact Section
# -----------------------------
st.subheader("📞 Contact Us")
with st.expander("Click here for contact info"):
    st.markdown("""
Email: scholarshipsupport@example.com  
Phone: +1-234-567-890  
Website: [www.scholarshipinfo.org](https://www.scholarshipinfo.org)
""")
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Your Message")
    if st.button("Send Message"):
        if name and email and message:
            st.success("Thank you! Your message has been sent successfully.")
        else:
            st.error("Please fill out all fields before sending.")
