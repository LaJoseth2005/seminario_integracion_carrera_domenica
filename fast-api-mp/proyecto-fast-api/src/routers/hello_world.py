# routers/hello_world.py
from fastapi import FastAPI, APIRouter
from pydantic import BaseModel


router = APIRouter()

class AvisoCliente(BaseModel):
    texto: str
    prioridad: int = 1
    campo_interno: str

@router.get("/")
def read_root() -> dict[str, str]:
    print("\n--- Bienvenida: GET / ---")
    return {
        "mensaje": "Bienvenido a Kiku's Motors API (FastAPI + uv)",
        "autor": "Domenica J Carrera Z",
        "Version": "0.1.0"}

@router.get("/cliente")
def endpoint_cliente() -> AvisoCliente:
    print("\n--- Aviso para el cliente: GET /cliente ---")
    return AvisoCliente(texto="Hola cliente de Kiku's Motors", campo_interno="desde el link de cliente")

@router.get("/sucursal", response_model=AvisoCliente)
def endpoint_sucursal():
    print("\n--- Aviso de la sucursal: GET /sucursal ---")
    return {"texto": "Bienvenido a la sucursal de Quito", 
            "prioridad": 5, 
            "campo_interno": "imprime desde el endpoint de sucursal"}

@router.get("/campo-extra", response_model=AvisoCliente)
def endpoint_campo_extra():
    print("\n--- Campo extra filtrado por response_model: GET /campo-extra ---")
    return {"texto": "Bienvenido a la sucursal de Quito", 
            "prioridad": 5, 
            "campo_interno": "si debe salir incluido en el modelo", 
            "campo_extra": "no debería salir"}
