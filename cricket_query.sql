-- 1 Find all players who represent India. Display their full name, playing role, batting style, and bowling style.
SELECT full_name, playing_role, batting_style, bowling_style
FROM players
WHERE country = 'India';

-- 2 Show all cricket matches that were played in the last 30 days. Include the match description, both team names, venue name with city, and the match date. Sort by most recent matches first.
select * from matchdata;
SELECT 
    match_description,
    team1_name,
    team2_name,
    venue_name,
    venue_city,
    match_date
FROM matchdata
WHERE match_date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
ORDER BY match_date DESC;

-- 3 List the top 10 highest run scorers in ODI cricket. Show player name, total runs scored, batting average, and number of centuries. Display the highest run scorer first.
SELECT 
    player_name,
    total_runs,
    batting_avg,
    centuries
FROM batting_bowling_stats
WHERE format = 'ODI'
ORDER BY total_runs DESC
LIMIT 10;

-- 4  Display all cricket venues that have a seating capacity of more than 50,000 spectators. Show venue name, city, country, and capacity. Order by largest capacity first.
SELECT 
    venue_name,
    city,
    country,
    capacity
FROM venues
WHERE capacity > 50000
ORDER BY capacity DESC;

-- 5 Calculate how many matches each team has won. Show team name and total number of wins. Display teams with most wins first.
SELECT 
    winner AS team_name,
    COUNT(*) AS total_wins
FROM matches_results
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY total_wins DESC;

-- 6  Count how many players belong to each playing role (like Batsman, Bowler, All-rounder, Wicket-keeper). Show the role and count of players for each role.
SELECT 
    playing_role,
    COUNT(*) AS player_count
FROM players
GROUP BY playing_role
ORDER BY player_count DESC;

-- 7 Find the highest individual batting score achieved in each cricket format (Test, ODI, T20I). Display the format and the highest score for that format.
SELECT 
    format,
    MAX( highest_score) AS highest_score
FROM player_stats
GROUP BY format;

-- 8 Show all cricket series that started in the year 2024. Include series name, host country, match type, start date, and total number of matches planned.
SELECT 
    series_name,
    host_country,
    match_type,
    start_date,
    total_matches
FROM series
WHERE YEAR(start_date) = 2024
ORDER BY start_date;

-- 9 Find all-rounder players who have scored more than 1000 runs AND taken more than 50 wickets in their career. Display player name, total runs, total wickets, and the cricket format.
SELECT 
    player_id,
    format,
    runs,
    wickets
FROM player_stats
WHERE runs > 1000
  AND wickets > 50;
  
-- 10 Get details of the last 20 completed matches. Show match description, both team names, winning team, victory margin, victory type (runs/wickets), and venue name. Display most recent matches first.
SELECT 
    match_id,
    team1_name,
    team2_name,
    winner,
    venue_name,
    match_date
FROM matches_results
WHERE winner IS NOT NULL
ORDER BY match_date DESC
LIMIT 20;
 
-- 11 Compare each player's performance across different cricket formats. For players who have played at least 2 different formats, show their total runs in Test cricket, ODI cricket, and T20I cricket, along with their overall batting average across all formats
SELECT 
    player_name,
    SUM(CASE WHEN format = 'Test' THEN total_runs ELSE 0 END) AS test_runs,
    SUM(CASE WHEN format = 'ODI' THEN total_runs ELSE 0 END) AS odi_runs,
    SUM(CASE WHEN format = 'T20I' THEN total_runs ELSE 0 END) AS t20_runs,
    ROUND(AVG(batting_avg), 2) AS overall_batting_avg
FROM batting_bowling_stats
GROUP BY player_name
HAVING COUNT(DISTINCT format) >= 2;

-- 12 Identify batting partnerships where two consecutive batsmen (batting positions next to each other) scored a combined total of 100 or more runs in the same innings. Show both player names, their combined partnership runs, and which innings it occurred in.
SELECT 
    player1,
    player2,
    innings,
	partnership_runs
FROM partnerships
WHERE partnership_runs  >= 100
ORDER BY partnership_runs DESC;

-- 13 Examine bowling performance at different venues. For bowlers who have played at least 3 matches at the same venue, calculate their average economy rate, total wickets taken, and number of matches played at each venue. Focus on bowlers who bowled at least 4 overs in each match.
SELECT 
    player_name,
    venue_name,
    COUNT(player_id) AS matches_played,
	total_wickets
FROM bowling_stats
WHERE overs_bowled >= 4
GROUP BY player_name, venue_name
HAVING COUNT(match_id) >= 3
ORDER BY total_wickets DESC;

-- 14 Show the last 10 completed matches (most recent first).
SELECT 
    match_description,
    team1_name,
    team2_name,
    winner,
    venue_name,
    match_date
FROM matches_results
ORDER BY STR_TO_DATE(match_date, '%Y-%m-%d') DESC
LIMIT 10;

-- 15 Find all matches won by each team (win count).
SELECT 
    winner,
    COUNT(*) AS total_wins
FROM matches_results
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY total_wins DESC;

