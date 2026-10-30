
"""Functions for saving and loading JSON data."""

import json
from pathlib import Path
from typing import Any


DATA_FOLDER = Path(__file__).parent / "data"


def create_data_folder() -> None:
    """Create the data folder if it does not exist."""
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)


def get_data_file(file_name: str) -> Path:
    """Return a safe path for a JSON file inside the data folder."""
    if not file_name.strip():
        raise ValueError("File name cannot be empty.")

    if Path(file_name).name != file_name:
        raise ValueError("Only file names are allowed.")

    if not file_name.endswith(".json"):
        raise ValueError("File must have a .json extension.")

    create_data_folder()
    return DATA_FOLDER / file_name


def load_data(file_name: str) -> Any:
    """Load and return data from a JSON file.

    Return an empty list if the file does not exist.
    Raise an error if the file cannot be read or contains invalid JSON.
    """
    file_path = get_data_file(file_name)

    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in {file_name}: {error}"
        ) from error

    except OSError as error:
        raise OSError(
            f"Could not read {file_name}: {error}"
        ) from error


def save_data(file_name: str, data: Any) -> None:
    """Save data to a JSON file."""
    file_path = get_data_file(file_name)

    try:
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print(f"{file_name} saved successfully.")

    except (OSError, TypeError, ValueError) as error:
        raise ValueError(
            f"Could not save {file_name}: {error}"
        ) from error


if __name__ == "__main__":
    create_data_folder()

    sample_data = [
        {"name": "Test Book", "author": "Test Author"}
    ]

    save_data("test.json", sample_data)

    loaded_data = load_data("test.json")
    print("Loaded data:", loaded_data)
