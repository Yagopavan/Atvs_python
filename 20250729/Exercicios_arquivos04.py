nome_do_arquivo = "20250729\\info_alunos.txt"
while True:
   nome = str(input("Qual o nome do aluno?"))
   if nome == "sair":
    break
   nota = float(input("Qual a nota final do aluno? (Digite sair para fechar o programa!!)"))
   with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write(f"{nome} = {nota}\n")