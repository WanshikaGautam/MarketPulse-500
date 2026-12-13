-- ==========================================
-- MARKETPULSE 500
-- SQL ANALYTICS
-- ==========================================

-- 1. TOP 10 GAINING STOCKS


SELECT
    company_name,
    symbol,
    industry,
    last_traded_price,
    change,
    change_pct
FROM stocks
WHERE change_pct IS NOT NULL
ORDER BY change_pct DESC
LIMIT 10;

-- ==========================================
-- 2. TOP 10 LOSING STOCKS
-- ==========================================

SELECT
    company_name,
    symbol,
    industry,
    last_traded_price,
    change,
    change_pct
FROM stocks
WHERE change_pct IS NOT NULL
ORDER BY change_pct ASC
LIMIT 10;

-- ==========================================
-- 3. INDUSTRY-WISE STOCK DISTRIBUTION
-- ==========================================

SELECT
    industry,
    COUNT(*) AS total_stocks
FROM stocks
GROUP BY industry
ORDER BY total_stocks DESC;

-- ==========================================
-- 4. INDUSTRY-WISE PRICE ANALYSIS
-- ==========================================

SELECT
    industry,
    COUNT(*) AS total_stocks,
    ROUND(AVG(last_traded_price), 2) AS avg_stock_price,
    ROUND(MIN(last_traded_price), 2) AS min_stock_price,
    ROUND(MAX(last_traded_price), 2) AS max_stock_price,
    ROUND(AVG(change_pct), 2) AS avg_change_pct
FROM stocks
GROUP BY industry
ORDER BY avg_change_pct DESC;

-- ==========================================
-- 5. TOP 10 STOCKS BY INTRADAY RANGE
-- ==========================================

SELECT
    company_name,
    symbol,
    industry,
    low,
    high,
    daily_range,
    intraday_range_pct
FROM stocks
WHERE intraday_range_pct IS NOT NULL
ORDER BY intraday_range_pct DESC
LIMIT 10;

-- ==========================================
-- 6. MULTI-CONDITION STOCK SCREENER
-- ==========================================

SELECT
    company_name,
    symbol,
    industry,
    last_traded_price,
    change_pct,
    intraday_range_pct
FROM stocks
WHERE change_pct > 2
  AND intraday_range_pct < 4
  AND last_traded_price > 100
ORDER BY change_pct DESC;


-- ==========================================
-- 7. INDUSTRY PERFORMANCE RANKING
-- ==========================================

WITH industry_performance AS (

    SELECT
        industry,
        COUNT(change_pct) AS stocks_with_change,
        ROUND(AVG(change_pct), 2) AS avg_change_pct

    FROM stocks

    GROUP BY industry
)

SELECT
    industry,
    stocks_with_change,
    avg_change_pct,

    RANK() OVER (
        ORDER BY avg_change_pct DESC
    ) AS performance_rank

FROM industry_performance

ORDER BY performance_rank;
