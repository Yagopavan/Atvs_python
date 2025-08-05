notas = {}
media = 0
for i  in range(3):
    nome = str(input("Qual o nome do aluno?:"))
    nota = float(input("Qual a nota desse aluno?:"))
    notas[nome] = nota
    media += nota
for chave,valor in notas.items():
     print(f"O aluno {chave} tirou{valor}")
print('A média da turma foi', {media/3})