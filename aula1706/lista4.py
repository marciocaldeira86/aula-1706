nomes = ["jo", "lo", "pedro", "ronaldo", "biu", "julio"]
print(len(nomes))

# saber se existe um elemento na lista
if "marcio" in nomes:
    print("esta na lista")
else:
    print("nao esta na lista")

# A posição de um elemento na lista

indice = nomes.index("jo")
print(f"O jo esta no indice{indice}")

#percorrer a lista

for nome in nomes:
    print(nome)

#percorrer a lista com indice e valor
print("==========================")
for name, nome in enumerate(nomes):
    if name == 0:
        print(f"indice 0 esta {nome}")
    else:
       print(name, nome)
print("==========================")

#limpar toda a lista

nomes.clear()
print(nomes)
print('================================')

