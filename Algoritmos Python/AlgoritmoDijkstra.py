grafo = {}

grafo["inicio"] = {}
grafo["inicio"]["a"] = 6
grafo["inicio"]["b"] = 2

print(grafo["inicio"].keys()) # Mostra as chaves do grafo inicio

print(grafo["inicio"]["a"]) # Mostra o valor da chave a do grafo inicio
print(grafo["inicio"]["b"]) # Mostra o valor da chave b do grafo inicio

grafo["a"] = {}
grafo["a"]["fim"] = 1

grafo["b"] = {}
grafo["b"]["a"] = 3
grafo["b"]["fim"] = 5

grafo["fim"] = {} # Grafo fim nao tem vizinhos

infinito = float("inf") #Representa um valor infinito

custos = {} # Custos dos vertices
custos["a"] = 6
custos["b"] = 2
custos["fim"] = infinito

pais = {} # Pais dos vertices
pais["a"] = "inicio"
pais["b"] = "inicio"
pais["fim"] = None

processados = [] # Vertices processados


def ache_no_custo_mais_baixo(custos): 
    custo_mais_baixo = infinito 
    vertice_mais_baixo = None 
    for vertice in custos: # Para cada vertice no custos
        custo = custos[vertice] 
        if custo < custo_mais_baixo and vertice not in processados: #
            custo_mais_baixo = custo 
            vertice_mais_baixo = vertice 
    return vertice_mais_baixo 


nodo = ache_no_custo_mais_baixo(custos) # Encontra o Vertice com o custo mais baixo
while nodo is not None: # Enquanto o Vertice nao for None (Ou seja, enquanto nao processar todos os vertices)
    custo = custos[nodo] # Custo do Vertice atual
    vizinhos = grafo[nodo] # Vizinhos do Vertice atual
    for n in vizinhos.keys(): # Para cada vizinho do Vertice atual
        novo_custo = custo + vizinhos[n] # Custo do Vertice atual + custo do vizinho
        if custos[n] > novo_custo: # Se o custo do vizinho for maior que o custo do Vertice atual
            custos[n] = novo_custo # Atualiza o custo do vizinho
            pais[n] = nodo # Atualiza o pais do vizinho
    processados.append(nodo) # Adiciona o Vertice atual aos vertices processados
    nodo = ache_no_custo_mais_baixo(custos) # Encontra o Vertice com o custo mais baixo


