"""Carga las conversaciones ficticias de Luis en la base (BE-07b, HU-20).

Uso (desde la raíz del repositorio):
    python scripts/cargar_datos_ficticios.py

Es idempotente: cada mensaje tiene su identificador de evento y los ya cargados se omiten.
"""

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from sqlalchemy import Engine  # noqa: E402

from app.db import crear_motor, crear_tablas  # noqa: E402
from app.repositorios.mensajes import buscar_mensaje_por_evento, guardar_mensaje  # noqa: E402
from app.repositorios.usuarios import crear_cuentas_demo  # noqa: E402

RUTA_DATOS = RAIZ / "data" / "conversaciones_luis.json"


def fecha_del_mensaje(hoy, dias_atras: int, hora: str, zona: ZoneInfo) -> datetime:
    """Convierte 'dias_atras' y 'hora' (hora local) en un datetime con zona horaria."""
    dia = hoy - timedelta(days=dias_atras)
    horas, minutos = (int(parte) for parte in hora.split(":"))
    return datetime(dia.year, dia.month, dia.day, horas, minutos, tzinfo=zona)


def cargar_desde_archivo(motor: Engine, ruta: Path = RUTA_DATOS, hoy=None) -> int:
    """Guarda los mensajes que aún no están en la base y devuelve cuántos se guardaron."""
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    zona = ZoneInfo(datos["zona_horaria"])
    hoy = hoy or datetime.now(zona).date()
    usuario_id = datos["usuario_id"]
    guardados = 0
    crear_tablas(motor)
    with motor.begin() as conexion:
        crear_cuentas_demo(conexion)
        for mensaje in datos["mensajes"]:
            if buscar_mensaje_por_evento(conexion, usuario_id, mensaje["id"]) is not None:
                continue
            guardar_mensaje(
                conexion,
                usuario_id,
                mensaje["autor"],
                mensaje["tipo"],
                mensaje["texto"],
                fecha_del_mensaje(hoy, mensaje["dias_atras"], mensaje["hora"], zona),
                mensaje["id"],
            )
            guardados += 1
    return guardados


if __name__ == "__main__":
    cantidad = cargar_desde_archivo(crear_motor())
    print(f"Se cargaron {cantidad} mensajes ficticios de Luis.")
