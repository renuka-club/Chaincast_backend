import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

try:
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest", temperature=0.7)
    response = llm.invoke("Hello")
    print("Success: gemini-1.5-flash-latest works. Response:", response.content)
except Exception as e:
    print("Error with gemini-1.5-flash-latest:", str(e))
