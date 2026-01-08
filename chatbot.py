import google.generativeai as genai

genai.configure(api_key="AIzaSyAs4-VaW3vuyjJhtJBSrE86_olrsnFhir8")

def chatbot_response(prompt, resume_text):
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(f"You are an expert resume reviewer. Resume:\n{resume_text}\n\nQuestion:\n{prompt}")
    return response.text
