SET @row_index := 0;

SELECT ROUND(AVG(t.LAT_N), 4) AS Median_LAT_N
FROM (
    SELECT LAT_N
    FROM (
        SELECT LAT_N, @row_index := @row_index + 1 AS rn
        FROM STATION
        ORDER BY LAT_N
    ) AS sorted,
    (SELECT COUNT(*) AS total_rows FROM STATION) AS counts
    WHERE rn IN (FLOOR((total_rows + 1) / 2), CEIL((total_rows + 1) / 2))
) AS t;
