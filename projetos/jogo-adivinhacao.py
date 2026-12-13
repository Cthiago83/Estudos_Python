# Projeto prático - Jogo de adivinhação
# O computador escolhe um número de 1 a 10 e você tenta acertar

import random

numero_secreto = random.randint(1, 10)
tentativas = 0

print("Pensei em um número de 1 a 10. Tente adivinhar!")

while True:
    chute = int(input("Seu chute: "))
    tentativas = tentativas + 1

    if chute == numero_secreto:
        print("Acertou em", tentativas, "tentativas!")
        break
    elif chute < numero_secreto:
        print("Chute um número maior")
    else:
        print("Chute um número menor")
