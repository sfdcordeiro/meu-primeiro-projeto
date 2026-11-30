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

# Botão para limpar a memória e começar do zero
with st.sidebar:
    if st.button("🗑️ Nova conversa"):
        st.session_state.mensagens = []
        st.rerun()

for msg in st.session_state.mensagens:
    with st.chat_message(msg["papel"]):
        st.markdown(msg["texto"])

if prompt := st.chat_input("Digite sua mensagem aqui..."):
    st.session_state.mensagens.append({"papel": "user", "texto": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Monta o histórico completo no formato que o Gemini entende
    historico = []
    for msg in st.session_state.mensagens:
        papel = "user" if msg["papel"] == "user" else "model"
        historico.append({"role": papel, "parts": [{"text": msg["texto"]}]})

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            modelos = ["gemini-3.5-flash-lite", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.8-flash"]
            resposta_texto = None

            for modelo in modelos:
                try:
                    resposta = client.models.generate_content(
                        model=modelo,
                        contents=historico,
                    )
                    resposta_texto = resposta.text
                    break
                except ServerError:
                    continue

            if resposta_texto:
                st.markdown(resposta_texto)
                st.session_state.mensagens.append({"papel": "assistant", "texto": resposta_texto})
            else:
                st.warning("Os servidores estão ocupados agora. Tente de novo em alguns segundos.")