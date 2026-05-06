caderno = dict()
caderno["apple"] = 1.99
caderno["banana"] = 0.99
caderno["cherry"] = 2.99

print(caderno["apple"])
print(caderno["banana"])
print(caderno["cherry"])

print(caderno)

lista_telefonica = {}

lista_telefonica["jenny"] = 8675309
lista_telefonica["emergency"] = 911

print(lista_telefonica["jenny"])

votaram = {}

def verifica_eleitor(nome):
    if votaram.get(nome):
        print("Mande embora!")
    else:
        votaram[nome] = True
        print("Deixe votar!")

verifica_eleitor("tom")
verifica_eleitor("mike")
verifica_eleitor("mike")



cache = {}
def pega_pagina(url):
    if cache.get(url):
        return cache[url]
    else:
        dados = pega_dados_do_servidor(url)
        cache[url] = dados
        return dados