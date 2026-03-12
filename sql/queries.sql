-- Wind project SQL examples (SQLite-style)

SELECT COUNT(*) AS n_rows FROM wind;

SELECT
  AVG(wind_generation_mw) AS mean_mw,
  MIN(wind_generation_mw) AS min_mw,
  MAX(wind_generation_mw) AS max_mw
FROM wind;

SELECT DATE(timestamp) AS day, AVG(wind_generation_mw) AS avg_mw
FROM wind
GROUP BY day
ORDER BY day;

SELECT timestamp, wind_generation_mw
FROM wind
ORDER BY wind_generation_mw DESC
LIMIT 10;

SELECT timestamp, wind_generation_mw
FROM wind
ORDER BY wind_generation_mw ASC
LIMIT 10;