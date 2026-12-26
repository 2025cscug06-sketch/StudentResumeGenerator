
import streamlit as st

st.set_page_config(
    page_title="Student Resume Generator",
    layout="centered"
)

st.title("STUDENT RESUME GENERATOR")
st.write("Create Your Professional Resume")
st.write("Enter your details below to prepare your resume.")

st.header("1. Personal Details")

name = st.text_input("Full Name", placeholder="Example: Priya Kumar")
dob = st.text_input("Date of Birth", placeholder="DD-MM-YYYY")
email = st.text_input("Email Address", placeholder="Example: priya@gmail.com")
phone = st.text_input("Phone Number", placeholder="Enter your phone number")
address = st.text_area("Address", placeholder="Enter your address")

st.header("2. Educational Qualification")

education = st.text_area(
    "Education Details",
    placeholder="Example:\nB.Sc Computer Science - passing year 2026\nABC College\nPercentage: 85%"
)

st.header("3. Technical Skills")

skills = st.text_area(
    "Your Skills",
    placeholder="Example: Python, HTML, CSS, MS Office"
)

st.header("4. Projects")

projects = st.text_area(
    "Project Details",
    placeholder="Example: Student Management System"
)

st.header("5. Achievements")

achievements = st.text_area(
    "Your Achievements",
    placeholder="Example: First Prize in Paper Presentation"
)

st.header("6. Personal Information")

languages = st.text_input(
    "Languages Known",
    placeholder="Example: Tamil, English"
)

hobbies = st.text_input(
    "Hobbies",
    placeholder="Example: Reading, Drawing"
)

st.header("7. Career Objective")

objective = st.text_area(
    "Career Objective",
    placeholder="Write your career objective here..."
)


if st.button("Generate Resume"):

    resume = f"""
STUDENT RESUME

PERSONAL DETAILS

Name: {name}
Date of Birth: {dob}
Email: {email}
Phone: {phone}
Address: {address}

EDUCATIONAL QUALIFICATION

{education}

TECHNICAL SKILLS

{skills}

PROJECTS

{projects}

ACHIEVEMENTS

{achievements}

PERSONAL INFORMATION

Languages: {languages}
Hobbies: {hobbies}

CAREER OBJECTIVE

{objective}
"""

    st.success("Your Resume is Ready!")

    st.text_area("Resume Preview", resume, height=400)

    st.download_button(
        "Download Resume (TXT)",
        resume,
        file_name="Student_Resume.txt"
    )

    from fpdf import FPDF

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.multi_cell(0, 8, resume)

    pdf_output = bytes(pdf.output())

    st.download_button(
        "Download Resume (PDF)",
        pdf_output,
        file_name="Student_Resume.pdf",
        mime="application/pdf"
    )

