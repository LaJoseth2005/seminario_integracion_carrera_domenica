# app/main.py
from fastapi import FastAPI

from routers.hello_world import router
from routers.reservas_router import reservas_router

print("\n--- Kiku's Motors API: iniciando servidor ---")

app = FastAPI(title="Kiku's Motors API - Alquiler de Vehículos")

app.include_router(router)
app.include_router(reservas_router)
