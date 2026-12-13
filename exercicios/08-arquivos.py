# Exercício 08 - Arquivos
# Objetivo: salvar e ler informações em um arquivo de texto

# Escrevendo no arquivo
with open("notas.txt", "w") as arquivo:
    arquivo.write("Estou estudando Python!\n")
    arquivo.write("Já fiz 8 exercícios.\n")

# Lendo o arquivo
with open("notas.txt", "r") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

# Desafio: o que a letra "w" significa? E a letra "r"?
