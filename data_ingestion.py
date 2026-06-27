import pandas as pd
from pathlib import Path
import sys


def process_csv(path: Path) -> None:
    print("\n===================")
    # custom display name mapping for specific files
    display_map = {"nav_history_api.csv": "01_fund_master.py"}
    display_name = display_map.get(path.name, path.name)
    
    # output filename mapping
    output_map = {"nav_history_api.csv": "01_fund_master.csv"}
    output_filename = output_map.get(path.name, path.name)
    
    print("Reading:", display_name)
    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        print("Warning: file is empty:", path)
        return
    except pd.errors.ParserError as e:
        print("ParserError while reading", path, "->", e)
        return
    except Exception as e:
        print("Error reading", path, "->", e)
        return

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    cols = list(df.columns)
    print(cols)

    print("\nIndex:")
    try:
        idx_len = len(df.index)
        if idx_len <= 100:
            print(list(df.index))
        else:
            print("Length:", idx_len)
            print("Dtype:", df.index.dtype)
            print("Sample (first 20):", df.index[:20].tolist())
    except Exception:
        print(repr(df.index))

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nTotal Rows and Columns:")
    print(df.shape)

    print("\nSummary Statistics:")
    print(df.describe(include="all"))
    
    output_folder = Path("data/processed")

    output_folder.mkdir(
    exist_ok=True
)

    output_file = output_folder / (
    "cleaned_" + output_filename
)

    df.to_csv(
    output_file,
    index=False
)

    print("\nSaved:")
    print(output_file)

def main() -> int:
    print("MAIN IS RUNNING")
    base = Path(__file__).parent
    folder = base.joinpath("data", "raw")

    if not folder.exists():
        print(f"Data folder not found: {folder}")
        return 1

    files = sorted(folder.glob("*.csv"))

    if not files:
        print(f"No CSV files found in {folder}")
        return 0

    for file in files:
        print("Processing:", file)
        process_csv(file)

    return 0


if __name__ == "__main__":
    sys.exit(main())
    