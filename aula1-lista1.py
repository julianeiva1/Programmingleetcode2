#Regressiva
#Faça uma função que crie e retorne uma lista com todos os números pares de 1 a 100, porém na ordem regressiva

def retorna():
    pares = []
    for i in range(1, 100+1):
        if i % 2 == 0:
            pares.append(i)
        pares.reverse()
    return pares 

def main():
    resultado = retorna()

    print(resultado)

    return 0 

if __name__ == "__main__":
    main()