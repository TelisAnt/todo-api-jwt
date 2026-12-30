cred = {"email": "a@b.gr", "password": "secret1"}
def login(client):
    return client.post("/auth/login", json=cred).json()["access_token"]
def bearer(token):
    return {"Authorization": f"Bearer {token}"}
def test_eggrafi(client):
    r = client.post("/signup", json=cred)
    assert r.status_code == 201
    assert r.json() == {"id": 1, "email": "a@b.gr"}
def test_eggrafi_idio_email(client):
    client.post("/signup", json=cred)
    assert client.post("/signup", json=cred).status_code == 409
def test_eggrafi_lathos_pedia(client):
    assert client.post("/signup", json={"email": "not-an-email", "password": "secret1"}).status_code == 422
    assert client.post("/signup", json={"email": "a@b.gr", "password": "123"}).status_code == 422
def test_eisodos(client):
    client.post("/signup", json=cred)
    r = client.post("/auth/login", json=cred)
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer" and r.json()["access_token"]
def test_eisodos_lathos_kodikos(client):
    client.post("/signup", json=cred)
    r = client.post("/auth/login", json={**cred, "password": "wrong-pass"})
    assert r.status_code == 401
def test_exodos(client):
    client.post("/signup", json=cred)
    token = login(client)
    assert client.post("/auth/logout", headers=bearer(token)).status_code == 204
def test_exodos_dyo_fores(client):
    client.post("/signup", json=cred)
    token = login(client)
    client.post("/auth/logout", headers=bearer(token))
    assert client.post("/auth/logout", headers=bearer(token)).status_code == 401
def test_exodos_xoris_egkyro_token(client):
    assert client.post("/auth/logout").status_code == 401
    assert client.post("/auth/logout", headers=bearer("not.a.token")).status_code == 401
