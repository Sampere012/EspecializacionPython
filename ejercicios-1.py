# Ejercicio 1
costo = float(input("Dame el costo de una comida: "))
propina_porcentaje = float(input("Porcentaje de propina que desea dejar: "))

# monto de la propina y total a pagar (costo + propina).
tasa_propina = propina_porcentaje / 100
monto_propina = costo * tasa_propina
total_a_pagar = costo + monto_propina 
print(f"Monto de la propina: {monto_propina:.2f}")
print(f"Total a pagar: {total_a_pagar:.2f}")

# Ejercicio 2
temperatura = float(input("Dame temperatura en grados Celsius: "))
fahrenheit = temperatura * 9/5 + 32
# print(f"La temperatura de C: {temperatura} en Fahrenheit es de: {fahrenheit}")
print(f"{temperatura}°C equivalen a {fahrenheit:.2f}°F")

# Ejercicio 3
edad = int(input("Cual es tu edad: "))
altura = float(input("Cual es tu altura: "))
nombre = input("Cual es tu nombre: ")
print(f"La variable [edad] es de tipo: {type(edad)} y su valor es: {edad}")
print(f"La variable [altura] es de tipo: {type(altura)} y su valor es: {altura}")
print(f"La variable [nombre] es de tipo: {type(nombre)} y su valor es: {nombre}")

# Ejercicio 4
# print(5 + "5")
# TypeError: unsupported operand type(s) for +: 'int' and 'str'
print(5 + int("5"))