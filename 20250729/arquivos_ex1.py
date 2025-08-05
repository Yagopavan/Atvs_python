#Nome do Arquivo 
nome_do_arquivo = "20250729\\Exemplo.txt"
with open (nome_do_arquivo, "w") as arquivo:
    #Escrevendo n oarquivo 
    arquivo.write("Hello,SESI!\n")
    arquivo.write("Seguanda linha do texto.\n")

nome_do_arquivo = "20250729\\Exemplo.txt"
with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write("Linha adicionada ao finla do arquivo.\n")

nome_do_arquivo = "20250729\\Exemplo.txt"
with open(nome_do_arquivo, "r") as arquivo:
    conteudo = arquivo.read()
print(conteudo)