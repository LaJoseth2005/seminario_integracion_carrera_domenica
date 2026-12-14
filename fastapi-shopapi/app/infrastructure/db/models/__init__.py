# app/infrastructure/db/models/__init__.py
"""Modelos ORM de SQLAlchemy — detalle de infraestructura (Frameworks & Drivers).
No son las entidades de dominio: los mappers en
`app/infrastructure/persistence/mappers.py` traducen entre ambos mundos.

Cada modelo vive en su propio archivo. Este `__init__.py` los importa todos para que:
- `from app.infrastructure.db.models import UserModel` siga funcionando igual, y
- todos queden registrados en `Base.metadata` (lo necesitan Alembic y las
  relaciones que se declaran por nombre, p. ej. `relationship("ProductModel")`).
"""

from app.infrastructure.db.models.BlacklistedTokenModel import BlacklistedTokenModel
from app.infrastructure.db.models.CategoryModel import CategoryModel
from app.infrastructure.db.models.OrderItemModel import OrderItemModel
from app.infrastructure.db.models.OrderModel import OrderModel
from app.infrastructure.db.models.PasswordResetTokenModel import PasswordResetTokenModel
from app.infrastructure.db.models.ProductModel import ProductModel
from app.infrastructure.db.models.UserModel import UserModel

__all__ = [
    "UserModel",
    "CategoryModel",
    "ProductModel",
    "OrderModel",
    "OrderItemModel",
    "PasswordResetTokenModel",
    "BlacklistedTokenModel",
]
