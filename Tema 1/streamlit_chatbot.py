from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage,SystemMessage
import streamlit as st
import os
from dotenv import load_dotenv
from pathlib import Path
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

st.set_page_config(page_title='Chatbot Básico', page_icon="😎")
st.title('ChatBot Básico con Langchain')
st.markdown('Este es un chabot de ejemplo con Langchain + Streamlit. !Escribe tu mensaje abajo')

chat_model = ChatOpenAI(
    model='gpt-4o-mini',
    temperature=0.5,
    api_key=os.getenv("OPENAI_API_KEY"))



#Inicializar el historial de mensajes

if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

