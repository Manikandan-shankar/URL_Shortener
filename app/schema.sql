CREATE DATABASE IF NOT EXISTS url_shortner;

USE url_shortner;

CREATE TABLE IF NOT EXISTS urls (
    id INT AUTO_INCREMENT PRIMARY KEY,
    original_url TEXT NOT NULL,
    short_url VARCHAR(20) NOT NULL UNIQUE,
    click_count INT DEFAULT 0
);