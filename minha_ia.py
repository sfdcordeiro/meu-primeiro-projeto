import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

pergunta = input("O que você quer perguntar para a IA? ")

# Lista de modelos em ordem de preferência (se um estiver lotado, tenta o próximo)
modelos = ["gemini-3.5-flash-lite", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.8-flash"]

for modelo in modelos:
    try:
        print(f"Consultando {modelo}...")
        resposta = client.models.generate_content(
            model=modelo,
            contents=pergunta,
        )
        print("\nResposta da IA:")
        print(resposta.text)
        break
    except ServerError:
        print(f"{modelo} está lotado agora, tentando o próximo...")