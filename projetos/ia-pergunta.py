# Mini projeto com IA - primeira corrente
# Seguindo a skill agents-langchain: molde de pergunta -> modelo -> resposta organizada.
# A chave da IA vem de uma variavel de ambiente, nunca escrita no codigo.

import os

# Molde da pergunta: os espacos {tema} e {pergunta} sao preenchidos na hora de usar.
MOLDE = "Voce e um professor paciente. Explique {tema} de forma simples, em portugues, e responda: {pergunta}"

def montar_pergunta(tema, pergunta):
    return MOLDE.format(tema=tema, pergunta=pergunta)

def perguntar_ia(texto):
    chave = os.environ.get("CHAVE_IA")
    if not chave:
        return "(ainda sem chave: configure a variavel CHAVE_IA para a IA responder de verdade)"
    # Na proxima etapa, aqui entra a chamada real para a IA gratuita.
    return "(chamada real entra na proxima etapa)"

if __name__ == "__main__":
    texto = montar_pergunta("listas em Python", "para que serve o indice zero?")
    print("Pergunta montada:")
    print(texto)
    print()
    print("Resposta da IA:")
    print(perguntar_ia(texto))
