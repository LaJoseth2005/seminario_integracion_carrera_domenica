# Kiku's Motors API

API de **alquiler de vehículos** hecha con FastAPI + uv.

## Cómo ejecutarla

```bash
uv sync
uv run fastapi dev src/main.py
```

Luego abre la documentación interactiva en http://127.0.0.1:8000/docs

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Bienvenida |
| GET | `/cliente` | Aviso para el cliente |
| GET | `/sucursal` | Aviso de la sucursal (usa `response_model`) |
| GET | `/campo-extra` | Muestra cómo `response_model` filtra campos extra |
| POST | `/reservas` | Crear una reserva |
| GET | `/reservas` | Listar reservas |
| GET | `/reservas/{id}` | Consultar una reserva |
| PATCH | `/reservas/{id}` | Actualizar una reserva |
| DELETE | `/reservas/{id}` | Cancelar una reserva |
| POST | `/reservas/desde-modelo` | Crear una reserva y devolverla validada |
| GET | `/reservas/{id}/raw-vs-validated` | Compara el dato crudo con el validado |
