acertos=0
erro=0
num = int(input('Por qual numero voce deseja começar a treinar a tabuada?:'))
for i in range(1,11):
    print(f'{num} x {i} = ?')
    resp = int(input("Qual a resposta?:"))
    if resp == num * i:
        print("Acertou!!")
        acertos += 1
    else:
        erro =+ 1
        print (f"Errado, a resposta certa é {num*i}")
print(f"No total você acertou {acertos}, e errou {erro} ")