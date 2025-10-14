from dotenv import load_dotenv
import os
import json
import datetime
import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Load environment variables
load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

# Setup OpenAI and Gemini clients
llm_openai = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=openai_key)
genai.configure(api_key=google_key)
llm_gemini = genai.GenerativeModel("gemini-1.5-pro")

# Voice engine
tts = pyttsx3.init()

def speak(text):
    print(f"🤖 Speaking: {text}")
    tts.say(text)
    tts.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 1.2
    try:
        with sr.Microphone() as source:
            print("🎙️ Waiting for speech...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, phrase_time_limit=25)
        print("🔊 Processing...")
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("🤷 Couldn't understand audio. Retrying...")
        try:
            with sr.Microphone() as source:
                audio = recognizer.listen(source, phrase_time_limit=25)
            return recognizer.recognize_google(audio)
        except Exception:
            return input("🎤 Voice not working. Please type your answer: ")
    except Exception as e:
        print(f"❌ Voice input failed: {e}")
        return input("🎤 Voice not working. Please type your answer: ")

def generate_followup(question, answer):
    prompt = f"""Based on the question: \"{question}\" and answer: \"{answer}\", generate one relevant follow-up question to understand more deeply. Only return the follow-up question."""
    try:
        response = llm_gemini.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"❌ Gemini error: {e}")
        try:
            followup_prompt = PromptTemplate(
                input_variables=["question", "answer"],
                template="""
                Based on the question: '{question}' and answer: '{answer}',
                generate one relevant follow-up question to understand more deeply.
                """
            )
            chain = LLMChain(llm=llm_openai, prompt=followup_prompt)
            return chain.run(question=question, answer=answer).strip()
        except Exception as err:
            print(f"❌ OpenAI fallback failed: {err}")
            return "Can you tell me more about that?"

def sanitize_text(text):
    return text.encode('latin-1', 'replace').decode('latin-1')

INITIAL_QUESTIONS = [
    "What blockers did you face?"
]

def run_interview(coach_name):
    print(f"\n🗣️ Starting 1:1 interview with {coach_name}...")
    responses = []
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    session_file = f"history/{coach_name}_{timestamp}.json"
    os.makedirs("history", exist_ok=True)

    for q in INITIAL_QUESTIONS:
        speak(q)
        print(q)
        ans = listen()
        responses.append({"question": q, "answer": ans})

        followup_q = generate_followup(q, ans)
        speak(followup_q)
        print(followup_q)
        followup_ans = listen()
        responses.append({"question": followup_q, "answer": followup_ans})

    with open(session_file, "w") as f:
        json.dump(responses, f, indent=2)

    print(f"💾 Interview responses saved to {session_file}")
    return responses
