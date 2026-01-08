from openai import OpenAI

client = OpenAI(api_key="AIzaSyAs4-VaW3vuyjJhtJBSrE86_olrsnFhir8")

def chatbot_response(prompt, resume_text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",  
        messages=[
            {"role": "system", "content": "You are an expert resume reviewer."},
            {
                "role": "user",
                "content": f"""
Resume:
{resume_text}

Question:
{prompt}
"""
            }
        ]
    )

    return response.choices[0].message.content
