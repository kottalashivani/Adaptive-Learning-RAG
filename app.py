
import streamlit as st

# Application title
st.title("Adaptive Learning RAG")

# Application description
st.write("Your Personalised AI Study Assistant")

# Sidebar
st.sidebar.title("Student Dashboard")

# Student name
student_name = st.sidebar.text_input("Enter your name")

# Learning level
level = st.sidebar.selectbox(
    "Choose your learning level",
    ["Beginner", "Intermediate", "Advanced"]
)

# Display student details
if student_name:
    st.success(f"Welcome {student_name}!")

st.write("Your Learning Level:", level)

# PDF Upload Section

st.header("Upload Your Study Materials")

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("PDF uploaded successfully!")

    st.write("File name:", uploaded_file.name)
