def test_create_client_duplicate_phone(client):
    payload = {
        "name": "Ivan Ivanov",
        "phone": "+79991234567",
    }

    # Создаём первого клиента
    response = client.post("/clients", json=payload)

    assert response.status_code == 201

    # Повторяем запрос с тем же телефоном
    duplicate_response = client.post("/clients", json=payload)

    assert duplicate_response.status_code == 409
    assert duplicate_response.json()["detail"] == (
        "Client with this phone already exists"
    )

def test_get_client_by_phone(client):
    create_response = client.post(
        "/clients",
        json={
            "name": "Alex Smith",
            "phone": "+79991234570",
        },
    )

    assert create_response.status_code == 201

    response = client.get(
        "/clients",
        params={"phone": "+79991234570"},
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Alex Smith"
    assert response.json()["phone"] == "+79991234570"