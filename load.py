# load.py
# This script loads the transformed data into a SQLite database.

import pandas as pd
import sqlite3
import os

# Define the path for the transformed data and the database
TRANSFORMED_CSV_PATH = 'transformed_data/user_todos_transformed.csv'
DB_PATH = 'analytics.db'
TABLE_NAME = 'user_todos'

def load_data_to_db():
    """
    Loads the transformed CSV data into a table in a SQLite database.
    """
    # Check if the transformed data file exists
    if not os.path.exists(TRANSFORMED_CSV_PATH):
        print(f"Error: Transformed file not found at {TRANSFORMED_CSV_PATH}")
        print("Please run transform.py first.")
        return

    print(f"Loading data from {TRANSFORMED_CSV_PATH} into database...")
    df = pd.read_csv(TRANSFORMED_CSV_PATH)

    # Connect to the SQLite database.
    # This will create the database file if it doesn't exist.
    conn = sqlite3.connect(DB_PATH)
    
    # Load the DataFrame into a SQL table.
    # if_exists='replace' will drop the table first if it already exists,
    # which is useful for re-running the script.
    df.to_sql(TABLE_NAME, conn, if_exists='replace', index=False)
    
    print(f"Data successfully loaded into table '{TABLE_NAME}' in database '{DB_PATH}'")

    # --- Verification Step ---
    # It's good practice to verify the load was successful.
    print("\n--- Verifying the data load ---")
    try:
        cursor = conn.cursor()
        
        # 1. Verify the row count
        cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        count = cursor.fetchone()[0]
        print(f"Total rows in '{TABLE_NAME}': {count}. (Expected: {len(df)})")
        
        # 2. Print a sample of the data from the database
        print("\nSample of 5 records from the database:")
        cursor.execute(f"SELECT * FROM {TABLE_NAME} LIMIT 5")
        for row in cursor.fetchall():
            print(row)
            
    except sqlite3.Error as e:
        print(f"Database error during verification: {e}")
    finally:
        # Always close the connection
        conn.close()

if __name__ == "__main__":
    print("--- Starting Loading Process ---")
    load_data_to_db()
    print("--- Loading Process Finished ---")
