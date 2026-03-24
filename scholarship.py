import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Scholarship Pro", page_icon="📝", layout="wide")

def get_scholarship_data(gpa, income, category, gender):
    # This dictionary stores both eligibility logic and document requirements
    schemes = [
        {
            "id": "NSP",
            "name": "NSP: Central Sector Scheme (PM-USP)",
            "eligible": gpa >= 8.0 and income <= 4.5,
            "docs": [
                "Aadhaar Card (Seeded with Bank Account)",
                "Previous Year Marksheet (Class 12/Last Sem)",
                "Income Certificate (Issued by SDM/Tehsildar)",
                "Domicile Certificate",
                "Bonafide Certificate from College",
                "Fee Receipt (Current Year)"
            ],
            "link": "https://scholarships.gov.in/"
        },
        {
            "id": "HDFC",
            "name": "HDFC Bank Parivartan ECSS",
            "eligible": gpa >= 5.5 and income <= 2.5,
            "docs": [
                "Passport Size Photograph",
                "Previous Year Marksheet",
                "Identity Proof (Voter ID/Aadhaar/DL)",
                "Admission Proof (Fee Receipt/ID Card)",
                "Income Proof (Gram Panchayat/Sarpanch/SDM)",
                "Bank Passbook or Cancelled Cheque"
            ],
            "link": "https://www.buddy4study.com/page/hdfc-bank-parivartan-ecss-programme"
        },
        {
            "id": "RELIANCE",
            "name": "Reliance Foundation Undergraduate Scholarship",
            "eligible": gpa >= 6.0 and income <= 15.0, # Note: Preference for < 2.5L
            "docs": [
                "Class 10 & 12 Marksheets",
                "Bonafide Student Certificate",
                "Family Income Proof",
                "Two Letters of Reference (Academic & Character)",
                "Aptitude Test Score (Mandatory after application)"
            ],
            "link": "https://www.scholarships.reliancefoundation.org/"
        }
    ]
    return [s for s in schemes if s["eligible"]]

# --- UI Setup ---
st.title("🎓 Scholarship Predictor & Document Assistant")

with st.sidebar:
    st.header("Your Profile")
    name = st.text_input("Name", "Akanksha")
    gpa = st.number_input("CGPA / Percentage", 0.0, 100.0, 8.5)
    income = st.number_input("Annual Income (Lakhs)", 0.0, 50.0, 2.0)
    gender = st.selectbox("Gender", ["Female", "Male", "Other"])
    category = st.selectbox("Category", ["General", "OBC", "SC/ST", "EWS"])

if st.button("Check Eligibility & Documents"):
    matches = get_scholarship_data(gpa, income, category, gender)
    
    if matches:
        st.success(f"Hello {name}, you are eligible for {len(matches)} major schemes!")
        
        for scheme in matches:
            with st.expander(f"📋 Details for {scheme['name']}"):
                col_a, col_b = st.columns([2, 1])
                
                with col_a:
                    st.write("### ✅ Required Documents:")
                    for doc in scheme["docs"]:
                        st.write(f"- {doc}")
                
                with col_b:
                    st.write("### 🔗 Action:")
                    st.link_button("Official Application Link", scheme["link"])
                    st.info("Tip: Ensure your Income Certificate is less than 6 months old.")
    else:
        st.error("No matches found. Try updating your profile or check State-specific portals.")

# --- General Engineering Document Tips ---
st.divider()
st.subheader("💡 Pro-Tips for BTech Applications")
st.info("""
* *Bonafide Certificate:* You can usually get this from your college registrar's office.
* *Aadhaar Seeding:* Ensure your Aadhaar is linked to your bank account; otherwise, NSP payments will fail.
* *Income Certificate:* For most government schemes, this must be issued by a Tehsildar or higher authority, not just a self-affidavit.
""")