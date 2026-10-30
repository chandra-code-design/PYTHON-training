
# Story 4: Library Management System
# This file contains functions for saving and loading JSON data.

# Import json to work with JSON files
import json

# Import Path to find files and folders
from pathlib import Path


# Store the location of the data folder
DATA_FOLDER = Path(__file__).parent / "data"


# Create the data folder if it does not exist
def create_data_folder():
    """Create the data folder when it is missing."""
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)


# Load data from a JSON file
def load_data(file_name: str):
    """Load data from a JSON file and return it."""

    # Create the data folder if it does not exist
    create_data_folder()

    # Store the location of the JSON file
    file_path = DATA_FOLDER / file_name

    # Check whether the file exists
    if not file_path.exists():
        return []

    try:
        # Open the file and read its contents
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    # Handle errors while reading the file
    except (OSError, json.JSONDecodeError) as error:
        print("Error loading " + file_name + ": " + str(error))
        return []


# Save data to a JSON file
def save_data(file_name: str, data):
    """Save data to a JSON file."""

    # Create the data folder if it does not exist
    create_data_folder()

    # Store the location of the JSON file
    file_path = DATA_FOLDER / file_name

    try:
        # Open the file and save the data
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print(file_name + " saved successfully.")

    # Handle errors while saving the file
    except OSError as error:
        print("Error saving " + file_name + ": " + str(error))


# Test the JSON storage functions
if __name__ == "__main__":
    # Create the data folder
    create_data_folder()

    # Save some sample data
    sample_data = [
        {"name": "Test Book", "author": "Test Author"}
    ]
    save_data("test.json", sample_data)

    # Load and display the saved data
    loaded_data = load_data("test.json")
    print(loaded_data)
