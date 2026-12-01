"""Formato único de errores: {"error": {"codigo", "mensaje"}} en toda la API (BE-14)."""

from fastapi.testclient import TestClient

from app.api.errores import MENSAJE_INTERNO
from app.main import crear_app
from tests.conftest import cabecera


def assert_forma_de_error(respuesta, estado: int, codigo: str):
    cuerpo = respuesta.json()
    assert respuesta.status_code == estado
    assert set(cuerpo) == {"error"}
    assert set(cuerpo["error"]) == {"codigo", "mensaje"}
    assert cuerpo["error"]["codigo"] == codigo
    assert isinstance(cuerpo["error"]["mensaje"], str) and cuerpo["error"]["mensaje"]


def test_401_cuenta_desconocida(cliente):
    respuesta = cliente.get("/tratante/paciente", headers=cabecera("nadie"))

    assert_forma_de_error(respuesta, 401, "no_autenticado")


def test_403_sin_permiso(cliente):
    respuesta = cliente.get("/tratante/paciente", headers=cabecera("ana"))

    assert_forma_de_error(respuesta, 403, "prohibido")


def test_422_validacion_incluye_el_campo(cliente):
    respuesta = cliente.post("/chat", json={"texto": ""}, headers=cabecera("ana"))

    assert_forma_de_error(respuesta, 422, "validacion_fallida")
    assert respuesta.json()["error"]["mensaje"].startswith("texto:")


def test_500_no_expone_el_detalle_tecnico():
    app = crear_app()

    @app.get("/prueba-de-fallo")
    def fallar():
        raise RuntimeError("detalle interno que no debe salir")

    # Sin "with": no se ejecuta el ciclo de vida, que necesita la base.
    respuesta = TestClient(app, raise_server_exceptions=False).get("/prueba-de-fallo")

    assert_forma_de_error(respuesta, 500, "error_interno")
    assert respuesta.json()["error"]["mensaje"] == MENSAJE_INTERNO
    assert "detalle interno" not in respuesta.text
