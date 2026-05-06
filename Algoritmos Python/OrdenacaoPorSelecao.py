# Orderna um array do menor para o maior (Ordenacao por selecao)

def buscaMenor(arr):
    menor = arr[0]
    menor_indice = 0
    for i in range(1, len(arr)):
        if arr[i] < menor:
            menor = arr[i]
            menor_indice = i
    return menor_indice

def ordenacaoPorSelecao(arr):
    novoArr = []
    for i in range(len(arr)):
        menor = buscaMenor(arr)
        novoArr.append(arr.pop(menor)) # O pop remove o elemento do array original e retorna o elemento removido
    return novoArr

print(ordenacaoPorSelecao([5, 3, 6, 2, 10]))