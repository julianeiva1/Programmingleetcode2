#Ocorrências
#Dada uma lista e um elemento, retorne o número de ocorrências do elemento na lista.

def occur(lista, elemento):
    cont = 0 
    for elem in lista:
        if elem == elemento:
            cont += 1
    return cont

def main():
    l = [1, 1, 1, 1, 2, 3, 4, 5]
    x = int(input())
    resultado = occur(l, x)
    print(resultado)
    return 0
main()