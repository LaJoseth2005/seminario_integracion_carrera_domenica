# app/presentation/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.infrastructure.config import settings
from app.presentation.api.routers import debug, health

print("\n--- Iniciando la API de Kiku's Motors ---")

app = FastAPI(
    title="Kiku's Motors API (FastAPI edition)",
    description=(
        "API de la tienda de renta de vehículos Kiku's Motors. "
        "Pensada para ser consumida por apps React Native y Kotlin "
        "sin modificaciones del lado del cliente. "
        "Implementada con Clean Architecture (Uncle Bob): domain → "
        "application → infrastructure/presentation, con la regla de "
        "dependencia apuntando siempre hacia adentro."
    ),
    version="1.0.0",
    contact={"name": "Equipo Kiku's Motors", "email": "soporte@kikusmotors.dev"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(debug.router, prefix="/api")

settings.MEDIA_ROOT.mkdir(parents=True, exist_ok=True)
app.mount(settings.MEDIA_URL, StaticFiles(directory=settings.MEDIA_ROOT), name="media")
