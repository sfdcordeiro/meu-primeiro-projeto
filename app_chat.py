import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="Meu Assistente de IA", page_icon="🤖")
st.title("🤖 Meu Primeiro Chat com IA")

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

for msg in st.session_state.mensagens:
    with st.chat_message(msg["papel"]):
        st.markdown(msg["texto"])

if prompt := st.chat_input("Digite sua mensagem aqui..."):
    st.session_state.mensagens.append({"papel": "user", "texto": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            modelos = ["gemini-3.5-flash-lite", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.8-flash"]
            resposta_texto = "Os servidores estão ocupados agora. Tente novamente!"

            for modelo in modelos:
                try:
                    resposta = client.models.generate_content(
                        model=modelo,
                        contents=prompt,
                    )
                    resposta_texto = resposta.text
                    break
                except ServerError:
                    continue

            st.markdown(resposta_texto)
            st.session_state.mensagens.append({"papel": "assistant", "texto": resposta_texto})