import openai

openai.api_key = "AIzaSyAs4-VaW3vuyjJhtJBSrE86_olrsnFhir8"

def chatbot_response(prompt, resume_text):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are an expert resume reviewer."},
            {"role": "user", "content": f"Resume:\n{resume_text}\n\nQuestion:\n{prompt}"}
        ]
    )
    return response["choices"][0]["message"]["content"]
