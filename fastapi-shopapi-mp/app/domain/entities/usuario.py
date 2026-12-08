# app/domain/entities/usuario.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Usuario:
    """Entidad de dominio: cliente o personal de Kiku's Motors. No sabe nada
    de SQLAlchemy, Pydantic ni de dónde se sirven los archivos de media — eso
    es un detalle de infraestructura, no una regla de negocio.
    """

    id: int | None
    nombre_usuario: str
    correo: str
    clave_hash: str
    nombre: str = ""
    apellido: str = ""
    es_staff: bool = False
    activo: bool = True
    fecha_registro: datetime | None = None
    avatar: str | None = None
