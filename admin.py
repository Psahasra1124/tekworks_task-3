import streamlit as st
import mysql.connector
import pandas as pd

# ---------- DB CONNECTION ----------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="au@12345678",
        database="complaint_db"
    )

st.title("🧑‍💼 Admin Complaint Dashboard")

menu = st.sidebar.selectbox(
    "Admin Menu",
    ["View Complaints", "Update Complaint Status"]
)

# ---------- VIEW ALL COMPLAINTS ----------
if menu == "View Complaints":
    st.subheader("All Complaints")

    conn = get_connection()
    df = pd.read_sql("SELECT * FROM complaints", conn)
    conn.close()

    if not df.empty:
        st.dataframe(df)
    else:
        st.warning("No complaints found")

# ---------- UPDATE STATUS ----------
elif menu == "Update Complaint Status":
    st.subheader("Update Complaint Status")

    complaint_id = st.number_input("Complaint ID", min_value=1)
    status = st.selectbox(
        "Status",
        ["Open", "In Progress", "Closed"]
    )

    if st.button("Update Status"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE complaints SET status=%s WHERE id=%s",
            (status, int(complaint_id))
        )
        conn.commit()
        conn.close()

        st.success("Complaint status updated")
