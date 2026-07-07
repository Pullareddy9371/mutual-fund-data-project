"""
Bonus 5 - Automatic ETL Execution
Author: Pulla Reddy
Project: BlueStock Mutual Fund Analytics
"""

from scripts.etl_pipeline import process_files

print("=" * 60)
print("BlueStock Mutual Fund Analytics")
print("Automatic ETL Execution Started")
print("=" * 60)

try:
    process_files()

    print("\n" + "=" * 60)
    print("ETL Pipeline Completed Successfully!")
    print("Database Updated Successfully!")
    print("=" * 60)

except Exception as e:
    print("\nETL Pipeline Failed!")
    print("Error:", e)