# Projeto prático - Controle de gastos
# Registrar gastos e somar o total

gastos = []

def adicionar_gasto(descricao, valor):
    gastos.append((descricao, valor))
    print("Gasto registrado:", descricao, "- R$", valor)

def mostrar_total():
    total = 0
    for descricao, valor in gastos:
        print(descricao, "- R$", valor)
        total = total + valor
    print("Total gasto: R$", total)

adicionar_gasto("Mercado", 150)
adicionar_gasto("Transporte", 50)
adicionar_gasto("Lanche", 30)

print("\nResumo:")
mostrar_total()

# Desafio: quanto dá o total?
