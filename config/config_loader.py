import json
import os
from dotenv import load_dotenv
load_dotenv()

# Return the application base URL from .env
def get_base_url():
    return os.getenv("BASE_URL")

# Load and return the user credentials from new_user.json
def get_credentials():
    here = os.path.dirname(__file__)
    cred_path = os.path.join(here, "new_user.json")
    if not os.path.exists(cred_path):
        raise FileNotFoundError(f"{cred_path} not found")
    with open(cred_path) as f:
        return json.load(f)