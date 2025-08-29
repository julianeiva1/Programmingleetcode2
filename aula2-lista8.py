#Fibonacci
#Dado um número n, retorne uma lista com os n primeiros elementos da sequência de Fibonacci.
#Obs: cada elemento da sequência é obtido através da soma dos dois elementos anteriores:
# S= {1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...}

def f_fibonacci(n):
    fibonacci = [0, 1]
    if n == 0:
        return []
    elif n == 1:
        return [0]
    else:
        for i in range(2, n):
            prox = fibonacci[i-1] + fibonacci [i-2]
            fibonacci.append(prox)
        return fibonacci
    
def main():
    numero = int(input())
    print(f_fibonacci(numero))

    return 0 

main()
