import pytest
from fastapi.testclient import TestClient
from app import deps
from app.main import app
from app.repositories.memory import MemoryUserRepository, MemoryTodoRepository, MemoryTokenRepository
@pytest.fixture
def client():
    users, todos, tokens = MemoryUserRepository(), MemoryTodoRepository(), MemoryTokenRepository()
    app.dependency_overrides[deps.get_user_repo] = lambda: users
    app.dependency_overrides[deps.get_todo_repo] = lambda: todos
    app.dependency_overrides[deps.get_token_repo] = lambda: tokens
    yield TestClient(app)
    app.dependency_overrides.clear()
