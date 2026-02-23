import requests
import base64
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json"
}

def get_file_content(owner, repo, path):
    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
    r = requests.get(url, headers=HEADERS, timeout=30)

    if r.status_code != 200:
        return None

    data = r.json()

    if data.get("encoding") == "base64":
        return base64.b64decode(data["content"]).decode("utf-8")

    return None