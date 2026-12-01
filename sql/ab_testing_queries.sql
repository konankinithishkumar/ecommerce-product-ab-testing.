-- The queries below assume the CSV has been loaded into a table called ab_data.

-- 1. Check assignment/page mismatches.
SELECT `group`, landing_page, COUNT(*) AS users
FROM ab_data
GROUP BY `group`, landing_page
ORDER BY `group`, landing_page;

-- 2. Count valid experiment users.
SELECT COUNT(DISTINCT user_id) AS users
FROM ab_data
WHERE (`group` = 'control' AND landing_page = 'old_page')
   OR (`group` = 'treatment' AND landing_page = 'new_page');

-- 3. Conversion rate by group.
SELECT
    `group`,
    COUNT(DISTINCT user_id) AS users,
    SUM(converted) AS conversions,
    ROUND(AVG(converted) * 100, 3) AS conversion_rate_pct
FROM ab_data
WHERE (`group` = 'control' AND landing_page = 'old_page')
   OR (`group` = 'treatment' AND landing_page = 'new_page')
GROUP BY `group`;

-- 4. Daily conversion rate.
SELECT
    DATE(timestamp) AS experiment_date,
    `group`,
    COUNT(DISTINCT user_id) AS users,
    SUM(converted) AS conversions,
    ROUND(AVG(converted) * 100, 3) AS conversion_rate_pct
FROM ab_data
WHERE (`group` = 'control' AND landing_page = 'old_page')
   OR (`group` = 'treatment' AND landing_page = 'new_page')
GROUP BY DATE(timestamp), `group`
ORDER BY experiment_date, `group`;
