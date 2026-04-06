import re
contrasena = input("Pone la contrasena :")
valido = True

if len(password) < 8:
    valida = False
if not re.search("[a-z]", contrasena):
    valida = False
if not re.search("[A-Z]", contrasena):
    valida = False
if not re.search("[0-9]", contrasena):
    valida = False
if not re.search("[!@#$%^&*]", contrasena):
    valida = False
if valida :
    print("La contrasena es valida")
else:
     print("La contrasena no es valida")