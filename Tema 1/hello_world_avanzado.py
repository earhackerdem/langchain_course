import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pathlib import Path
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


chat = ChatOpenAI(
    model='gpt-4o-mini',
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY"))

plantilla = PromptTemplate(
    input_variables=['nombre'],
    template="Saluda al usuario con su nombre.\nNombre del usuario: {nombre}\nAsistente:"
)

chain = LLMChain(llm=chat, prompt=plantilla)

resultado = chain.run(nombre='Saul')

print(resultado)
