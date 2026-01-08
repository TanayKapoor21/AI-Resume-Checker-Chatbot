import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def chatbot_response(prompt, resume_text):
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(f"You are an expert resume reviewer. Resume:\n{resume_text}\n\nQuestion:\n{prompt}")
    return response.text
