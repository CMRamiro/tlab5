#Calculadora de índice de masa corporal (IMC):

peso = float(input("Pone tu peso :"))
altura = float(input("Pone tu altura :"))

imc = peso / altura*altura

if imc < 18.5:
    categoria = "Talle S"

if imc < 25:
    categoria = "Talle M"

if imc < 30:
    categoria = "Talle L"

else:
    categoria = "Talle XL"
    
print("Su imc es",imc, "y su categoria es",categoria)