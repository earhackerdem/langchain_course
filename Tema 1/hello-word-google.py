import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pathlib import Path
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0.7,
    api_key=os.getenv("GOOGLE_API_KEY"))

question = "¿En que año llego el ser humano a la Luna por primera vez?"

print("Pregunta:", question)

respuesta = llm.invoke(question)

print('Respuesta del modelo', respuesta.content)