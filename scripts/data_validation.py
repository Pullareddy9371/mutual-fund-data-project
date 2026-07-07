import pandas as pd

def validate_data(df, filename):
    """
    Validate dataset before processing.
    """

    print("=" * 60)
    print(f"Validating: {filename}")
    print("=" * 60)

    # Dataset Shape
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    # Missing Values
    missing = df.isnull().sum().sum()
    print(f"Missing Values : {missing}")

    # Duplicate Rows
    duplicates = df.duplicated().sum()
    print(f"Duplicate Rows : {duplicates}")

    # Data Types
    print("\nColumn Data Types:")
    print(df.dtypes)

    # Empty Dataset Check
    if df.empty:
        raise ValueError(f"{filename} is empty!")

    print(f"\n{filename} validation completed successfully.\n")