-- ===============================
-- Basic Queries
-- ===============================

SELECT * FROM fund_master LIMIT 10;

SELECT * FROM nav_history LIMIT 10;

SELECT * FROM scheme_performance LIMIT 10;

SELECT * FROM benchmark_indices LIMIT 10;

-- ===============================
-- Count Records
-- ===============================

SELECT COUNT(*) AS total_funds
FROM fund_master;

SELECT COUNT(*) AS total_nav_records
FROM nav_history;

SELECT COUNT(*) AS total_transactions
FROM investor_transactions;

-- ===============================
-- Average NAV
-- ===============================

SELECT AVG(nav_value) AS average_nav
FROM nav_history;

-- ===============================
-- Highest AUM
-- ===============================

SELECT *
FROM aum_by_fund_house
ORDER BY aum DESC
LIMIT 10;

-- ===============================
-- Top Performing Schemes
-- ===============================

SELECT *
FROM scheme_performance
ORDER BY returns_5y DESC
LIMIT 10;

-- ===============================
-- Portfolio Holdings
-- ===============================

SELECT *
FROM portfolio_holdings
ORDER BY weight DESC
LIMIT 10;

-- ===============================
-- Category Wise Inflow
-- ===============================

SELECT *
FROM category_inflow
ORDER BY inflow DESC;

-- ===============================
-- Monthly SIP Trend
-- ===============================

SELECT *
FROM monthly_sip_inflow
ORDER BY month;

-- ===============================
-- Benchmark Data
-- ===============================

SELECT *
FROM benchmark_indices;