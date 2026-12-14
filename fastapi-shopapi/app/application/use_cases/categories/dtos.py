# app/application/use_cases/categories/dtos.py
from dataclasses import dataclass

from app.domain.entities.category import Category


@dataclass
class CategoryView:
    """Una categoría junto con su contador de productos activos. El
    contador no es un campo de la entidad, lo calcula el caso de uso."""

    category: Category
    total_products: int
