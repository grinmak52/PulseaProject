def test_visit_membership_exhausted(client):
    # 1. Создаём клиента
    client_response = client.post(
        "/clients",
        json={
            "name": "Ivan Ivanov",
            "phone": "+79991234567",
        },
    )

    assert client_response.status_code == 201
    client_id = client_response.json()["id"]

    # 2. Покупаем разовый абонемент (1 занятие)
    membership_response = client.post(
        f"/clients/{client_id}/memberships",
        json={"plan_id": 1},
    )

    assert membership_response.status_code == 201
    assert membership_response.json()["remaining_sessions"] == 1

    # 3. Используем единственное занятие
    first_visit = client.post(
        f"/clients/{client_id}/visits"
    )

    assert first_visit.status_code == 201
    assert first_visit.json()["remaining_sessions"] == 0

    # 4. Пытаемся прийти повторно
    second_visit = client.post(
        f"/clients/{client_id}/visits"
    )

    assert second_visit.status_code == 400
    assert second_visit.json()["detail"] == "Нет активного абонемента"


def test_unlimited_membership_does_not_decrease_sessions(client):
    # Создаём клиента
    client_response = client.post(
        "/clients",
        json={
            "name": "Petr Petrov",
            "phone": "+79991234568",
        },
    )

    client_id = client_response.json()["id"]

    # Покупаем безлимитный абонемент
    membership_response = client.post(
        f"/clients/{client_id}/memberships",
        json={"plan_id": 3},
    )

    assert membership_response.status_code == 201
    assert membership_response.json()["remaining_sessions"] is None

    # Первое посещение
    first_visit = client.post(
        f"/clients/{client_id}/visits"
    )

    assert first_visit.status_code == 201
    assert first_visit.json()["remaining_sessions"] is None

    # Второе посещение
    second_visit = client.post(
        f"/clients/{client_id}/visits"
    )

    assert second_visit.status_code == 201
    assert second_visit.json()["remaining_sessions"] is None
