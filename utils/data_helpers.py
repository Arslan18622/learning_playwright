import json
import os


def get_cwd():
    return os.getcwd()

def load_json_data(filepath):
    """Load json data from a file relative to project root."""
    base_dir = get_cwd()
    file_path = os.path.join(base_dir, filepath)
    with open(file_path, "r") as file:
        return json.load(file)