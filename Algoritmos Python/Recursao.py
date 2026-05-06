#def regressiva(i):
#    print(i)
 #   regressiva(i-1) # Sem condicao de parada, a funcao chama ela mesma infinitamente

def regressiva(i):
    print(i)
    if i <= 1:
        return
    else:
        regressiva(i-1)

regressiva(5)


def sauda(nome):
    print("Olá, " + nome + "!")
    sauda2(nome)
    print("preparando para dizer tchau...")
    tchau()

def sauda2(nome):
    print("Como vai " + nome + "?")

def tchau():
    print("tchau!")

sauda("maggie")


def fat(x):
    if x == 1:
        return 1
    else:
        return x * fat(x-1)

print(fat(5))