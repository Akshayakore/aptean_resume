import streamlit as st
import os
import shutil

# Directories
UPLOAD_DIR = "resumes"
HR_DIR = "hr_resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(HR_DIR, exist_ok=True)

st.title("Candidate Portal")

# Upload resume
uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])

if uploaded_file:
    # Save temporarily
    temp_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.success(f"Resume '{uploaded_file.name}' uploaded successfully!")
    st.write("File size:", uploaded_file.size, "bytes")

    # Submit button
    if st.button("Submit to HR"):
        hr_file_path = os.path.join(HR_DIR, uploaded_file.name)
        shutil.move(temp_path, hr_file_path)  # move file to HR folder
        st.success("Resume submitted to HR successfully!")
