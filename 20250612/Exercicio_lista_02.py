nova = []
while True:
    pala = str(input("Digite uma palavra (escreva 0 para sair):"))
    if pala== "0":
        break
    nova.append(pala)
verif = str(input("Qual palavra você deseja verificar?"))
qnt = nova.count(verif)
print(f"Esta palavra aparece: {qnt}")
print (nova)
