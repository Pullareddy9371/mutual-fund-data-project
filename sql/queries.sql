-- Top 5 Funds by NAV
SELECT * FROM nav_history
ORDER BY nav DESC
LIMIT 5;

-- Average NAV
SELECT AVG(nav) AS average_nav
FROM nav_history;

-- Total Transactions
SELECT COUNT(*) AS total_transactions
FROM investor_transactions;

-- Funds with NAV > 100
SELECT *
FROM nav_history
WHERE nav > 100;

-- Total Schemes
SELECT COUNT(DISTINCT scheme_code)
FROM fund_master;