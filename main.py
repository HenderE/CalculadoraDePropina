# Pedimos nombre al usuario
nombre = input("\nIngresa tu nombre: ")

# Pedimos valor al usuario
precio = float(input("\nIngresa el valor de tu producto en USD: "))

# Calculamos el % de propina segun el valor
if precio < 20:
    porcentaje_propina = 0.10 
elif precio >= 20 and precio <= 50:
    porcentaje_propina = 0.15
else:
    porcentaje_propina = 0.20

# Calculamos la propina y total a pagar
propina = precio * porcentaje_propina

total_a_pagar = precio + propina

# Mostramos el resultado
print("==" * 11)
print("Resumen de la compra")
print("==" * 11)

print("Cliente: ", nombre)
print("Precio: ", precio)
print("Propina: ", propina)
print("Total a pagar: $",total_a_pagar)