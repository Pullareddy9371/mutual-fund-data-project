-- ===============================
-- Mutual Fund Database Schema
-- ===============================

CREATE TABLE IF NOT EXISTS fund_master (
    fund_id INTEGER,
    fund_name TEXT,
    category TEXT,
    fund_house TEXT
);

CREATE TABLE IF NOT EXISTS nav_history (
    fund_id INTEGER,
    nav_date DATE,
    nav_value REAL
);

CREATE TABLE IF NOT EXISTS aum_by_fund_house (
    fund_house TEXT,
    aum REAL
);

CREATE TABLE IF NOT EXISTS monthly_sip_inflow (
    month TEXT,
    sip_amount REAL
);

CREATE TABLE IF NOT EXISTS category_inflow (
    category TEXT,
    inflow REAL
);

CREATE TABLE IF NOT EXISTS industry_folio_count (
    industry TEXT,
    folio_count INTEGER
);

CREATE TABLE IF NOT EXISTS scheme_performance (
    scheme_name TEXT,
    returns_1y REAL,
    returns_3y REAL,
    returns_5y REAL
);

CREATE TABLE IF NOT EXISTS investor_transactions (
    transaction_id INTEGER,
    investor_name TEXT,
    amount REAL,
    transaction_date DATE
);

CREATE TABLE IF NOT EXISTS portfolio_holdings (
    fund_name TEXT,
    company_name TEXT,
    weight REAL
);

CREATE TABLE IF NOT EXISTS benchmark_indices (
    benchmark_name TEXT,
    index_value REAL,
    benchmark_date DATE
);

CREATE TABLE IF NOT EXISTS nav_history_api (
    nav_date DATE,
    nav_value REAL
);