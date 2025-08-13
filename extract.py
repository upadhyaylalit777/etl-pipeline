# extract.py
# This script extracts user and todo data from the JSONPlaceholder API.

import requests
import json
import os

# Define the API endpoints for users and todos
USERS_API_URL = 'https://jsonplaceholder.typicode.com/users'
TODOS_API_URL = 'https://jsonplaceholder.typicode.com/todos'

# Define the directory where the raw data will be stored
# This keeps our project organized.
OUTPUT_DIR = 'raw_data'

def fetch_and_save_data(url, filename):
    """
    Fetches data from a given URL and saves it as a JSON file.

    Args:
        url (str): The API endpoint URL to fetch data from.
        filename (str): The name of the file to save the data in.
    """
    print(f"Fetching data from {url}...")
    try:
        # Send an HTTP GET request to the URL
        response = requests.get(url)
        # This line will raise an error for bad responses (like 404 or 500)
        response.raise_for_status()
        
        # Parse the JSON response into a Python dictionary/list
        data = response.json()
        
        # Create the output directory if it doesn't already exist
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        
        # Define the full path for the output file
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        # Write the data to the JSON file with nice formatting
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
            
        print(f"Successfully saved data to {filepath}")
        
    except requests.exceptions.RequestException as e:
        # Handle any network-related errors (e.g., no internet connection)
        print(f"Error: Could not fetch data from {url}. Reason: {e}")

# This block ensures the code runs only when the script is executed directly
if __name__ == "__main__":
    print("--- Starting Extraction Process ---")
    fetch_and_save_data(USERS_API_URL, 'users.json')
    fetch_and_save_data(TODOS_API_URL, 'todos.json')
    print("--- Extraction Process Finished ---")
