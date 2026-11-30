# 🤖 Meu Primeiro Chat com IA

Um chat de inteligência artificial feito em Python, com interface web em Streamlit e a API do Google Gemini. Este é o meu primeiro projeto de IA, criado enquanto aprendo Python e GitHub.

## O que ele faz

- Conversa com uma IA direto no navegador
- Lembra o que foi dito antes na conversa (memória)
- Tenta outro modelo automaticamente quando um está lotado
- Botão "Nova conversa" para limpar o histórico

## Como rodar

1. Clone o repositório:

   ```bash
   git clone https://github.com/sfdcordeiro/meu-primeiro-projeto.git
   cd meu-primeiro-projeto
   ```

2. Crie e ative o ambiente virtual (Windows):

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Instale as dependências:

   ```bash
   pip install google-genai streamlit python-dotenv
   ```

4. Crie um arquivo `.env` na pasta do projeto com a sua chave do [Google AI Studio](https://aistudio.google.com/):

   ```
   GEMINI_API_KEY="sua_chave_aqui"
   ```

5. Rode o chat:

   ```bash
   streamlit run app_chat.py
   ```

O navegador abre em `http://localhost:8501`.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `app_chat.py` | Chat web com memória (Streamlit) |
| `minha_ia.py` | Versão simples no terminal |
| `ola.py` | Meu primeiro programa em Python |

## Segurança

A chave da API fica no arquivo `.env`, que está no `.gitignore` e nunca é enviado ao GitHub.

## O que aprendi

Git e GitHub, Python, variáveis de ambiente, uso de APIs de IA e criação de interfaces web com Streamlit.