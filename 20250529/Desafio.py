Nome = str(input("Olá seja bem vindo, para começar qual o seu nome?:"))
print (f"Olá {Nome} seja bem vindo")
altura = float(input("Qual a altura do seu redervatorio? (Em centímetros):"))
largura = float(input("Qual alargura do seu reservatorio?:"))
comprimento = float(input("Qual o comprimento do seu reservatorio?:"))
consumo = float(input("Qual o consumo diario? (Litros/dia):"))
print (F"Então as medidas são altura {altura}cm, largura {largura}cm, comprimento {comprimento}cm, e seu consumo diario é de {consumo}l")
capacidade = (comprimento * largura * altura)/ 1000
print (f"A capacidade total do seu reservatorio é de {capacidade}l.")
autonomia = capacidade/consumo
if autonomia < 2:
    print (F"Seu consumo esta classificado como elevado, a sua altonomia é de {autonomia}dias.")
elif autonomia >= 2 and autonomia <=7:
    print (f"Seu consumo esta classificado como moderado, a sua altonomia é de {autonomia}dias.") 
else:
    print (f"Seu consumo esta classificado como reduzido, a sua autonomia é de {autonomia}dias.")