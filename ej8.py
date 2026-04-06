import string
import random

largo = int(input("Pone el largo de tu contrasena:"))
caracteres = string.ascii_letters + string.digits + string.punctuation

contrasena = ""

for i in range(largo):
    contrasena += random.choice(caracteres)
    
print("La contrasena es:", contrasena)