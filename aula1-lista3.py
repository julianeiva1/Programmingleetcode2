#Leitura
#Dado um número n, faça uma função que leia n números inteiros, e retorne uma lista com esses números.

def leitura(x):
    lista = []
    for i in range(1, x +1):
        lista.append(i)
    return lista

def main():
    n = int(input())
  
    print(leitura(n))
    return 0
main()