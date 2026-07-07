import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "database" / "bluestock_mf.db"

conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    scheme_name,
    fund_house,
    category,
    return_3yr_pct,
    sharpe_ratio,
    expense_ratio_pct,
    morningstar_rating,
    risk_grade
FROM scheme_performance
"""

funds = pd.read_sql(query, conn)

recommendations = funds[
    (funds["sharpe_ratio"] > 1.0) &
    (funds["morningstar_rating"] >= 4)
].sort_values(
    by="return_3yr_pct",
    ascending=False
)

print("=" * 60)
print("TOP RECOMMENDED FUNDS")
print("=" * 60)

print(recommendations.head(10))

output = BASE_DIR / "reports" / "recommended_funds.csv"
recommendations.to_csv(output, index=False)

print(f"\nRecommendations saved to:\n{output}")

conn.close()