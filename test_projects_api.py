import pytest


def test_post_projects_positive(session):
    """Позитивный тест: создание проекта."""
    payload = {"name": "QA Positive Test", "description": "Positive POST"}
    r = session.post(
        f"{session.base_url}/projects",
        json=payload,
        headers=session.headers,
    )
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == payload["name"]
    session.delete(
        f"{session.base_url}/projects/{data['id']}",
        headers=session.headers,
    )


def test_post_projects_negative_missing_name(session):
    """Негативный тест: POST без обязательного поля name."""
    payload = {"description": "No name"}
    r = session.post(
        f"{session.base_url}/projects",
        json=payload,
        headers=session.headers,
    )
    assert r.status_code in (400, 422)


def test_get_project_positive(created_project_id, session):
    """Позитивный тест: получение проекта по ID."""
    r = session.get(
        f"{session.base_url}/projects/{created_project_id}",
        headers=session.headers,
    )
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == created_project_id


def test_get_project_negative_invalid_id(session):
    """Негативный тест: GET несуществующего проекта."""
    fake_id = "00000000-0000-0000-0000-000000000000"
    r = session.get(
        f"{session.base_url}/projects/{fake_id}",
        headers=session.headers,
    )
    assert r.status_code in (404, 400)


def test_put_project_positive(created_project_id, session):
    """Позитивный тест: обновление проекта (PUT)."""
    new_name = "Updated QA Name"
    payload = {"name": new_name}
    r = session.put(
        f"{session.base_url}/projects/{created_project_id}",
        json=payload,
        headers=session.headers,
    )
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == new_name


def test_put_project_negative_empty_body(session, created_project_id):
    """Негативный тест: PUT с пустым телом."""
    r = session.put(
        f"{session.base_url}/projects/{created_project_id}",
        json={},
        headers=session.headers,
    )
    assert r.status_code in (200, 400, 422)
