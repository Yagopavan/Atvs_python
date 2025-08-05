letra_verif = input("Qual a letra você deseja verificar?").lower()
if letra_verif in "aeiou":
    print("Esta letra é uma vogal")
elif letra_verif in "qwrtypsdfghjklçzxcvbnm":
    print("Esta letra é uma consoante")
else:
    print("Esta letra é um simbolo")