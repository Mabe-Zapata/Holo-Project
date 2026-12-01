"""Auditoría de respuestas: riesgo y fragmentos guardados (BE-06, HU-19)."""

from datetime import datetime, timezone

import pytest
from sqlalchemy import select

from app.db import auditoria, crear_tablas
from app.repositorios.auditoria import registrar_respuesta
from app.repositorios.usuarios import crear_cuentas_demo
from tests.conftest import crear_motor_pruebas

INICIO = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)


@pytest.fixture
def conexion():
    motor = crear_motor_pruebas()
    crear_tablas(motor)
    with motor.begin() as conexion_activa:
        crear_cuentas_demo(conexion_activa)
        yield conexion_activa
    motor.dispose()


def filas(conexion):
    return conexion.execute(select(auditoria).order_by(auditoria.c.id)).all()


def test_guarda_riesgo_y_fragmentos(conexion):
    registrar_respuesta(conexion, "ana", "ninguno", ["frag-1", "frag-2"], INICIO)

    fila = filas(conexion)[0]
    assert (fila.usuario_id, fila.riesgo) == ("ana", "ninguno")
    assert fila.fragmentos == ["frag-1", "frag-2"]
    assert fila.creado_en.replace(tzinfo=timezone.utc) == INICIO


def test_acepta_lista_vacia_de_fragmentos(conexion):
    registrar_respuesta(conexion, "luis", "alto", [], INICIO)

    assert filas(conexion)[0].fragmentos == []


def test_sin_fecha_usa_la_hora_actual(conexion):
    registrar_respuesta(conexion, "ana", "ninguno", [])

    assert filas(conexion)[0].creado_en is not None


def test_rechaza_nivel_de_riesgo_desconocido(conexion):
    with pytest.raises(ValueError, match="Nivel de riesgo no soportado"):
        registrar_respuesta(conexion, "ana", "medio", [], INICIO)

    assert filas(conexion) == []
