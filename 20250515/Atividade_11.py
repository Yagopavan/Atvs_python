altura = float(input("Insira a sua altura em metros:"))
peso = float(input("Insira o seu peso em kilograma:"))
alt = altura*altura
imc = (peso/alt)
print(f"Sua altura é {altura} e seu peso é {peso}, agora seu imc é {imc:.3f}")