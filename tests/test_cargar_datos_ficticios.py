"""Carga de las conversaciones ficticias de Luis en la base (BE-07b, HU-20)."""

import json
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

import pytest
from sqlalchemy import select

from app.db import mensajes
from app.repositorios.mensajes import listar_mensajes
from scripts.cargar_datos_ficticios import RUTA_DATOS, cargar_desde_archivo, fecha_del_mensaje
from tests.conftest import crear_motor_pruebas

HOY = date(2026, 11, 26)
ZONA = ZoneInfo("America/Guayaquil")


@pytest.fixture
def motor():
    motor_activo = crear_motor_pruebas()
    yield motor_activo
    motor_activo.dispose()


def test_convierte_dias_atras_y_hora_local_a_utc():
    fecha = fecha_del_mensaje(HOY, 1, "20:10", ZONA)

    # America/Guayaquil es UTC-5 sin horario de verano: 20:10 local son 01:10 UTC del día siguiente.
    assert fecha.astimezone(timezone.utc) == datetime(2026, 11, 26, 1, 10, tzinfo=timezone.utc)


def test_carga_todos_los_mensajes_del_archivo(motor):
    esperados = len(json.loads(RUTA_DATOS.read_text(encoding="utf-8"))["mensajes"])

    cantidad = cargar_desde_archivo(motor, hoy=HOY)

    assert cantidad == esperados
    with motor.begin() as conexion:
        assert len(listar_mensajes(conexion, "luis")) == esperados


def test_volver_a_ejecutar_no_duplica(motor):
    cargar_desde_archivo(motor, hoy=HOY)

    assert cargar_desde_archivo(motor, hoy=HOY) == 0
    with motor.begin() as conexion:
        total = conexion.execute(select(mensajes).where(mensajes.c.usuario_id == "luis")).all()
    assert len(total) == len(json.loads(RUTA_DATOS.read_text(encoding="utf-8"))["mensajes"])
