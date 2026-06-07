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

# Mostrar mensajese previos en la interfaz
for msg in st.session_state.mensajes:
    if isinstance(msg, SystemMessage):
        continue
    
    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

#Cuadro de entrada de texto de usuario
pregunta = st.chat_input("Escribe tu mensaje: ")

if pregunta:
    # Mostrar inmediatamente el mensaje del usuario en la interfaz
    with st.chat_message('user'):
        st.markdown(pregunta)
    #Almacenamos el mensaje en la memoria de streamlit
    st.session_state.mensajes.append(HumanMessage(content=pregunta))

    
