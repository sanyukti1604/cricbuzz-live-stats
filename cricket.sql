CREATE DATABASE cricket_db;
use  cricket_db;

CREATE TABLE live_matches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    series_name VARCHAR(255),
    match_title VARCHAR(255),
    status VARCHAR(50),
    team1 VARCHAR(100),
    team2 VARCHAR(100),
    team1_score VARCHAR(50),
    team2_score VARCHAR(50),
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

SELECT * FROM live_matches ;

SELECT COUNT(*) FROM live_matches;


