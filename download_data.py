import os
import kagglehub
from kagglehub.auth import set_kaggle_api_token

# Try loading token from env var or access_token file
api_token = os.environ.get("KAGGLE_API_TOKEN")
if not api_token:
    token_path = os.path.join(os.path.expanduser("~"), ".kaggle", "access_token")
    if os.path.exists(token_path):
        with open(token_path) as f:
            api_token = f.read().strip()

if api_token:
    set_kaggle_api_token(api_token)

# Download latest version
path = kagglehub.competition_download('llm-classification-finetuning')

print("Path to competition files:", path)