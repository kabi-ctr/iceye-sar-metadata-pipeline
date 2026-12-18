from extract import extract_scenes
from transform import get_cleaned_data
from load import load_to_database
import subprocess
import sys

def run_pipeline():
    print("\n========PIPELINE STARTED ========\n")

    print("STEP 1: Extracting data...")
    extract_scenes(limit=5)

    print("\nSTEP 2: Transforming data...")
    cleaned_data = get_cleaned_data()

    print("\nSTEP 3: Loading data...")
    load_to_database(cleaned_data)
    print("\nSTEP 4: Running dbt models...")

    subprocess.run(
        ["dbt", "run"],
        cwd="iceye_dbt",
        check=True
    )

    print("\nSTEP 5: Running dbt tests...")

    subprocess.run(
        ["dbt", "test"],
        cwd="iceye_dbt",
        check=True
    )

    print("\n=======PIPELINE COMPLETED=======\n")


if __name__ == "__main__":
    run_pipeline()
