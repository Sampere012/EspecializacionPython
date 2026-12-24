import json
from pathlib import Path

datos = {"nombre": "Ada", "edad": 37, "lenguajes": ["Python", "Rust"]}

ruta = Path("datos") / "usuario.json"  # el operador / une rutas

# escribir
with open(ruta.absolute(), "w", encoding="utf-8") as f:
    json.dump(datos, f, ensure_ascii=False, indent=2)

# leer
with open(ruta.absolute(), encoding="utf-8") as f:
    cargado:dict = json.load(f)
    for k, v in cargado.items():
        print(k)
        print("_"*2, v)