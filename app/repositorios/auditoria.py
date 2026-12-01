"""Repositorio de la auditoría de respuestas (BE-06, HU-19).

Cada función recibe la conexión y la transacción la abre quien llama.
"""

from datetime import datetime, timezone

from sqlalchemy import insert
from sqlalchemy.engine import Connection

from app.db import auditoria
from app.services.almacen import ahora

NIVELES_RIESGO = ("ninguno", "alto")


def registrar_respuesta(
    conexion: Connection,
    usuario_id: str,
    riesgo: str,
    fragmentos: list[str],
    creado_en: datetime | None = None,
) -> None:
    """Guarda la revisión de riesgo y los fragmentos que usó una respuesta.

    Rechaza niveles de riesgo desconocidos. Sin fecha usa la hora actual, en UTC.
    """
    if riesgo not in NIVELES_RIESGO:
        raise ValueError(f"Nivel de riesgo no soportado: {riesgo}")
    conexion.execute(
        insert(auditoria).values(
            usuario_id=usuario_id,
            riesgo=riesgo,
            fragmentos=list(fragmentos),
            creado_en=creado_en or ahora(),
        )
    )
