import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm():
    api_key=os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("API key is not Found. Check your env")

    # llm=ChatGoogleGenerativeAI(model="gemini-3.8-flash",temperature=0.3,max_retries=2,google_api_key=api_key)
    llm=ChatGoogleGenerativeAI(model="gemini-3.8-flash",thinking_level="low",google_api_key=api_key)

    return llm



