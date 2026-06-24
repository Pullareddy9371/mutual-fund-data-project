import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

engine = create_engine("sqlite:///bluestock_mf.db")

processed_folder = Path("data/processed")

for file in processed_folder.glob("*.csv"):
    table_name = file.stem.replace("cleaned_", "")

    df = pd.read_csv(file)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"Loaded {table_name}")

print("All tables loaded successfully!")