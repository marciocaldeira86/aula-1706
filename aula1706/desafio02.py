# criar uma lista de numeros, com 5 elementos.
# mostrar a lista
# inserir dois elementos no final da lista
# inserir um elemento na posição 3 e outra na posição 1
numeros = [1, 2, 3, 4, 5]
for i in numeros:
    print(i)
numeros.append(6)
numeros.append(8)
print(numeros)
numeros.insert(2, 14)
print(numeros)
numeros.insert(0, 18)
print(numeros)
