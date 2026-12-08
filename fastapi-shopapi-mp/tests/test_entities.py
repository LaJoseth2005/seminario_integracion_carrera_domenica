# tests/test_entities.py
from decimal import Decimal

from app.domain.entities.reserva import ItemReserva, Reserva
from app.domain.entities.vehiculo import Vehiculo


def test_vehiculo_precio_dia_con_iva():
    vehiculo = Vehiculo(id=1, modelo="Toyota Yaris", precio_dia=Decimal("10.00"), categoria_id=1)
    assert vehiculo.precio_dia_con_iva == 11.5


def test_vehiculo_disponible():
    assert Vehiculo(id=1, modelo="Kia Rio", precio_dia=Decimal("1"), categoria_id=1, unidades=0).disponible is False
    assert Vehiculo(id=1, modelo="Kia Rio", precio_dia=Decimal("1"), categoria_id=1, unidades=5).disponible is True


def test_reserva_recalcular_total_suma_items():
    reserva = Reserva(id=1, usuario_id=1)
    reserva.items = [
        ItemReserva(id=1, reserva_id=1, vehiculo_id=1, dias=2, tarifa_dia=Decimal("10.00")),
        ItemReserva(id=2, reserva_id=1, vehiculo_id=2, dias=1, tarifa_dia=Decimal("5.50")),
    ]
    reserva.recalcular_total()
    assert reserva.total == Decimal("25.50")
    assert reserva.num_items == 2


def test_reserva_buscar_item_por_vehiculo():
    reserva = Reserva(id=1, usuario_id=1)
    item = ItemReserva(id=1, reserva_id=1, vehiculo_id=42, dias=1, tarifa_dia=Decimal("1"))
    reserva.items = [item]
    assert reserva.buscar_item_por_vehiculo(42) is item
    assert reserva.buscar_item_por_vehiculo(99) is None


def test_item_reserva_subtotal():
    item = ItemReserva(id=1, reserva_id=1, vehiculo_id=1, dias=3, tarifa_dia=Decimal("4.00"))
    assert item.subtotal == 12.0
