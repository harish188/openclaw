from dotenv import load_dotenv
import os
load_dotenv()

import google.generativeai as genai
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

# Load keys
openai_key = os.getenv("OPENAI_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

# Set up clients
genai.configure(api_key=google_key)
llm_openai = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=openai_key)

def generate_summary(coach_name, responses, analysis):
    input_text = "\n".join([f"Q: {r['question']}\nA: {r['answer']}" for r in responses])
    prompt = f"""
    Coach: {coach_name}

    Interview:
    {input_text}

    Analysis:
    {analysis}

    Generate a 1-page feedback summary for the manager. Include highlights, concerns, and action items.
    """

    try:
        gemini_model = genai.GenerativeModel("gemini-1.5-pro")
        response = gemini_model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"⚠️ Gemini failed: {e}")
        try:
            fallback_prompt = PromptTemplate(
                input_variables=["coach_name", "responses", "analysis"],
                template="""
                Coach: {coach_name}

                Interview:
                {responses}

                Analysis:
                {analysis}

                Generate a 1-page feedback summary for the manager. Include highlights, concerns, and action items.
                """
            )
            return llm_openai(fallback_prompt.format(
                coach_name=coach_name,
                responses=input_text,
                analysis=analysis
            )).content
        except Exception as fallback_error:
            print(f"❌ OpenAI also failed: {fallback_error}")
            return "Summary generation failed."
