import os
from pathlib import Path


def cargar_env(ruta=".env"):
    env_path = Path(ruta)
    if not env_path.exists():
        return

    for linea in env_path.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue

        clave, valor = linea.split("=", 1)
        os.environ.setdefault(clave.strip(), valor.strip().strip('"').strip("'"))


def get_mongo_uri():
    cargar_env()
    uri = os.getenv("MONGO_URI")

    if not uri:
        raise ValueError("Falta configurar la variable de entorno MONGO_URI")

    return uri