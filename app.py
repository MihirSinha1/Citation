import streamlit as st
from citation_creation import citation,get_performance_summary# import your citation function
import os
import mysql.connector
from data_handling import get_curated_login_user_data

conn = mysql.connector.connect(
    host='127.0.0.1',        # or your server IP
    user='root',    # MySQL username
    password='',# MySQL password
    database='220816_1660648339' # Name of the database
)

# Sample employee list (replace with actual names from your DataFrame)
employee_names = [
    "Anjali Kapoor", "Rohan Singh", "Priya Sharma", "Mohit Verma", "Sneha Jain",
    "Tarun Mishra", "Kavita Banerjee", "Varun Iyer", "Neha Patel", "Aamir Khan",
    "Saurabh Ray", "Deepika Bhatt", "Yash Mehta", "Gaurav Rana", "Lakshmi Nair"
]

# Title
st.title("📄 HR Citation Generator")

# Search box with dropdown + validation
selected_name = st.selectbox(
    "🔍 Select or search employee name",
    options=[""] + employee_names,
    index=0,
    help="Start typing to search or select from the list"
)

# Comment box
comments = st.text_area("🗣️ Manager Comments", placeholder="Enter feedback for the employee...")

# Generate button
if st.button("🚀 Generate Citation"):
    if selected_name == "":
        st.warning("Please select a valid employee name from the list.")
    else:
        # # Simulate backend summary generation (replace with actual logic)
        # summary = [
        #     "In Current year, their performance was: Very good performance",
        #     "In Last year, their performance was: Very good performance",
        #     "In 2nd last year, their performance was: Good performance",
        #     "In 3rd last year, their performance was: Very good performance",
        #     "In 4th last year, their performance was: Very good performance",
        #     "In 5th last year, their performance was: Very good performance"
        # ]

        # # Call citation function
        # api_key = os.getenv("OPENAI_API_KEY")  # or use st.secrets
        df=get_curated_login_user_data(conn)
        summary=get_performance_summary(selected_name,df)
        citation_text = citation(summary, comments)

        # Display result
        st.markdown("### 📝 Generated Citation")
        st.write(citation_text)
