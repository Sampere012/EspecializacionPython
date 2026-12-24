from .archivos import contar_lineas_y_palabras
from .csv_utils import total_por_producto
from .json_utils import cargar_config, guardar_config

if __name__ == "__main__":
    print(contar_lineas_y_palabras("datos/prueba.txt"))
    print(contar_lineas_y_palabras("datos/asd/prueba.txt"))

    config = {
        "usuarios": [
            {"nombre": "esamper", "edad": 27},
            {"nombre": "sampere", "edad": 25},
            {"nombre": "lmojena", "edad": 30},
        ],
    }
    guardar_config("datos/prueba.json", config)
    print(cargar_config("datos/prueba.json"))

    print(total_por_producto("datos/ventas.csv"))
