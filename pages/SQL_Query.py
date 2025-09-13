import streamlit as st

st.title("SQL Query Page 🗄️")
st.write("This page will let you run custom SQL queries.")

import streamlit as st
import mysql.connector
import pandas as pd

st.title("SQL Query Cricket Data 🏏")

# --- Connect to MySQL ---
conn = mysql.connector.connect(
    host="localhost",
    user="root",             # your MySQL username
    password="123456", # your MySQL password
    database="cricket_db"
)

# --- Input SQL query ---
query = {
    "1 Find all players who represent India. Display their full name, playing role, batting style, and bowling style.": '''SELECT full_name, playing_role, batting_style, bowling_style
FROM players
WHERE country = 'India';''',
    "2 Show all cricket matches that were played in the last 30 days. Include the match description, both team names, venue name with city, and the match date. Sort by most recent matches first.": 
    '''SELECT 
    match_description,
    team1_name,
    team2_name,
    venue_name,
    venue_city,
    match_date
FROM matchdata
WHERE match_date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
ORDER BY match_date DESC;''',
    "3 List the top 10 highest run scorers in ODI cricket. Show player name, total runs scored, batting average, and number of centuries. Display the highest run scorer first.": 
    '''SELECT 
    player_name,
    total_runs,
    batting_avg,
    centuries
FROM batting_bowling_stats
WHERE format = 'ODI'
ORDER BY total_runs DESC
LIMIT 10;''',
    "4  Display all cricket venues that have a seating capacity of more than 50,000 spectators. Show venue name, city, country, and capacity. Order by largest capacity first.": 
     '''SELECT 
    venue_name,
    city,
    country,
    capacity
FROM venues
WHERE capacity > 50000
ORDER BY capacity DESC;''',
    "5 Calculate how many matches each team has won. Show team name and total number of wins. Display teams with most wins first.": 
    '''SELECT 
    winner AS team_name,
    COUNT(*) AS total_wins
FROM matches_results
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY total_wins DESC;''',
    "6  Count how many players belong to each playing role (like Batsman, Bowler, All-rounder, Wicket-keeper). Show the role and count of players for each role.": 
    '''SELECT 
    playing_role,
    COUNT(*) AS player_count
FROM players
GROUP BY playing_role
ORDER BY player_count DESC;''',
    "7 Find the highest individual batting score achieved in each cricket format (Test, ODI, T20I). Display the format and the highest score for that format.": 
    '''SELECT 
    format,
    MAX( highest_score) AS highest_score
FROM player_stats
GROUP BY format;''',
    " 8 Show all cricket series that started in the year 2024. Include series name, host country, match type, start date, and total number of matches planned.":
    '''SELECT 
    series_name,
    host_country,
    match_type,
    start_date,
    total_matches
FROM series
WHERE YEAR(start_date) = 2024
ORDER BY start_date;''',
    " 9 Find all-rounder players who have scored more than 1000 runs AND taken more than 50 wickets in their career. Display player name, total runs, total wickets, and the cricket format.": 
    '''SELECT 
    player_id,
    format,
    runs,
    wickets
FROM player_stats
WHERE runs > 1000
  AND wickets > 50;''',
    "10 Get details of the last 20 completed matches. Show match description, both team names, winning team, victory margin, victory type (runs/wickets), and venue name. Display most recent matches first.":
     '''SELECT 
    match_id,
    team1_name,
    team2_name,
    winner,
    venue_name,
    match_date
FROM matches_results
WHERE winner IS NOT NULL
ORDER BY match_date DESC
LIMIT 20;''',
    "11 Compare each player's performance across different cricket formats. For players who have played at least 2 different formats, show their total runs in Test cricket, ODI cricket, and T20I cricket, along with their overall batting average across all formats": 
     '''SELECT 
    player_name,
    SUM(CASE WHEN format = 'Test' THEN total_runs ELSE 0 END) AS test_runs,
    SUM(CASE WHEN format = 'ODI' THEN total_runs ELSE 0 END) AS odi_runs,
    SUM(CASE WHEN format = 'T20I' THEN total_runs ELSE 0 END) AS t20_runs,
    ROUND(AVG(batting_avg), 2) AS overall_batting_avg
FROM batting_bowling_stats
GROUP BY player_name
HAVING COUNT(DISTINCT format) >= 2;''',
    "12 Identify batting partnerships where two consecutive batsmen (batting positions next to each other) scored a combined total of 100 or more runs in the same innings. Show both player names, their combined partnership runs, and which innings it occurred in.": 
    '''SELECT 
    player1,
    player2,
    innings,
	partnership_runs
FROM partnerships
WHERE partnership_runs  >= 100
ORDER BY partnership_runs DESC;

''',
   "13 Examine bowling performance at different venues. For bowlers who have played at least 3 matches at the same venue, calculate their average economy rate, total wickets taken, and number of matches played at each venue. Focus on bowlers who bowled at least 4 overs in each match.":
    '''SELECT 
    player_name,
    venue_name,
    COUNT(player_id) AS matches_played,
	total_wickets
FROM bowling_stats
WHERE overs_bowled >= 4
GROUP BY player_name, venue_name
HAVING COUNT(match_id) >= 3
ORDER BY total_wickets DESC;''',
    "14 Show the last 10 completed matches (most recent first).": 
    '''SELECT 
    match_description,
    team1_name,
    team2_name,
    winner,
    venue_name,
    match_date
FROM matches_results
ORDER BY STR_TO_DATE(match_date, '%Y-%m-%d') DESC
LIMIT 10;''',
    "15 Find all matches won by each team (win count).":
    '''SELECT 
    winner,
    COUNT(*) AS total_wins
FROM matches_results
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY total_wins DESC;'''
}
# ---------- CONFIG ---------- #
#st.set_page_config(page_title="Local Food Waste Management System", layout="centered")

