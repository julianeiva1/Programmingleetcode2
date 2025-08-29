#Inverter
#Dada uma lista, faça um procedimento que inverta a ordem de seus elementos.

def reverter(l):
    tam = len(l)
    for i in range(tam//2):
        aux = l[i]
        l[i] = l[tam-1-i]
        l[tam-1-i] = aux
    return l 

def main():
    lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(reverter(lista))

    return 0 

main()


