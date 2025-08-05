qunt_masculino = 0
media_grupo = 0
media_masc = 0
qunt_feminino = 0
media_femin = 0
for i in range(5):
    idade = int(input("Qual a sua idade?"))
    sexo = str(input("Com qual sexo você se intentifica? m/f")).lower()
    if sexo == 'm':
        media_masc += idade
        qunt_masculino += 1
    elif sexo =='f':
        media_femin += idade
        qunt_feminino += 1 
    media_grupo = media_femin + media_masc
    if i == 4:
        print("A medida idade masculina é {}".format(media_masc/qunt_masculino))
        print("A media idade feminina é {}".format(media_femin/qunt_feminino))
        print ("a media do grupo é {}". format (media_grupo/5))
