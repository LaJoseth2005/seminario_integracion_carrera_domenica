# app/domain/entities/reserva.py
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from app.domain.entities.usuario import Usuario
from app.domain.entities.vehiculo import Vehiculo

ESTADOS_RESERVA = ["pendiente", "confirmada", "en_curso", "devuelta", "cancelada"]


@dataclass
class ItemReserva:
    id: int | None
    reserva_id: int | None
    vehiculo_id: int
    dias: int
    tarifa_dia: Decimal
    vehiculo: Vehiculo | None = None

    @property
    def subtotal(self) -> float:
        return float(self.tarifa_dia) * self.dias


@dataclass
class Reserva:
    id: int | None
    usuario_id: int
    estado: str = "pendiente"
    total: Decimal = Decimal("0")
    creada_en: datetime | None = None
    actualizada_en: datetime | None = None
    usuario: Usuario | None = None
    items: list[ItemReserva] = field(default_factory=list)

    @property
    def num_items(self) -> int:
        return len(self.items)

    def recalcular_total(self) -> None:
        """Regla de negocio: el total SIEMPRE se deriva de los ítems,
        nunca se acepta un total enviado por el cliente."""
        self.total = sum((item.tarifa_dia * item.dias for item in self.items), Decimal("0"))

    def buscar_item_por_vehiculo(self, vehiculo_id: int) -> ItemReserva | None:
        return next((item for item in self.items if item.vehiculo_id == vehiculo_id), None)
