compras =["batata", "tomate", "cenoura", "milho","cebola"]
for compra in compras:
    print(compra)


    compras[1] = "rabanete"
    print(compras)

    # acrescente mais dois elementos
    # substitua os elementos de indice 3 e 5
    compras.append("alho")
    print(compras)
    compras.append("arroz")
    print(compras)
    compras[3] = "leite"
    print(compras)
    compras[5] = "jujuba"