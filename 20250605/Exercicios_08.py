soma = 0
maior = 0
menor = 99**9999999
print("Olá digite 7 numeros")
for i in range(7):
    n=int(input("Digite um numero inteiro:"))
    soma = soma+n
    if n>maior:
        maoir = n
    if n<menor and n<maior:
        menor=n
media = soma/7
print(f"O maoir numero é {maoir}, o menor é {menor} e por fim a sua médi é {media}")