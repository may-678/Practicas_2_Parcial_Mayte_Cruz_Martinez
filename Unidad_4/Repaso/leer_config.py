# [Mayte Cruz Martinez]
import json
from pathlib import Path

ruta = Path("config_practica.json")
ruta.write_text('{"curso": "Python", "nivel": 1}', encoding="utf-8")  # Ejercicio 9.1

texto = ruta.read_text(encoding="utf-8")
try:
    config = json.loads(texto)  # Ejercicio 9.2: solo esto en try
except json.JSONDecodeError:
    print("JSON inválido")
else:
    print(config["curso"])  # Python
    print(config["nivel"] + 1)  # 2