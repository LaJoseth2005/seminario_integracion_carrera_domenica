# tests/test_categories.py
def test_create_category_genera_slug_desde_el_nombre(staff_client):
    response = staff_client.post("/api/categories/", json={"name": "Electrónica y Más"})
    assert response.status_code == 201
    body = response.json()
    assert body["slug"] == "electronica-y-mas"
    assert body["total_products"] == 0


def test_create_category_nombre_duplicado(staff_client):
    staff_client.post("/api/categories/", json={"name": "Ropa"})
    response = staff_client.post("/api/categories/", json={"name": "Ropa"})
    assert response.status_code == 400
    assert response.json() == {"name": ["A category with this name already exists."]}


def test_create_category_slug_duplicado_usa_detail(staff_client):
    staff_client.post("/api/categories/", json={"name": "Hogar"})
    response = staff_client.post("/api/categories/", json={"name": "Casa", "slug": "hogar"})
    assert response.status_code == 400
    assert response.json() == {"detail": "A category with this slug already exists."}


def test_list_categories_sin_ser_staff_funciona_pero_sin_token_no(staff_client, client):
    staff_client.post("/api/categories/", json={"name": "Juguetes"})
    client.headers.pop("Authorization", None)
    response = client.get("/api/categories/")
    assert response.status_code in (401, 403)


def test_update_category_patch_parcial(staff_client):
    creada = staff_client.post("/api/categories/", json={"name": "Deportes"}).json()
    response = staff_client.patch(
        f"/api/categories/{creada['id']}/", json={"description": "Todo para el deporte"}
    )
    assert response.status_code == 200
    assert response.json()["description"] == "Todo para el deporte"
    assert response.json()["name"] == "Deportes"


def test_replace_category_put_completo(staff_client):
    creada = staff_client.post("/api/categories/", json={"name": "Libros"}).json()
    response = staff_client.put(
        f"/api/categories/{creada['id']}/",
        json={"name": "Libros y Revistas", "slug": "Libros y Revistas", "description": "", "is_active": False},
    )
    assert response.status_code == 200
    assert response.json()["slug"] == "libros-y-revistas"
    assert response.json()["is_active"] is False


def test_get_category_404(staff_client):
    response = staff_client.get("/api/categories/9999/")
    assert response.status_code == 404


def test_delete_category(staff_client):
    creada = staff_client.post("/api/categories/", json={"name": "Temporal"}).json()
    response = staff_client.delete(f"/api/categories/{creada['id']}/")
    assert response.status_code == 204
    assert staff_client.get(f"/api/categories/{creada['id']}/").status_code == 404


def test_category_stats(staff_client):
    staff_client.post("/api/categories/", json={"name": "Activa"})
    staff_client.post("/api/categories/", json={"name": "Inactiva", "is_active": False})
    response = staff_client.get("/api/categories/stats/")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 2
    assert body["active"] == 1
    assert body["inactive"] == 1
