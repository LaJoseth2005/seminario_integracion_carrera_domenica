# app/main.py
from fastapi import FastAPI, APIRouter
from pydantic import BaseModel


router = APIRouter()

class Mensaje(BaseModel):
    texto: str
    prioridad: int = 1
    campo_interno: str

@router.get("/")
def read_root() -> dict[str, str]:
    return {
        "mensaje": "Hola desde FastAPI + uv",
        "autor": "Domenica J Carrera Z",
        "Version": "0.1.0"}

@router.get("/domenica")
def endpoint_domenica() -> Mensaje:
    return Mensaje(texto="Hola", campo_interno="desde domenica link")

@router.get("/carrera", response_model=Mensaje)
def endpoint_carrera():
    return {"texto": "Hola Domenica", 
            "prioridad": 5, 
            "campo_interno": "imprime desde endpoint carrera"}

@router.get("/campo-extra", response_model=Mensaje)
def endpoint_campo_extra():
    return {"texto": "Hola Domenica", 
            "prioridad": 5, 
            "campo_interno": "si debe salir incluido en el modelo", 
            "campo_extra": "no debería salir"}