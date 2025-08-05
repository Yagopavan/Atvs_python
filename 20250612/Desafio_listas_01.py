numeros = []
pares = []
impares = []
while True:
    num = int(input('Digite um número [0 para sair]: '))
    if num == 0:
        break
    numeros.append(num)
for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
numeros.sort()
pares.sort()
impares.sort()
print(f'Números digitados: {numeros}')
print(f'Números pares: {pares}')
print(f'Números ímpares: {impares}')
print(f'Soma dos números digitados: {sum(numeros)}')