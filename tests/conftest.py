import pytest
from fastapi.testclient import TestClient
from app import deps
from app.db import make_session_factory
from app.main import app
from app.repositories.memory import MemoryUserRepository, MemoryTodoRepository, MemoryTokenRepository
from app.repositories.sql import SqlUserRepository, SqlTodoRepository, SqlTokenRepository
@pytest.fixture(params=["memory", "sql"])
def repos(request, tmp_path):
    if request.param == "memory":
        return MemoryUserRepository(), MemoryTodoRepository(), MemoryTokenRepository()
    sf = make_session_factory(f"sqlite:///{tmp_path}/test.db")
    return SqlUserRepository(sf), SqlTodoRepository(sf), SqlTokenRepository(sf)
@pytest.fixture
def client(repos):
    users, todos, tokens = repos
    app.dependency_overrides[deps.get_user_repo] = lambda: users
    app.dependency_overrides[deps.get_todo_repo] = lambda: todos
    app.dependency_overrides[deps.get_token_repo] = lambda: tokens
    yield TestClient(app)
    app.dependency_overrides.clear()
