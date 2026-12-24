import csv

# leer
with open("datos/ventas.csv", encoding="utf-8", newline="") as f:
    lector = csv.DictReader(f)     # cada fila es un dict con los nombres de columna
    for fila in lector:
        print(fila["producto"], fila["total"])

# escribir
with open("datos/ventas.csv", "w", encoding="utf-8", newline="") as f:
    escritor = csv.DictWriter(f, fieldnames=["producto", "total"])
    escritor.writeheader()
    escritor.writerow({"producto": "manzana", "total": 5000})