frase = input("Escreva uma frase!:")
quantidade = 0
for contador in frase:
    if contador in "aeiou":
        quantidade = quantidade +1
print(f"A quantidade de vogais na sua frase é {quantidade}")