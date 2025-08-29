#Ordenadas e abscissas
#Defina um procedimento que receba duas listas com a mesma quantidade de números inteiros. A primeira lista contém as abscissas
#de um conjunto de pontos, e a segunda contém as ordenadas desses mesmos pontos. Calcule o número a de abscissas que são pares e o
# número b de ordenadas que são ímpares. Se a > b, imprima a soma de todas as abscissas. Caso contrário, imprima o produto de todas 
#as ordenadas. 

def soma_produto(abscissas, ordenadas):
    a = 0
    for i in range(len(abscissas)):
        if abscissas[i] % 2 == 0:
            a += 1
    b = 0
    for i in range(len(ordenadas)):
        if ordenadas[i] % 2 != 0:
            b += 1

    if a > b:
        soma = 0
        for i in range(len(abscissas)):
            soma += ordenadas[i]
        return soma
    else:
        produto = 1
        for i in range(len(ordenadas)):
            produto *= abscissas[i]
        return produto


def main():
    tamdalista = int(input('Digite o tamanho das listas: '))
    lista1 = []
    lista2 = []

    print("Lista 1:")
    for i in range(tamdalista):
        numero  = int(input('Digite o número: '))
        lista1.append(numero)

    print("Lista 2:")
    for i in range(tamdalista):
        numero = int(input('Digite o número: '))
        lista2.append(numero)

    print(soma_produto(lista1, lista2))

    return 0 
main()