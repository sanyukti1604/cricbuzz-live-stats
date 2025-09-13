import streamlit as st

st.title("Admin Page 🛠️")
st.write("This page will allow CRUD operations on your database.")


import streamlit as st
import mysql.connector
import pandas as pd

st.title("Admin CRUD - Live Cricket Matches 🏏")

# --- Connect to MySQL ---
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="cricket_db"
)
cursor = conn.cursor(dictionary=True)

# --- Function to fetch all matches ---
def fetch_matches():
    cursor.execute("SELECT * FROM live_matches ORDER BY last_updated DESC")
    return pd.DataFrame(cursor.fetchall())

# --- Sidebar for CRUD operations ---
operation = st.sidebar.selectbox("Choose Operation", ["Read", "Create", "Update", "Delete"])

# ----------------- READ -----------------
if operation == "Read":
    st.subheader("All Live Matches")
    df = fetch_matches()
    if df.empty:
        st.warning("No matches available")
    else:
        st.dataframe(df)

# ----------------- CREATE -----------------
elif operation == "Create":
    st.subheader("Add New Match")
    series_name = st.text_input("Series Name")
    match_title = st.text_input("Match Title")
    status = st.selectbox("Status", ["Live", "Completed", "Upcoming"])
    team1 = st.text_input("Team 1")
    team2 = st.text_input("Team 2")
    team1_score = st.text_input("Team 1 Score")
    team2_score = st.text_input("Team 2 Score")
    
    if st.button("Add Match"):
        cursor.execute("""
            INSERT INTO live_matches (series_name, match_title, status, team1, team2, team1_score, team2_score)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, (series_name, match_title, status, team1, team2, team1_score, team2_score))
        conn.commit()
        st.success("Match added successfully!")

# ----------------- UPDATE -----------------
elif operation == "Update":
    st.subheader("Update Match")
    df = fetch_matches()
    match_list = df["id"].tolist()
    match_id = st.selectbox("Select Match ID to Update", match_list)
    
    series_name = st.text_input("Series Name")
    match_title = st.text_input("Match Title")
    status = st.selectbox("Status", ["Live", "Completed", "Upcoming"])
    team1 = st.text_input("Team 1")
    team2 = st.text_input("Team 2")
    team1_score = st.text_input("Team 1 Score")
    team2_score = st.text_input("Team 2 Score")
    
    if st.button("Update Match"):
        cursor.execute("""
            UPDATE live_matches
            SET series_name=%s, match_title=%s, status=%s, team1=%s, team2=%s,
                team1_score=%s, team2_score=%s
            WHERE id=%s
        """, (series_name, match_title, status, team1, team2, team1_score, team2_score, match_id))
        conn.commit()
        st.success("Match updated successfully!")

# ----------------- DELETE -----------------
elif operation == "Delete":
    st.subheader("Delete Match")
    df = fetch_matches()
    match_list = df["id"].tolist()
    match_id = st.selectbox("Select Match ID to Delete", match_list)
    
    if st.button("Delete Match"):
        cursor.execute("DELETE FROM live_matches WHERE id=%s", (match_id,))
        conn.commit()
        st.success("Match deleted successfully!")

cursor.close()
conn.close()
