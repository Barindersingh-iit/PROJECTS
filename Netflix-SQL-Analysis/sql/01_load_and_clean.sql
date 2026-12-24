-- Load titles.csv and clean it. Run from the project folder.
DROP VIEW IF EXISTS title_genres;
DROP TABLE IF EXISTS titles;
DROP TABLE IF EXISTS titles_raw;

CREATE TABLE titles_raw (
    id text, title text, type text, description text, release_year int,
    age_certification text, runtime int, genres text, production_countries text,
    seasons numeric, imdb_id text, imdb_score numeric, imdb_votes numeric,
    tmdb_popularity numeric, tmdb_score numeric
);

\copy titles_raw FROM 'data/titles.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

-- Empty values become NULL (certification: 'Not rated') and runtime 0 means unknown
CREATE TABLE titles AS
SELECT id,
       TRIM(title)                                      AS title,
       type,
       release_year,
       (release_year / 10) * 10                         AS decade,
       COALESCE(NULLIF(age_certification, ''), 'Not rated') AS age_certification,
       NULLIF(runtime, 0)                               AS runtime,
       genres,
       seasons::int                                     AS seasons,
       imdb_score,
       imdb_votes::bigint                               AS imdb_votes
FROM titles_raw;

ALTER TABLE titles ADD PRIMARY KEY (id);

-- genres is stored as text such as ['drama', 'crime']: make one row per genre
CREATE VIEW title_genres AS
SELECT t.id, t.type, t.imdb_score, g.genre
FROM titles t
CROSS JOIN LATERAL regexp_split_to_table(
    regexp_replace(t.genres, '[\[\]'' ]', '', 'g'), ',') AS g(genre)
WHERE g.genre <> '';
