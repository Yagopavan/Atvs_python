nome = str(input("Qual o seu nome?"))
cnh = (input(f"Ola `{nome} voce tem Cnh, s/n?"))
idade = int(input("Qual a sua idade?"))
if idade < 18:
    print("Você nao pode dirigir!")
else:
    car = input("Você tem carro? s/n?")
    if cnh == 's':
        if car == 's' :
            print ("Você pode dirigir")
        else:
            print("Voce precisa de um carro para dirigir!")
    else:
        print("Você precisa de carteira para dirigir!")