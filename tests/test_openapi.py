"""odds/openapi.json debe coincidir con la especificación que genera la aplicación (BE-08)."""

import json
from pathlib import Path

from app.main import app

RAIZ = Path(__file__).resolve().parent.parent


def test_odds_openapi_coincide_con_la_aplicacion():
    guardado = json.loads((RAIZ / "odds" / "openapi.json").read_text(encoding="utf-8"))

    assert guardado == app.openapi(), (
        "odds/openapi.json está desactualizado: ejecuta `python scripts/exportar_openapi.py`"
    )
