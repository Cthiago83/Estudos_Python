# Projeto prático - Quiz de futebol
# Perguntas e respostas com contagem de pontos

perguntas = [
    ("Qual time é conhecido como Tricolor Paulista?", "São Paulo"),
    ("Em que cidade fica o estádio do Morumbi?", "São Paulo"),
    ("Quantos jogadores cada time tem em campo?", "11"),
]

pontos = 0

for pergunta, resposta_certa in perguntas:
    print(pergunta)
    resposta = input("Sua resposta: ")
    if resposta.lower() == resposta_certa.lower():
        print("Correto!")
        pontos = pontos + 1
    else:
        print("Errado. A resposta era:", resposta_certa)

print("Você fez", pontos, "de", len(perguntas), "pontos")
