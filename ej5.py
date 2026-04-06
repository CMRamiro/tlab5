import random
numero = random.randint(0,10)
intentos = 0
while True:
    intento = int(input("Saca el numero del 1 al 10:"))
    intentos +=1
    if intento < numero:
        print("Es mas grande")
    elif intento > numero:
        print("Es mas pequeño")
    else:
        print(f"Le pegaste, el numero era : {numero}")
        print(f"Y lo hiciste en {intentos} intentos")
        break