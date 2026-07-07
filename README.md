# 📊 BlueStock Mutual Fund Analytics Capstone Project

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-green?logo=sqlite)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-orange?logo=pandas)
![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

## 📌 Project Overview

This project is an end-to-end Mutual Fund Analytics solution developed as part of the BlueStock Data Analyst Internship.

It includes:

- ETL Pipeline
- Data Cleaning
- SQLite Database
- Exploratory Data Analysis (EDA)
- Performance Analytics
- Advanced Analytics
- Power BI Dashboard
- Business Insights

## 🛠 Technologies Used

- Python
- Pandas
- SQLite
- Jupyter Notebook
- Power BI
- Git & GitHub
- VS Code

## 📊 Dashboard

The interactive Power BI dashboard has also been exported as **Dashboard.pdf** for easy viewing and sharing without requiring Power BI Desktop.

Dashboard includes:

- Fund Performance
- NAV Trend
- AUM Analysis
- SIP Analysis
- Portfolio Holdings
- Risk Metrics
- Mutual Fund Recommendations

## 📁 Project Structure

```text
mutual-fund-data-project/
│
├── config/
├── dashboard/
├── data/
├── logs/
├── notebooks/
├── reports/
├── scripts/
├── sql/
├── README.md
├── requirements.txt
└── run.py
```

## 🚀 Features

- Automated ETL Pipeline
- Data Validation
- SQLite Database Integration
- Interactive Power BI Dashboard
- Performance Analytics
- Risk Analysis
- Mutual Fund Recommendation System
- Portfolio Concentration Analysis (HHI)

## 📊 Outputs

- Cleaned CSV Files
- SQLite Database
- EDA Charts
- Rolling Sharpe Ratio
- Fund Recommendations
- HHI Report
- Power BI Dashboard

## 👨‍💻 Author

**Pulla Reddy Onteddu**

BlueStock Data Analyst Intern

GitHub: https://github.com/PullaReddy_9371

LinkedIn: https://www.linkedin.com/in/ONTEDDU PULLAREDDY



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


# Day 5 – Power BI Dashboard Development

## Objective
Built an interactive Power BI dashboard for Mutual Fund Industry Analysis.

## Tasks Completed
- Created a 4-page Power BI dashboard.
- Designed an Industry Overview page with KPI cards.
- Added Fund House Analysis dashboard.
- Built Investor Analytics dashboard.
- Created SIP & Market Trends dashboard.
- Added interactive slicers for Year, Category, Fund House, State, Age Group, and City Tier.
- Created Line, Bar, Area, Donut, and Clustered Bar charts.
- Applied filters and Top-N analysis.
- Exported the dashboard as PDF.
- Saved the final Power BI report (.pbix).

## Deliverables
- bluestock_mf_dashboard.pbix
- dashboard.pdf


# Day 6 – Advanced Mutual Fund Analytics

## Objective
Performed advanced financial analytics using Python, Pandas, NumPy, and Matplotlib.

## Tasks Completed

### 1. Historical VaR & CVaR
- Calculated 95% Historical Value at Risk (VaR).
- Calculated Conditional Value at Risk (CVaR).
- Generated report for all mutual fund schemes.
- Exported:
  - reports/var_cvar_report.csv

### 2. Rolling 90-Day Sharpe Ratio
- Calculated rolling mean and rolling standard deviation.
- Computed annualized Sharpe Ratio.
- Generated Rolling Sharpe Ratio chart.
- Exported:
  - reports/rolling_sharpe_chart.png

### 3. Investor Cohort Analysis
- Grouped investors by first transaction year.
- Calculated:
  - Average SIP Amount
  - Total Investment
  - Investor Count
- Exported:
  - reports/investor_cohort_analysis.csv

### 4. SIP Continuity Analysis
- Calculated average gap between SIP transactions.
- Identified investors with gaps greater than 35 days.
- Flagged "At-Risk" investors.
- Exported:
  - reports/sip_continuity_report.csv

### 5. Mutual Fund Recommendation System
- Built a simple recommendation engine.
- Recommended Top 3 funds based on:
  - Risk Grade
  - Sharpe Ratio
- Exported:
  - reports/fund_recommendations.csv

### 6. Portfolio Concentration Analysis
- Calculated Herfindahl-Hirschman Index (HHI).
- Classified portfolios as:
  - Highly Diversified
  - Moderately Concentrated
  - Highly Concentrated
- Exported:
  - reports/hhi_report.csv

### 7. Advanced Insights
Documented insights including:
- Highest VaR funds.
- Best Sharpe Ratio funds.
- Investor cohort trends.
- SIP continuity observations.
- Portfolio concentration analysis.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## Deliverables
- notebooks/Advanced_Analytics.ipynb
- reports/var_cvar_report.csv
- reports/rolling_sharpe_chart.png
- reports/investor_cohort_analysis.csv
- reports/sip_continuity_report.csv
- reports/fund_recommendations.csv
- reports/hhi_report.csv