from dotenv import load_dotenv
import os
load_dotenv()

import google.generativeai as genai
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

# Load API keys
openai_key = os.getenv("OPENAI_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=google_key)
llm_openai = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=openai_key)

def analyze_responses(responses):
    text = "\n".join([f"Q: {r['question']}\nA: {r['answer']}" for r in responses])
    prompt = f"""
    Analyze the following 1:1 responses:
    {text}
    Identify emotional tone, performance sentiment, and key blockers.
    Return a structured JSON format.
    """
    try:
        gemini_model = genai.GenerativeModel("gemini-1.5-pro")
        response = gemini_model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"⚠️ Gemini failed: {e}")
        # Fallback to OpenAI
        try:
            fallback_prompt = PromptTemplate(
                input_variables=["text"],
                template="""
                Analyze the following 1:1 responses:
                {text}
                Identify emotional tone, performance sentiment, and key blockers.
                Return a structured JSON format.
                """
            )
            return llm_openai(fallback_prompt.format(text=text)).content
        except Exception as fallback_error:
            print(f"❌ OpenAI also failed: {fallback_error}")
            return "{}"
