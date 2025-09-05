import requests
import json
import os

LLM_API = "http://localhost:8000/generate"  # Your backend endpoint for LLM

def fetch_code(prompt: str) -> str:
    """Send prompt to LLM backend and get generated ROS code."""
    response = requests.post(LLM_API, json={"prompt": prompt})
    response.raise_for_status()
    data = response.json()
    return data["code"]

if __name__ == "__main__":
    user_prompt = "Spawn a turtle at (0,0) and move to (5,5)"
    code = fetch_code(user_prompt)
    print("=== Generated Code ===")
    print(code)
