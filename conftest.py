import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("YOUGILE_BASE_URL")
TOKEN = os.getenv("YOUGILE_TOKEN")

if not BASE_URL or not TOKEN:
    pytest.exit(
        "Не заданы переменные YOUGILE_BASE_URL и YOUGILE_TOKEN в .env"
    )

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
}


@pytest.fixture
def session():
    s = requests.Session()
    s.base_url = BASE_URL
    s.headers = headers
    return s


@pytest.fixture
def created_project_id(session):
    payload = {
        "name": "QA Test Project Auto",
        "description": "Автотест: создаётся и удаляется",
    }
    r = session.post(
        f"{session.base_url}/projects",
        json=payload,
        headers=session.headers,
    )
    assert r.status_code == 201, f"Не удалось создать проект: {r.text}"
    data = r.json()
    project_id = data["id"]

    yield project_id

    session.delete(
        f"{session.base_url}/projects/{project_id}",
        headers=session.headers,
    )
