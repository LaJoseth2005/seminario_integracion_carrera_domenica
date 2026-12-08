# app/presentation/api/routers/debug.py
from datetime import datetime, timezone

from fastapi import APIRouter

from app.presentation.api.schemas.usuario import UsuarioOut

router = APIRouter(tags=["debug"])


@router.get("/_debug/clientes-muestra/", response_model=UsuarioOut)
def cliente_muestra() -> UsuarioOut:
    print("\n--- Cliente de muestra de Kiku's Motors ---")
    return UsuarioOut(
        id=999,
        nombre_usuario="cliente_demo",
        correo="demo@kikusmotors.test",
        nombre="Domenica",
        apellido="Torres",
        es_staff=False,
        activo=True,
        fecha_registro=datetime.now(timezone.utc),
    )
