# Kiku's Motors API (FastAPI + Clean Architecture)

Versión mp de `fastapi-shopapi`: la tienda pasa a ser la renta de vehículos de **Kiku's Motors**.

## Cómo correrlo

```bash
cp .env.example .env          # y cambia SECRET_KEY
uv sync
uv run uvicorn app.main:app --reload
uv run pytest
```

## Mapa de la base → mp

| shopapi (base)        | kikus motors (mp)          |
|-----------------------|----------------------------|
| `Product`             | `Vehiculo` (precio por día, unidades disponibles) |
| `Category`            | `Categoria` (sedán, SUV, camioneta, van, moto)    |
| `Order` / `OrderItem` | `Reserva` / `ItemReserva` (días × tarifa por día) |
| `User`                | `Usuario` (cliente de la tienda)                  |
| `BlacklistedToken`    | `TokenRevocado`                                   |
| `PasswordResetToken`  | `TokenRecuperacion`                               |
