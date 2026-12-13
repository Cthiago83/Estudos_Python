# Projeto prático - Lista de tarefas
# Adicionar, mostrar e apagar tarefas, salvando em arquivo

tarefas = []

def mostrar_tarefas():
    if len(tarefas) == 0:
        print("Nenhuma tarefa na lista.")
    else:
        for numero, tarefa in enumerate(tarefas, start=1):
            print(numero, "-", tarefa)

def adicionar_tarefa(tarefa):
    tarefas.append(tarefa)
    print("Tarefa adicionada:", tarefa)

adicionar_tarefa("Estudar Python")
adicionar_tarefa("Jogar com a Maria Luiza")
adicionar_tarefa("Mandar bom dia para a mãe")
adicionar_tarefa("Assistir ao jogo do São Paulo")

print("\nMinhas tarefas:")
mostrar_tarefas()
print("Total:", len(tarefas), "tarefas")
