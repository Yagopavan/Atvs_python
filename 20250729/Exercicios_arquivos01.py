nam1 = input("Qual o nome você deseja quardar?")
nam2 = input("Qual o segundo nome que você deseja quardar?")
nam3 = input("Qual o terceiro nome que você deseja quardar?")
nome_do_arquivo = "20250729\\nomes.txt"
with open (nome_do_arquivo, "a") as arquivo:
    arquivo.write(nam1 + ".\n")
    arquivo.write(nam2 + ".\n")
    arquivo.write(nam3 + ".\n")
nome_do_arquivo = "20250729\\nomes.txt"
with open(nome_do_arquivo, "r") as arquivo:
    conteudo = arquivo.read()
print(conteudo)