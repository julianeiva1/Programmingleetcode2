#Múltiplos
#Dadas dois números k e n como parâmetros, retorne uma lista com todos os k primeiros múltiplos de n. 

def retorna_multiplos(k, n):
    lista = []
    for i in range(1, k +1):
        if i % n == 0:
            lista.append(i)
    return lista


def main():
    n1 = int(input())
    n2 = int(input())

    print(retorna_multiplos(n1, n2))

    return 0 
main()

