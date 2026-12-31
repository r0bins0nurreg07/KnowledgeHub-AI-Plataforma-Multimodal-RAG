import os
import tempfile
from pathlib import Path

DB_FILE = Path(tempfile.mkdtemp()) / "test.db"

os.environ.update(
    APP_NAME="KnowledgeHub AI",
    APP_VERSION="test",
    APP_DESCRIPTION="test",
    APP_ENVIRONMENT="test",
    DEBUG="false",
    HOST="127.0.0.1",
    PORT="8000",
    DATABASE_URL=f"sqlite+aiosqlite:///{DB_FILE.as_posix()}",
    SECRET_KEY="clave-solo-para-pruebas-0123456789abcdef",
    ACCESS_TOKEN_EXPIRE_MINUTES="60",
    OPENAI_API_KEY="",
    ALLOW_REGISTRATION="true",
)

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from app.db.base import Base
from app.main import app
from app.models import chat, document, message, user, workspace  # noqa: F401
from app.services import workspace_service

sync_engine = create_engine(f"sqlite:///{DB_FILE.as_posix()}")


@pytest.fixture
def deleted_vectors(monkeypatch):
    """Reemplaza Qdrant y registra qué workspaces se limpiaron."""
    calls = []

    async def fake_delete(workspace_id):
        calls.append(workspace_id)

    monkeypatch.setattr(workspace_service, "delete_workspace_vectors", fake_delete)
    return calls


@pytest.fixture
def client(deleted_vectors):
    Base.metadata.drop_all(sync_engine)
    Base.metadata.create_all(sync_engine)
    with TestClient(app) as test_client:
        yield test_client


def auth_headers(client, name="ana"):
    data = {"username": name, "email": f"{name}@example.com", "password": "Prueba12345"}
    client.post("/auth/register", json=data)
    token = client.post("/auth/login", json=data).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
