CREATE TABLE dim_fund (
    scheme_code INTEGER PRIMARY KEY,
    fund_house TEXT,
    category TEXT,
    sub_category TEXT,
    risk_grade TEXT
);

CREATE TABLE fact_nav (
    nav_id INTEGER PRIMARY KEY,
    scheme_code INTEGER,
    date DATE,
    nav REAL,
    FOREIGN KEY (scheme_code) REFERENCES dim_fund(scheme_code)
);