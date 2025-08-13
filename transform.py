# transform.py
# This script transforms the raw user and todo data into a clean, merged dataset.

import pandas as pd
import os

# Define the paths for input (raw) and output (transformed) data
RAW_DATA_DIR = 'raw_data'
TRANSFORMED_DATA_DIR = 'transformed_data'

# Define the file paths for the raw data
USERS_FILE = os.path.join(RAW_DATA_DIR, 'users.json')
TODOS_FILE = os.path.join(RAW_DATA_DIR, 'todos.json')

def transform_data():
    """
    Loads the raw data, performs transformations, and saves the result.
    """
    print("Loading raw data...")
    # Load the JSON files into pandas DataFrames
    # A DataFrame is like a spreadsheet or a SQL table in memory.
    try:
        users_df = pd.read_json(USERS_FILE)
        todos_df = pd.read_json(TODOS_FILE)
    except FileNotFoundError as e:
        print(f"Error: Raw data file not found. Please run extract.py first. Details: {e}")
        return

    print("Transforming data...")
    # --- Transformation Step 1: Clean and select user columns ---
    # We only need a few columns from the users data.
    users_df = users_df[['id', 'name', 'username', 'email']]
    # Renaming 'id' to 'user_id' makes the join more explicit.
    users_df = users_df.rename(columns={'id': 'user_id'})

    # --- Transformation Step 2: Clean and select todo columns ---
    todos_df = todos_df[['userId', 'id', 'title', 'completed']]
    todos_df = todos_df.rename(columns={'userId': 'user_id', 'id': 'todo_id'})

    # --- Transformation Step 3: Merge the two DataFrames ---
    # This is like a LEFT JOIN in SQL. We add user details to each todo item.
    df_merged = pd.merge(todos_df, users_df, on='user_id', how='left')

    # --- Transformation Step 4: Create a more descriptive status column ---
    # Mapping a boolean (True/False) to a string ('Complete'/'Incomplete') is more readable.
    df_merged['status'] = df_merged['completed'].apply(lambda x: 'Complete' if x else 'Incomplete')

    # --- Transformation Step 5: Final column selection and reordering ---
    # We drop the original 'completed' column and arrange the others for clarity.
    df_final = df_merged[['todo_id', 'title', 'status', 'user_id', 'name', 'username', 'email']]

    # --- Save the transformed data ---
    # Create the output directory if it doesn't exist
    os.makedirs(TRANSFORMED_DATA_DIR, exist_ok=True)
    output_path = os.path.join(TRANSFORMED_DATA_DIR, 'user_todos_transformed.csv')
    
    # Save the final DataFrame to a CSV file.
    # index=False prevents pandas from writing row indices into the file.
    df_final.to_csv(output_path, index=False)
    
    print(f"Transformation complete. Clean data saved to {output_path}")

if __name__ == "__main__":
    print("--- Starting Transformation Process ---")
    transform_data()
    print("--- Transformation Process Finished ---")
