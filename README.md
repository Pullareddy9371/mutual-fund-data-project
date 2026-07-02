# Mutual Fund Data Project

## Day 1 Completed

### Completed Tasks
- Created folder structure
- Installed required libraries
- Loaded CSV files
- Performed data ingestion
- Checked missing values
- Checked duplicate rows
- Generated summary statistics
- Saved cleaned dataset

## output Files
- data/raw/01_fund_master.csv
- data/raw/nav_history_api.csv
- data/processed/cleaned_01_fund_master.csv


# Work completed up to Day 2:

* ✅ Cleaned all datasets
* ✅ Saved cleaned CSV files
* ✅ Handled missing values,duplicates and inconsistent data
* ✅ Standarized data formats and validated data quality
* ✅ Created SQlite database(mutual_fund.db)
* ✅ loaded all cleaned tables into SQLite
* ✅ Verified tables using SQL queries

# Output Files (Day 2)
data/
└── cleaned/
    ├── fund_master.csv
    ├── nav_history.csv
    ├── scheme_performance.csv
    ├── holdings.csv
    ├── investor_transactions.csv
    ├── category_inflow.csv
    ├── sip_trends.csv
    ├── benchmark_indices.csv
    └── risk_metrics.csv

database/
└── mutual_fund.db



## Day 3 work :
* ✅ Performed Exploratory Data Analysis (EDA) on mutual fund datasets
* ✅ Analyzed NAV trends and scheme performance
* ✅ Visualized category-wise inflows and SIP trends
* ✅ Explored investor transaction patterns
* ✅ Analyzed benchmark index performance
* ✅ Created correlation analysis and multiple interactive visualizations
* ✅ Generated reports to support data-driven insights



## Output files:
Day 3 Outputs

* ✅ EDA_Analysis.ipynb
* ✅ nav_trend_analysis.png
* ✅ scheme_performance.png
* ✅ holdings_top10.png
* ✅ category_inflow.png
* ✅ sip_trend.png
* ✅ benchmark_performance.png
* ✅ investor_transactions.png
* ✅ correlation_matrix.png
* ✅ aum_growth_chart.png



reports/
│
├── nav_trend_analysis.png
├── scheme_performance.png
├── holdings_top10.png
├── category_inflow.png
├── sip_trend.png
├── benchmark_performance.png
├── investor_transactions.png
├── correlation_matrix.png
└── aum_growth_chart.png

database/
│
└── mutual_fund.db

notebooks/
│
└── EDA_Analysis.ipynb

## So, the main deliverables for Day 3 are:

* ✅ mutual_fund.db (SQLite database)
* ✅ EDA_Analysis.ipynb
* ✅ 9 visualization images in the reports folder


## DAY 4 work :
* ✅ Calculated Daily Returns and 3-Year CAGR
* ✅ Computed Sharpe Ratio, Alpha & Beta, and Maximum Drawdown
* ✅ Built a Fund Scorecard for performance ranking
* ✅ Compared the Top 5 mutual funds with NIFTY50 and NIFTY100
* ✅ Calculated Tracking Error to evaluate benchmark performance
* ✅ Generated analytical reports, charts, and CSV outputs
* ✅ Managed project updates using Git and GitHub

## Output Files

1. benchmark_comparison.png
    * Comparison chart of the Top 5 Mutual Funds vs NIFTY50 & NIFTY100.
2. fund_scorecard.csv
    * Fund ranking based on metrics such as CAGR, Sharpe Ratio, Alpha, Expense Ratio, and Maximum Drawdown.
3. alpha_beta.csv
    * Calculated Alpha and Beta values for each mutual fund.
4. tracking_error.csv
    * Tracking Error values showing how closely the top funds follow the benchmark.

## Day 4 Deliverables

* ✅ Performance_Analytics.ipynb
* ✅ benchmark_comparison.png
* ✅ fund_scorecard.csv
* ✅ alpha_beta.csv
* ✅ tracking_error.csv