import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_summary(data):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")

        response = model.generate_content(
            f"Analyze this sales dataset and give a short business summary:\n{data}"
        )

        return response.text

    except Exception as e:
        return f"AI Error: {str(e)}"