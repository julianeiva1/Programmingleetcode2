#Metade
#Faça um procedimento que leia 10 números digitados pelo usuário, 
#armazene a metade de cada um deles numa lista, e depois imprima esta lista.

def metade(x):
    metade = x/2 
    return metade

def main():
    end = []
    for i in range(10):
        num = int(input())
        alterado = metade(num)
        end.append(alterado)
    print(end)
    return 0

main()
