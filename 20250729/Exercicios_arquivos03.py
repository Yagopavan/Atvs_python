with open("20250729\\nomes.txt", "r") as arquivo:
    conteudo = arquivo.read()

with open("20250729\\copia.txt", "w") as arquivo:
    arquivo.write(conteudo)