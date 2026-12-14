def test_cannot_buy_second_active_membership(client):
    # Создаём клиента
    client_response = client.post(
        "/clients",
        json={
            "name": "Alex Smith",
            "phone": "+79991234569",
        },
    )

    client_id = client_response.json()["id"]

    # Покупаем первый абонемент
    first_membership = client.post(
        f"/clients/{client_id}/memberships",
        json={"plan_id": 1},
    )

    assert first_membership.status_code == 201

    # Пытаемся купить второй абонемент
    second_membership = client.post(
        f"/clients/{client_id}/memberships",
        json={"plan_id": 2},
    )

    assert second_membership.status_code == 409
    assert second_membership.json()["detail"] == (
        "Client already has an active membership"
    )