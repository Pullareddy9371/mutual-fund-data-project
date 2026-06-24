import requests
import pandas as pd

scheme_codes = [
125497,
119551,
120503,
118632,
119092,
120841
]

all_rows = []

for code in scheme_codes:

    print(f"Fetching {code}")

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        nav_data = data.get("data", [])

        for row in nav_data:
            row["scheme_code"] = code

        all_rows.extend(nav_data)

print("Creating CSV...")

df = pd.DataFrame(all_rows)

df.to_csv(
    "data/raw/nav_history_api.csv",
    index=False
)

print("Done")
print(df.head())
print("Saved")
