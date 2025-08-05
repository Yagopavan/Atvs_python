tradutor = {
    "cafe": "coffe",
    "achocolatado": "chocolate",
    "pao": "bread",
    "arroz": "rice"
}
print("**"*30)
traducao = input("Informe a palavra a ser pesquisada: ").lower()
if traducao in tradutor:
        print(f"A palavra a ser traduzida é {traducao} e a palavra traduzida ficou {tradutor[traducao]}")
else:
        print(F"A palavra não foi encontrada!!")
