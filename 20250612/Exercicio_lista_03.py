lista = []
lista_repetidos = []
lista_unicos = []

while True:
    num = float(input("Digite um número (0 para parar): "))
    if num == 0:
        break
    lista.append(num)

for num in lista:
    if lista.count(num) > 1:
        if num not in lista_repetidos:
            lista_repetidos.append(num)
    else:
        lista_unicos.append(num)

print(f"A lista de números é: {lista}")
print(f"A lista que se repete é: {lista_repetidos}")
print(f"A lista que não se repete é: {lista_unicos}")