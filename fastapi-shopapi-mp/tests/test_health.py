# tests/test_health.py
def test_health_check(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0"}


def test_debug_cliente_muestra(client):
    response = client.get("/api/_debug/clientes-muestra/")
    assert response.status_code == 200
    body = response.json()
    assert body["nombre_usuario"] == "cliente_demo"
    assert "clave_hash" not in body
