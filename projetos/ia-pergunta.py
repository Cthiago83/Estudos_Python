# Mini projeto com IA - primeira corrente
# Seguindo a skill agents-langchain: molde de pergunta -> modelo -> resposta organizada.
# A chave da IA fica no arquivo .env (variavel GOOGLE_API_KEY), nunca no codigo nem no GitHub.

import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Molde da pergunta: os espacos {tema} e {pergunta} sao preenchidos na hora de usar.
MOLDE = "Voce e um professor paciente. Explique {tema} de forma simples, em portugues, e responda: {pergunta}"

def montar_pergunta(tema, pergunta):
    return MOLDE.format(tema=tema, pergunta=pergunta)

def perguntar_ia(texto):
    if not os.environ.get("GOOGLE_API_KEY"):
        return "(ainda sem chave: crie o arquivo .env com GOOGLE_API_KEY=sua_chave)"
    modelo = ChatGoogleGenerativeAI(model="gemini-3.6-flash")
    resposta = modelo.invoke(texto)
    conteudo = resposta.content
    if isinstance(conteudo, list):
        return "".join(bloco.get("text", "") if isinstance(bloco, dict) else str(bloco) for bloco in conteudo)
    return conteudo

if __name__ == "__main__":
    texto = montar_pergunta("listas em Python", "para que serve o indice zero?")
    print("Pergunta montada:")
    print(texto)
    print()
    print("Resposta da IA:")
    print(perguntar_ia(texto))
