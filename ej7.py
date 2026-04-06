precio = float(input("Pone el precio del producto:"))
descuento = float(input("Pone el porcentaje de descuento:"))
preciocondesc = precio - (precio * descuento / 100)
print("El precio final con descuento es :", preciocondesc)
