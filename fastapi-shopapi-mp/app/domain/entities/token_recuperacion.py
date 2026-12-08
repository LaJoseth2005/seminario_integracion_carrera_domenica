# app/domain/entities/token_recuperacion.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class TokenRecuperacion:
    id: int | None
    usuario_id: int
    token_hash: str
    expira_en: datetime
    creado_en: datetime | None = None
    usado_en: datetime | None = None

    def es_valido(self, ahora: datetime) -> bool:
        return self.usado_en is None and self.expira_en > ahora
