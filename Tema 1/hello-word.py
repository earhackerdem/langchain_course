import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pathlib import Path
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

llm = ChatOpenAI(
    model='gpt-4o-mini',
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY"))

question = "¿En que año llego el ser humano a la Luna por primera vez?"

print("Pregunta:", question)

respuesta = llm.invoke(question)

print('Respuesta del modelo', respuesta.content)