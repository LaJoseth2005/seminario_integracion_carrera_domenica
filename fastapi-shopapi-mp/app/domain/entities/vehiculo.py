# app/domain/entities/vehiculo.py
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.entities.categoria import Categoria

IVA = Decimal("0.15")


@dataclass
class Vehiculo:
    id: int | None
    modelo: str
    precio_dia: Decimal
    categoria_id: int
    descripcion: str = ""
    unidades: int = 0          # unidades disponibles para rentar
    activo: bool = True        # False = en taller
    imagen: str | None = None
    categoria: Categoria | None = None
    creado_en: datetime | None = None
    actualizado_en: datetime | None = None

    @property
    def precio_dia_con_iva(self) -> float:
        """Regla de negocio: IVA del 15 % sobre la tarifa por día."""
        return float(round(self.precio_dia * (1 + IVA), 2))

    @property
    def disponible(self) -> bool:
        return self.unidades > 0
