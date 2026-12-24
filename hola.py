








# print("Hola, mundo")

# Variables
edad = 37
salario = 12000.00
nombre = "Ada"
alternado = not True

# Verificar tipo de datos de las variables
print("Verificar tipo de datos de las variables")
print("edad es entero:",       type(edad) == int)
print("salario es flotante:",  type(salario) == float)
print("nombre es cadena:",     type(nombre) == str)
print("alternado es booleano:",type(alternado) == bool)

nombre = input("¿Cómo te llamas? ") or "usuario"
print("Hola,", nombre)