# ---------- HEADER ---------- #
#st.title("🍽 Local Food Waste Management System")
st.write("Streamlit is running!")

# ---------- DB CONNECTION ---------- #
def get_connection():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123456",
            database="cricket_db"
        )
        return conn
    except mysql.connector.Error as err:
        st.error(f"Database connection error: {err}")
        return None
# ---------- QUERY RUNNER ---------- #
def run_query(query):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(query)
            data = cursor.fetchall()
            cols = [desc[0] for desc in cursor.description]
            return pd.DataFrame(data, columns=cols)
        except Exception as e:
            st.error(f"Query failed: {e}")
            return pd.DataFrame()
        finally:
            conn.close()
    return pd.DataFrame()
# ---------- CUSTOM QUERY 1 ---------- #
st.subheader("🔍 Custom SQL Query ")
user_query1 = st.text_area("Enter SQL query :", "SELECT * FROM live_matches;", key="query1")

if st.button("Run Query", key="btn1"):
    df1 = run_query(user_query1)
    if not df1.empty:
        st.dataframe(df1)
    else:
        st.warning("No data returned.")

#st.title("🍽 Local Food Wastage Management System")

# Dropdown to select query
selected_query_name = st.selectbox("Select a query to run:", list(query.keys()))

if st.button("Run Query"):
   query = query[selected_query_name]
   df = pd.read_sql(query, conn)  # Fetch results into a DataFrame
   st.dataframe(df)  


import streamlit as st
import mysql.connector
import pandas as pd

# Database connection
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="123456",
    database="cricket_db"
)
cursor = conn.cursor()

# Fetch all table names
cursor.execute("SHOW TABLES")
tables = [t[0] for t in cursor.fetchall()]

st.sidebar.header("CRUD Operations")
selected_table = st.sidebar.selectbox("Select Table", tables)

# Get column names dynamically
cursor.execute(f"DESCRIBE {selected_table}")
columns = [col[0] for col in cursor.fetchall()]

operation = st.sidebar.radio("Select Operation", ["Create", "Read", "Update", "Delete"])

# ---- CREATE ----
if operation == "Create":
    st.subheader(f"Insert into {selected_table}")
    values = []
    for col in columns:
        val = st.text_input(f"Enter {col}")
        values.append(val)
    if st.button("Insert"):
        placeholders = ", ".join(["%s"] * len(values))
        sql = f"INSERT INTO {selected_table} ({', '.join(columns)}) VALUES ({placeholders})"
        cursor.execute(sql, tuple(values))
        conn.commit()
        st.success("Record inserted successfully ✅")

# ---- READ ----
elif operation == "Read":
    st.subheader(f"View {selected_table}")
    cursor.execute(f"SELECT * FROM {selected_table}")
    data = cursor.fetchall()
    df = pd.DataFrame(data, columns=columns)
    st.dataframe(df)

# ---- UPDATE ----
elif operation == "Update":
    st.subheader(f"Update {selected_table}")
    id_col = columns[0]   # assume first column is primary key
    record_id = st.text_input(f"Enter {id_col} of record to update")
    updates = {}
    for col in columns[1:]:
        new_val = st.text_input(f"New {col} (leave blank to skip)")
        if new_val:
            updates[col] = new_val

    if st.button("Update"):
        set_clause = ", ".join([f"{col}=%s" for col in updates.keys()])
        sql = f"UPDATE {selected_table} SET {set_clause} WHERE {id_col}=%s"
        cursor.execute(sql, tuple(updates.values()) + (record_id,))
        conn.commit()
        st.success("Record updated successfully ✅")

# ---- DELETE ----
elif operation == "Delete":
    st.subheader(f"Delete from {selected_table}")
    id_col = columns[0]
    record_id = st.text_input(f"Enter {id_col} of record to delete")
    if st.button("Delete"):
        sql = f"DELETE FROM {selected_table} WHERE {id_col}=%s"
        cursor.execute(sql, (record_id,))
        conn.commit()
        st.success("Record deleted successfully ❌")


# python -m streamlit run C:\cricbuzz\home_page.py
