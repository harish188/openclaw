import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def grammar_and_tone_agent(text):
    prompt = f"Improve the grammar and tone of this email:\n\n{text}"
    return call_gpt_agent(prompt)

def subject_clarity_agent(subject):
    prompt = f"Improve the clarity of this email subject:\n\n'{subject}'"
    return call_gpt_agent(prompt)

def recipient_filter_agent(recipients):
    return [r for r in recipients if r.endswith("@example.com")]

def call_gpt_agent(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an assistant that improves email content."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        print("OpenAI API error:", e)
        return prompt
