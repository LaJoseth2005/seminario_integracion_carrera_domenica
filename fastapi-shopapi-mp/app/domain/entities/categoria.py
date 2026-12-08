# app/domain/entities/categoria.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Categoria:
    id: int | None
    nombre: str          # Sedán, SUV, Camioneta, Van, Moto
    slug: str
    descripcion: str = ""
    activa: bool = True
    creada_en: datetime | None = None
