import json


# Ejercicio 4
def guardar_config(ruta: str, config: dict) -> None:
    try:
        with open(ruta, mode="w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
    except FileNotFoundError as err:
        print(f"error -> {err}")
    except json.JSONDecodeError as err:
        print(f"error -> {err}")


def cargar_config(ruta: str) -> dict:
    config: dict = {}
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError as err:
        print(f"error -> {err}")
    except json.JSONDecodeError as err:
        print(f"error -> {err}")

    return config

