# Mini projeto com IA - agente com ferramenta de calculadora
# A IA nao faz a conta de cabeca: ela pede para a ferramenta calcular.
# A chave fica no arquivo .env (variavel GOOGLE_API_KEY), nunca no codigo.

import ast
import operator
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

OPERACOES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}

def _calcular_no(no):
    if isinstance(no, ast.Expression):
        return _calcular_no(no.body)
    if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
        return no.value
    if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
        return OPERACOES[type(no.op)](_calcular_no(no.left), _calcular_no(no.right))
    if isinstance(no, ast.UnaryOp) and type(no.op) in OPERACOES:
        return OPERACOES[type(no.op)](_calcular_no(no.operand))
    raise ValueError("expressao nao permitida")

@tool
def calculadora(expressao: str) -> str:
    """Calcula uma expressao matematica simples, ex.: '48 * 12.5 + 36 * 8.75'.
    Use sempre que precisar de um resultado exato de conta."""
    try:
        resultado = _calcular_no(ast.parse(expressao, mode="eval"))
    except Exception as erro:
        return f"erro ao calcular: {erro}"
    return str(resultado)

def perguntar_agente(pergunta):
    if not os.environ.get("GOOGLE_API_KEY"):
        return "(ainda sem chave: crie o arquivo .env com GOOGLE_API_KEY=sua_chave)"
    modelo = ChatGoogleGenerativeAI(model="gemini-3.6-flash")
    agente = create_agent(
        model=modelo,
        tools=[calculadora],
        system_prompt=(
            "Voce e um assistente prestativo. Responda em portugues. "
            "Para qualquer conta, use a ferramenta calculadora em vez de calcular de cabeca."
        ),
    )
    # recursion_limit e o teto de passos do agente: sem ele, um agente confuso
    # poderia ficar chamando a ferramenta sem parar (e gastando sua cota).
    resultado = agente.invoke(
        {"messages": [{"role": "user", "content": pergunta}]},
        config={"recursion_limit": 10},
    )
    conteudo = resultado["messages"][-1].content
    if isinstance(conteudo, list):
        return "".join(bloco.get("text", "") if isinstance(bloco, dict) else str(bloco) for bloco in conteudo)
    return conteudo

if __name__ == "__main__":
    pergunta = (
        "Uma carga tem 48 caixas de 12,5 kg e 36 caixas de 8,75 kg. "
        "Qual e o peso total da carga? Mostre a conta."
    )
    print("Pergunta:")
    print(pergunta)
    print()
    print("Resposta do agente:")
    print(perguntar_agente(pergunta))
