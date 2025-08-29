#Máximo
#Dada uma lista de números, faça uma função que encontre e retorne o maior deles.

def maior(l):
    maior = l[0]
    for item in l:
        if item > maior:
            maior = item
    return maior 


def main():
    lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print(maior(lista))

    return 0
main()