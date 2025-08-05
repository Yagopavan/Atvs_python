produtos = {
     "maca": 15.00,
    "banana": 13.00,
    "pera": 14.00,
    "uva": 10.00
}
for i in range (3):
    fruta = str(input("Qual a fruta que você deseja adicionar a lista?:"))
    valor = float(input("Qual o valor por quilo?:"))
    produtos[fruta] = valor
for chave,valor in produtos.items():
    print(f"O {chave} custa R${valor}")