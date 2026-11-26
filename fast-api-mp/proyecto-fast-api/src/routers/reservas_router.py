from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

reservas_router = APIRouter()


class ReservaCreate(BaseModel):
    """Lo que el cliente envía para crear una reserva. Sin id: lo asigna el servidor."""
    cliente: str = Field(min_length=3, max_length=100)
    notas: str | None = None
    vehiculo: str = "Toyota Yaris"
    servicios_extra: list[str] = Field(default_factory=list)


class ReservaRead(BaseModel):
    """Lo que el servidor expone al leer una reserva. Incluye campos calculados por el servidor."""
    id: int
    cliente: str
    notas: str | None
    vehiculo: str
    servicios_extra: list[str]
    entregado: bool


class ReservaUpdate(BaseModel):
    """Lo que el cliente envía para actualizar. TODOS los campos son opcionales."""
    cliente: str | None = Field(default=None, min_length=3, max_length=100)
    notas: str | None = None
    vehiculo: str | None = None
    servicios_extra: list[str] | None = None
    entregado: bool | None = None


RESERVAS: list[dict] = [
    {
        "id": 1,
        "cliente": "Ana Paredes",
        "notas": None,
        "vehiculo": "Toyota Yaris",
        "servicios_extra": [],
        "entregado": False,
    },
    {
        "id": 2,
        "cliente": "Luis Andrade",
        "notas": None,
        "vehiculo": "Chevrolet D-Max",
        "servicios_extra": [],
        "entregado": False,
    },
]
SIGUIENTE_ID = 3



@reservas_router.post("/reservas", response_model=ReservaRead, status_code=201)
def create_reserva(reserva: ReservaCreate) -> dict:
    global SIGUIENTE_ID
    print(f"\n--- Crear reserva de {reserva.cliente} ---")
    nueva_reserva = {
        "id": SIGUIENTE_ID,
        "entregado": False,
        "notas_internas": "creado desde la API",
        **reserva.model_dump(),
    }
    RESERVAS.append(nueva_reserva)
    SIGUIENTE_ID += 1
    return nueva_reserva


@reservas_router.get("/reservas", response_model=list[ReservaRead])
def list_reservas() -> list[dict]:
    print("\n--- Listar reservas ---")
    return RESERVAS


@reservas_router.patch("/reservas/{reserva_id}", response_model=ReservaRead)
def update_reserva(reserva_id: int, update: ReservaUpdate) -> dict:
    print(f"\n--- Actualizar reserva #{reserva_id} ---")
    for reserva in RESERVAS:
        if reserva["id"] == reserva_id:
            changes = update.model_dump(exclude_unset=True)
            reserva.update(changes)
            return reserva
    raise HTTPException(status_code=404, detail="Reserva no encontrada")


@reservas_router.post("/reservas/desde-modelo")
def create_from_model(reserva: ReservaCreate) -> dict:
    global SIGUIENTE_ID
    print(f"\n--- Crear reserva desde el modelo: {reserva.cliente} ---")
    data = reserva.model_dump()
    nueva_reserva = {"id": SIGUIENTE_ID, "entregado": False, **data}
    SIGUIENTE_ID += 1
    RESERVAS.append(nueva_reserva)

    validated = ReservaRead.model_validate(nueva_reserva)
    return validated.model_dump()


@reservas_router.get("/reservas/{reserva_id}/raw-vs-validated")
def compare_raw_validated(reserva_id: int) -> dict:
    print(f"\n--- Comparar datos crudos vs validados de la reserva #{reserva_id} ---")
    raw = next((r for r in RESERVAS if r["id"] == reserva_id), None)
    if raw is None:
        return {"error": "no encontrada"}

    validated = ReservaRead.model_validate(raw)

    return {
        "raw_dict": raw,
        "validated_model_dump": validated.model_dump(),
        "validated_model_dump_json": validated.model_dump_json(),
    }


@reservas_router.delete("/reservas/{reserva_id}", status_code=204)
def delete_reserva(reserva_id: int) -> None:
    print(f"\n--- Cancelar reserva #{reserva_id} ---")
    for index, reserva in enumerate(RESERVAS):
        if reserva["id"] == reserva_id:
            RESERVAS.pop(index)
            return
    raise HTTPException(status_code=404, detail="Reserva no encontrada")


@reservas_router.get("/reservas/{reserva_id}", response_model=ReservaRead)
def get_reserva(reserva_id: int) -> dict:
    print(f"\n--- Consultar reserva #{reserva_id} ---")
    for reserva in RESERVAS:
        if reserva["id"] == reserva_id:
            return reserva
    raise HTTPException(status_code=404, detail="Reserva no encontrada")
