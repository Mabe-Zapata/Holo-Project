"""Formato único de errores de la API (BE-14).

Todo error responde {"error": {"codigo": ..., "mensaje": ...}}, también los 422 de validación
y los 500 inesperados. El detalle técnico se registra, pero no se envía al cliente.
"""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as ErrorHttp

registro = logging.getLogger(__name__)

CODIGOS = {
    400: "solicitud_invalida",
    401: "no_autenticado",
    403: "prohibido",
    404: "no_encontrado",
    422: "validacion_fallida",
    500: "error_interno",
    501: "no_implementado",
}
MENSAJE_INTERNO = "Ocurrió un error inesperado. Intenta de nuevo."


def _error(estado: int, codigo: str, mensaje: str) -> JSONResponse:
    return JSONResponse(
        status_code=estado, content={"error": {"codigo": codigo, "mensaje": mensaje}}
    )


async def _manejar_http(_: Request, excepcion: ErrorHttp) -> JSONResponse:
    codigo = CODIGOS.get(excepcion.status_code, "error")
    return _error(excepcion.status_code, codigo, str(excepcion.detail))


async def _manejar_validacion(_: Request, excepcion: RequestValidationError) -> JSONResponse:
    partes = [f"{e['loc'][-1]}: {e['msg']}" for e in excepcion.errors() if e.get("loc")]
    mensaje = "; ".join(partes) or "Los datos enviados no son válidos."
    return _error(422, CODIGOS[422], mensaje)


async def _manejar_inesperado(_: Request, excepcion: Exception) -> JSONResponse:
    registro.error("Error no controlado", exc_info=excepcion)
    return _error(500, CODIGOS[500], MENSAJE_INTERNO)


def registrar_manejadores_de_errores(app: FastAPI) -> None:
    app.add_exception_handler(ErrorHttp, _manejar_http)
    app.add_exception_handler(RequestValidationError, _manejar_validacion)
    app.add_exception_handler(Exception, _manejar_inesperado)
