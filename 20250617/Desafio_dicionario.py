lista = {}
while True:
    nome = str(input("Qual o seu nome?(Digite fim para sair):"))
    if nome == "fim":
        break
    tel = int(input("Qual o seu telefone (com DDD):"))
    mail = input("Qual o seu e-mail?:")
    lista[nome] = [tel,mail]
for nome,(tel,mail) in lista.items():
    print (f"Nome:{nome}| Telefone: {tel}| E-mail:{mail}.")