# tests/conftest.py
import os

# SECRET_KEY es obligatorio en Settings; para los tests usamos uno de prueba
os.environ.setdefault("SECRET_KEY", "clave-solo-para-tests")

import pytest
from fastapi.testclient import TestClient

from app.presentation.main import app


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)
