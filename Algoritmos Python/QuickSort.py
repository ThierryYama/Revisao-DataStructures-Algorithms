def soma(lista):
	total = 0
	for x in lista:
		total += x
	return total

print(soma([1,2,3,4]))


def somaRec(lista):
    if not lista:
        return 0
    else:
        return lista[0] + somaRec(lista[1:])

print(somaRec([1,2,3,4]))

def contarItens(lista):
    if not lista:
        return 0
    else:
        return 1 + contarItens(lista[1:])
    
print(contarItens([1,2,3,4]))


def maior(lista):
    if  len(lista) == 1:
        return lista[0]
    
    subMax = maior(lista[1:])
    
    if(lista[0] > subMax):
        return lista[0]
    else:
        return subMax

print (maior([1,4,3,2]))

def quickSort(lista):
    if len(lista) < 2:
        return lista
    else:
        pivot = lista[0]
        menores = [i for i in lista[1:] if i <= pivot]
        maiores = [i for i in lista[1:] if i > pivot]
        return quickSort(menores) + [pivot] + quickSort(maiores)

print(quickSort([10, 5, 2, 3]))
