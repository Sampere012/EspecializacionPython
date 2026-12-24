from pathlib import Path

ruta = Path("datos") / "archivo.txt"  # el operador / une rutas
print(ruta.exists())
print(ruta.absolute())  # "archivo.txt"
ruta.parent.mkdir(parents=True, exist_ok=True)  # crea directorios
contenido = ruta.read_text(encoding="utf-8")  # atajo: abre, lee y cierra
ruta.write_text("hola", encoding="utf-8")  # atajo: abre, escribe y cierra
