import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"  

def build_prompt(scan_data: dict) -> str:
    return f"""
You are a senior security auditor. Below are the results of an automated security scan.
Write a clear, plain-English security audit report. For each finding, explain:
1. What it is
2. Why it matters
3. A concrete recommendation to fix it

Keep the tone professional but accessible to a non-expert developer.

SCAN RESULTS:
{json.dumps(scan_data, indent=2)}

END OF RESULTS. Write the report now:
"""

def generate_report(scan_data: dict) -> str:
    prompt = build_prompt(scan_data)
    try:
        response = requests.post(OLLAMA_URL, json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }, timeout=60)
        return response.json().get("response", "No response from model.")
    except requests.RequestException as e:
        return f"Ollama error: {str(e)}"