# Ejercicio 1
edad = int(input("Dame tu edad: "))

if edad < 0 or edad > 120:
    print("Edad invalida!")
elif edad < 18:
    print("Menor de edad!")
elif edad < 65:
    print("Adulto!")
else:
    print("Adulto mayor!")

# Ejercicio 2
num_entero = int(input("Dame un numero entero: "))
for i in range(1, 11):
    resultado = num_entero * i
    print(f"{num_entero} x {i} = {resultado}")

# Ejercicio 3
suma_acumulada = 0.0
while True:
    num_acumulativo = float(input("Dame un numero y 0 para salir: "))

    if num_acumulativo == 0:
        break

    suma_acumulada += num_acumulativo

print(f"La suma total: {suma_acumulada:.2f}")

# Ejercicio 4
frase = input("Dame una frase: ")
contador_vocales = 0
frase_minuscula = frase.lower()

for letra in frase_minuscula:
    if letra in "aeiouáéíóúü":
        contador_vocales += 1

print(f"La frase tiene {contador_vocales} vocales")