import sqlite3
import pandas as pd
from pathlib import Path

# Database Path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "database" / "bluestock_mf.db"

conn = sqlite3.connect(DB_PATH)

print("=" * 60)
print("COMPUTING FUND METRICS")
print("=" * 60)

query = """
SELECT
    scheme_name,
    fund_house,
    category,
    return_1yr_pct,
    return_3yr_pct,
    return_5yr_pct,
    sharpe_ratio,
    alpha,
    beta,
    expense_ratio_pct,
    aum_crore
FROM scheme_performance
"""

df = pd.read_sql(query, conn)

print(df.head())

print("\nSummary Statistics\n")
numeric_df = df.select_dtypes(include=["number"])
print(numeric_df.describe())

output = BASE_DIR / "reports" / "fund_metrics_summary.csv"
numeric_df.describe().to_csv(output)

print(f"\nMetrics saved to:\n{output}")

conn.close()