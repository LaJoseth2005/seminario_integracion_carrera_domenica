# tests/test_password_reset.py
def _register(client, username="ana", email="ana@test.com", password="clave12345"):
    return client.post(
        "/api/auth/register/",
        json={
            "username": username,
            "email": email,
            "password": password,
            "password2": password,
        },
    )


def test_request_reset_email_existente_incluye_link_en_debug(client):
    _register(client)
    response = client.post("/api/auth/password-reset/", json={"email": "ana@test.com"})
    assert response.status_code == 200
    body = response.json()
    assert body["detail"] == "Si el correo está registrado, recibirás un enlace para restablecer tu contraseña."
    assert "reset_link_dev_only" in body


def test_request_reset_email_inexistente_mismo_mensaje(client):
    response = client.post("/api/auth/password-reset/", json={"email": "nadie@test.com"})
    assert response.status_code == 200
    body = response.json()
    assert body["detail"] == "Si el correo está registrado, recibirás un enlace para restablecer tu contraseña."
    assert "reset_link_dev_only" not in body


def _extraer_uid_token(reset_link: str) -> tuple[str, str]:
    query = reset_link.split("?", 1)[1]
    partes = dict(p.split("=", 1) for p in query.split("&"))
    return partes["uid"], partes["token"]


def test_flujo_completo_confirmar_y_login_con_password_nueva(client):
    _register(client)
    solicitud = client.post("/api/auth/password-reset/", json={"email": "ana@test.com"})
    uid, token = _extraer_uid_token(solicitud.json()["reset_link_dev_only"])

    confirm = client.post(
        "/api/auth/password-reset/confirm/",
        json={"uid": uid, "token": token, "new_password": "nueva12345", "new_password2": "nueva12345"},
    )
    assert confirm.status_code == 200
    assert confirm.json() == {"detail": "Contraseña actualizada correctamente."}

    login_viejo = client.post("/api/auth/login/", json={"username": "ana", "password": "clave12345"})
    assert login_viejo.status_code == 401

    login_nuevo = client.post("/api/auth/login/", json={"username": "ana", "password": "nueva12345"})
    assert login_nuevo.status_code == 200


def test_confirm_token_reusado_falla(client):
    _register(client)
    solicitud = client.post("/api/auth/password-reset/", json={"email": "ana@test.com"})
    uid, token = _extraer_uid_token(solicitud.json()["reset_link_dev_only"])
    payload = {"uid": uid, "token": token, "new_password": "nueva12345", "new_password2": "nueva12345"}

    primero = client.post("/api/auth/password-reset/confirm/", json=payload)
    assert primero.status_code == 200

    segundo = client.post("/api/auth/password-reset/confirm/", json=payload)
    assert segundo.status_code == 400
    assert segundo.json() == {"token": ["Token is invalid or expired."]}


def test_confirm_password_corta(client):
    response = client.post(
        "/api/auth/password-reset/confirm/",
        json={"uid": "AQ", "token": "x", "new_password": "corta", "new_password2": "corta"},
    )
    assert response.status_code == 400
    assert response.json() == {"new_password": ["Ensure this field has at least 8 characters."]}


def test_confirm_passwords_no_coinciden(client):
    _register(client)
    solicitud = client.post("/api/auth/password-reset/", json={"email": "ana@test.com"})
    uid, token = _extraer_uid_token(solicitud.json()["reset_link_dev_only"])

    response = client.post(
        "/api/auth/password-reset/confirm/",
        json={"uid": uid, "token": token, "new_password": "nueva12345", "new_password2": "otra12345"},
    )
    assert response.status_code == 400
    assert response.json() == {"new_password2": ["Passwords do not match."]}
