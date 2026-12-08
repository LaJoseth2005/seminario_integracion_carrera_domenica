# app/domain/entities/token_revocado.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class TokenRevocado:
    id: int | None
    jti: str
    revocado_en: datetime | None = None
