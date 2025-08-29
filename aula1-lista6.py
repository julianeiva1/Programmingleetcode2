#Posição do Máximo
#Dada uma lista de números, faça uma função que encontre e retorne o índice do maior deles. 

def f_indicemaior(l):
    maior = l[0]
    result = 0
    for i in range(len(l)):
        if l[i] > maior:
            result = i 
    return result 

def main():
    lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print(f_indicemaior(lista))

    return 0 
main()