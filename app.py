import streamlit as st
import mysql.connector

# ---------- DB CONNECTION ----------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",           # use your MySQL user
        password="au@12345678",    # use your MySQL password
        database="complaint_db"
    )

st.title("📝 Online Complaint Registration System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Register Complaint", "Search Complaint"]
)

# ---------- REGISTER COMPLAINT ----------
if menu == "Register Complaint":
    st.subheader("Register a Complaint")

    name = st.text_input("Name")
    email = st.text_input("Email")
    category = st.selectbox(
        "Category",
        ["Electricity", "Water", "Internet", "Road", "Other"]
    )
    description = st.text_area("Complaint Description")

    if st.button("Submit Complaint"):
        if name and email and description:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO complaints (name, email, category, description)
                VALUES (%s, %s, %s, %s)
                """,
                (name, email, category, description)
            )
            conn.commit()

            complaint_id = cursor.lastrowid
            conn.close()

            st.success(f"Complaint submitted successfully!")
            st.info(f"Your Complaint ID is: {complaint_id}")
        else:
            st.error("Please fill all fields")

# ---------- SEARCH COMPLAINT ----------
elif menu == "Search Complaint":
    st.subheader("Search Complaint by ID")

    complaint_id = st.number_input("Enter Complaint ID", min_value=1)

    if st.button("Search"):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM complaints WHERE id=%s",
            (int(complaint_id),)
        )
        result = cursor.fetchone()
        conn.close()

        if result:
            with st.expander("Complaint Details"):
                st.write("Name:", result["name"])
                st.write("Email:", result["email"])
                st.write("Category:", result["category"])
                st.write("Description:", result["description"])
                st.write("Status:", result["status"])
                st.write("Created At:", result["created_at"])
        else:
            st.error("Complaint not found")
