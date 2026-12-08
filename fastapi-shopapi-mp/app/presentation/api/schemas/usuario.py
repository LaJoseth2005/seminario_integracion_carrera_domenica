# app/presentation/api/schemas/usuario.py
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UsuarioOut(BaseModel):
    id: int
    nombre_usuario: str
    correo: str
    nombre: str
    apellido: str
    es_staff: bool
    activo: bool
    fecha_registro: datetime

    model_config = ConfigDict(from_attributes=True)
