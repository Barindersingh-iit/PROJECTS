-- 1. Movies vs TV shows
SELECT type, COUNT(*) AS titles,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS percent,
       ROUND(AVG(imdb_score), 2) AS avg_imdb_score
FROM titles
GROUP BY type
ORDER BY titles DESC;

-- 2. Top 10 titles by IMDb score (at least 10,000 votes)
SELECT title, type, release_year, imdb_score, imdb_votes
FROM titles
WHERE imdb_votes >= 10000
ORDER BY imdb_score DESC, imdb_votes DESC, title
LIMIT 10;

-- 3. Bottom 10 titles by IMDb score (at least 10,000 votes)
SELECT title, type, release_year, imdb_score, imdb_votes
FROM titles
WHERE imdb_votes >= 10000 AND imdb_score IS NOT NULL
ORDER BY imdb_score, imdb_votes DESC, title
LIMIT 10;

-- 4. IMDb score distribution
SELECT FLOOR(imdb_score) AS score_band, COUNT(*) AS titles
FROM titles
WHERE imdb_score IS NOT NULL
GROUP BY score_band
ORDER BY score_band;

-- 5. Titles and average score by release decade
SELECT decade, COUNT(*) AS titles,
       COUNT(*) FILTER (WHERE type = 'MOVIE') AS movies,
       COUNT(*) FILTER (WHERE type = 'SHOW')  AS shows,
       ROUND(AVG(imdb_score), 2) AS avg_imdb_score
FROM titles
GROUP BY decade
ORDER BY decade;

-- 6. Age certification and average score
SELECT type, age_certification, COUNT(*) AS titles,
       ROUND(AVG(imdb_score), 2) AS avg_imdb_score
FROM titles
GROUP BY type, age_certification
ORDER BY type, titles DESC;

-- 7. Genre popularity
SELECT genre, COUNT(*) AS titles,
       ROUND(AVG(imdb_score), 2) AS avg_imdb_score
FROM title_genres
GROUP BY genre
ORDER BY titles DESC, genre;

-- 8. Highest rated title in each decade (at least 10,000 votes)
WITH ranked AS (
    SELECT decade, title, type, imdb_score,
           ROW_NUMBER() OVER (PARTITION BY decade
                              ORDER BY imdb_score DESC, imdb_votes DESC) AS position
    FROM titles
    WHERE imdb_votes >= 10000 AND imdb_score IS NOT NULL
)
SELECT decade, title, type, imdb_score
FROM ranked
WHERE position = 1
ORDER BY decade;
