# Mutual Fund Data Dictionary

## Fund Master

| Column | Data Type | Description |
|----------|----------|----------|
| scheme_code | INTEGER | Unique scheme identifier |
| fund_house | TEXT | Fund company name |
| category | TEXT | Fund category |
| sub_category | TEXT | Fund sub category |
| risk_grade | TEXT | Risk level |

## NAV History

| Column | Data Type | Description |
|----------|----------|----------|
| date | DATE | NAV date |
| nav | REAL | Net Asset Value |
| scheme_code | INTEGER | Fund identifier |