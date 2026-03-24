'''listas = list () ou []
[] listas: são coleçoes de itens ordenados por indice numericos.
Elas soa mutaveis
Adcicionar itens na lista
lista.append('item') - adicionar item no final da lista.
lista.insert (0:'item) - adicionar itens em posiçoes diferentes na lista>
Apagar itens da lista:
del.lista[3] - (apaga item pela numeração da lista)
lista.pop[3] - (apaga item pela numeração da lita ou o ultimo item)
lista.remove('item) (apaga pelo nome do item)
lista = list(range(4,11)) - criar listas com range
lista.sort() - colocar uma lista em ordem crescente
lista.sort(reverse=True) - colocar uma lista em ordem reversa'''

numeros =[1,2,3,4]
print(type(numeros))
print(numeros)
numeros.append(5)
print(numeros)
numeros.append(8)
numeros.append(6)
numeros.append(7)
print(numeros)
numeros.sort()
print(numeros)
numeros.sort(reverse = True)
print(numeros)

nomes = ['roberto','juan']
print(nomes)
nomes.append('silva')
nomes.append('erick')
print(nomes)

pets = ['Seci','Fefe']
pets.append('Bolinha')
print(pets)
pets.insert(0,'Farofa')
print(pets)
pets.pop(2)
print(pets)
pets.remove('Bolinha')
print(pets)