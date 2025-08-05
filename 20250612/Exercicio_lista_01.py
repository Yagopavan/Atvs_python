nova = []
soma = 0
mult = 1
maior = 0
menor = 999999
while True:
    num = int(input("Digite um numero inteiro(0 para sair):"))
    soma += num
    if num==0:
        break
    mult *= num
    nova.append(num)
    nova.sort()
    if num > maior:
        maior = num
    if num < menor:
        menor = num
    print(nova)
    print (soma)
    print(mult)
    print(f"Seu maior número é {maior} e seu menor número é {menor}.")