#Generador de secuencia Fibonacci:
num = int(input("pone un numero :"))
a,b = 0, 1
for i in range(num):
    print(a, end=" ")
    a, b = b, a + b