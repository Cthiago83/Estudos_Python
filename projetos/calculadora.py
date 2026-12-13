# Projeto prático - Calculadora
# Usa variáveis, funções e condições juntos

def calcular(numero1, numero2, operacao):
    if operacao == "+":
        return numero1 + numero2
    elif operacao == "-":
        return numero1 - numero2
    elif operacao == "*":
        return numero1 * numero2
    elif operacao == "/":
        return numero1 / numero2
    else:
        return "Operação inválida"

print("42 + 8 =", calcular(42, 8, "+"))
print("42 - 8 =", calcular(42, 8, "-"))
print("42 * 8 =", calcular(42, 8, "*"))

# Desafio: quanto dá calcular(42, 8, "/")?
