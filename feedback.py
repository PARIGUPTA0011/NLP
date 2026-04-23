import requests
import os
API_TOKEN = os.getenv("HF_TOKEN")
API_URL = "https://huggingface.co/bigscience/bloom-560m"
HEADERS = {"Authorization": API_TOKEN}  # 🔴 replace

def generate_feedback(ideal, student):

    prompt = f"""
    Evaluate the student's answer compared to the ideal answer.

    Ideal Answer:
    {ideal}

    Student Answer:
    {student}

    Give:
    1. Strengths
    2. Weaknesses
    3. Suggestions
    """

    try:
        response = requests.post(
            API_URL,
            headers=HEADERS,
            json={"inputs": prompt},
            timeout=20
        )

        # 🔥 Check status
        if response.status_code != 200:
            return f"⚠️ API Error: {response.status_code}"

        # 🔥 Safe JSON parsing
        try:
            result = response.json()
        except:
            return "⚠️ Failed to parse response (model loading or API issue)"

        # 🔥 Handle model loading case
        if isinstance(result, dict) and "error" in result:
            return f"⚠️ {result['error']}"

        # 🔥 Normal output
        if isinstance(result, list):
            return result[0].get("generated_text", "No feedback generated")

        return "⚠️ Unexpected API response"

    except requests.exceptions.RequestException as e:
        return f"⚠️ Request failed: {str(e)}"