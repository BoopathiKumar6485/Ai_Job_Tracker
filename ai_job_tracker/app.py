import streamlit as st
from database import *
from pdf_generator import generate_pdf
import pandas as pd

create_table()

st.title("Job Application Tracker")

menu = ["Add Candidate", "View Candidates"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- ADD ----------------
if choice == "Add Candidate":
    st.subheader("Add New Candidate")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=18, max_value=60)
    qualification = st.text_input("Qualification")
    level = st.selectbox("Interview Level", ["L1", "L2", "HR"])
    status = st.selectbox("Interview Status", ["Clear", "Not Clear"])
    reason = st.text_area("Rejection Reason")

    if st.button("Add Candidate"):
        add_candidate(name, age, qualification, level, status, reason)
        st.success("Candidate Added Successfully!")

# ---------------- VIEW ----------------
elif choice == "View Candidates":
    st.subheader("All Candidates")



    data = get_all_candidates()

    if data:
        df = pd.DataFrame(data, columns=[
            "ID", "Name", "Age", "Qualification",
            "Level", "Interview Status", "Rejection Reason"
        ])

        st.dataframe(df, use_container_width=True)

        # Delete Section
        st.subheader("Delete Candidate")
        delete_id = st.number_input("Enter Candidate ID to Delete", min_value=1)
        if st.button("Delete"):
            delete_candidate(delete_id)
            st.success("Candidate Deleted!")
            st.rerun()

        # Update Section
        st.subheader("Update Candidate")
        update_id = st.number_input("Enter Candidate ID to Update", min_value=1, key="update")

        selected = df[df["ID"] == update_id]

        if not selected.empty:
            name = st.text_input("Name", selected["Name"].values[0])
            age = st.number_input("Age", value=int(selected["Age"].values[0]))
            qualification = st.text_input("Qualification", selected["Qualification"].values[0])
            level = st.selectbox("Level", ["L1","L2","HR"])
            status = st.selectbox("Status", ["Clear","Not Clear"])
            reason = st.text_area("Reason", selected["Rejection Reason"].values[0])

            if st.button("Update Now"):
                update_candidate(update_id, name, age, qualification, level, status, reason)
                st.success("Updated Successfully!")
                #st.rerun()

    # PDF Download
    if st.button("Download All as PDF"):
        file_path = generate_pdf()
        with open(file_path, "rb") as f:
            st.download_button(
                label="Download PDF",
                data=f,
                file_name="candidates_report.pdf",
                mime="application/pdf"
            )