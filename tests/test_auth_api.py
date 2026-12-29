import pytest
from fastapi.testclient import TestClient
from app import deps
from app.main import app
from app.repositories.memory import MemoryUserRepository, MemoryTokenRepository
@pytest.fixture
def client():
    users, tokens = MemoryUserRepository(), MemoryTokenRepository()
    app.dependency_overrides[deps.get_user_repo] = lambda: users
    app.dependency_overrides[deps.get_token_repo] = lambda: tokens
    yield TestClient(app)
    app.dependency_overrides.clear()
cred = {"email": "a@b.gr", "password": "secret1"}
def login(client):
    return client.post("/auth/login", json=cred).json()["access_token"]
def bearer(token):
    return {"Authorization": f"Bearer {token}"}
def test_signup(client):
    r = client.post("/signup", json=cred)
    assert r.status_code == 201
    assert r.json() == {"id": 1, "email": "a@b.gr"}
def test_signup_idio_email(client):
    client.post("/signup", json=cred)
    assert client.post("/signup", json=cred).status_code == 409
def test_signup_lathos_pedia(client):
    assert client.post("/signup", json={"email": "oxi-email", "password": "secret1"}).status_code == 422
    assert client.post("/signup", json={"email": "a@b.gr", "password": "123"}).status_code == 422
def test_login(client):
    client.post("/signup", json=cred)
    r = client.post("/auth/login", json=cred)
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer" and r.json()["access_token"]
def test_login_lathos_kodikos(client):
    client.post("/signup", json=cred)
    r = client.post("/auth/login", json={**cred, "password": "lathos1"})
    assert r.status_code == 401
def test_logout(client):
    client.post("/signup", json=cred)
    token = login(client)
    assert client.post("/auth/logout", headers=bearer(token)).status_code == 204
def test_logout_dyo_fores(client):
    client.post("/signup", json=cred)
    token = login(client)
    client.post("/auth/logout", headers=bearer(token))
    assert client.post("/auth/logout", headers=bearer(token)).status_code == 401
def test_logout_xoris_token(client):
    assert client.post("/auth/logout").status_code == 401
    assert client.post("/auth/logout", headers=bearer("den.einai.token")).status_code == 401
