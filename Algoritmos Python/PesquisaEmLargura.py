from collections import deque

#fila_de_pesquisa = deque()
#fila_de_pesquisa += grafo["voce"]

def pessoa_eh_vendedor_de_manga(nome):
    return nome[-1] == 'm'

#while fila_de_pesquisa: # Enquanto a fila nao estiver vazia
    #pessoa = fila_de_pesquisa.popleft() #Pega a primeira pessoa da fila
    #if(pessoa_eh_vendedor_de_manga(pessoa)): # Verifica se a pessoa é um vendedor de manga
     #   print(pessoa + " é um vendedor de manga!")
      #  break
    #else:
     #   fila_de_pesquisa += grafo[pessoa] # Adiciona os amigos da pessoa na fila


grafo = {}

grafo["voce"] = ["alice", "bob", "claire"]
grafo["bob"] = ["anuj", "peggy"]
grafo["alice"] = ["peggy"]
grafo["claire"] = ["thom", "jonny"]
grafo["anuj"] = []
grafo["peggy"] = []
grafo["thom"] = []
grafo["jonny"] = []


def pesquisa(nome):
    fila_de_pesquisa = deque()
    fila_de_pesquisa += grafo[nome]
    verificadas = []
    while fila_de_pesquisa:
        pessoa = fila_de_pesquisa.popleft()
        if(not pessoa in verificadas):
           if(pessoa_eh_vendedor_de_manga(pessoa)):
                print(pessoa + " é um vendedor de manga!")
                return True
           else:
                fila_de_pesquisa += grafo[pessoa]
                verificadas.append(pessoa)
    return False

print(pesquisa("voce"))