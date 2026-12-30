def user(client, email):
    cred = {"email": email, "password": "secret1"}
    client.post("/signup", json=cred)
    token = client.post("/auth/login", json=cred).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
def test_xoris_token(client):
    assert client.get("/todos").status_code == 401
    assert client.post("/todos", json={"title": "a"}).status_code == 401
def test_create_and_get(client):
    h = user(client, "a@b.gr")
    r = client.post("/todos", json={"title": "a"}, headers=h)
    assert r.status_code == 201
    assert r.json() == {"id": 1, "title": "a", "created_by": 1, "items": []}
    assert client.get("/todos/1", headers=h).json()["title"] == "a"
def test_titlos_adeios(client):
    h = user(client, "a@b.gr")
    assert client.post("/todos", json={"title": ""}, headers=h).status_code == 422
def test_list_mono_ta_dika_mou(client):
    h1, h2 = user(client, "a@b.gr"), user(client, "c@d.gr")
    client.post("/todos", json={"title": "a"}, headers=h1)
    assert len(client.get("/todos", headers=h1).json()) == 1
    assert client.get("/todos", headers=h2).json() == []
def test_ksenos_xristis_pairnei_404(client):
    h1, h2 = user(client, "a@b.gr"), user(client, "c@d.gr")
    client.post("/todos", json={"title": "a"}, headers=h1)
    client.post("/todos/1/items", json={"name": "x"}, headers=h1)
    assert client.get("/todos/1", headers=h2).status_code == 404
    assert client.put("/todos/1", json={"title": "b"}, headers=h2).status_code == 404
    assert client.delete("/todos/1", headers=h2).status_code == 404
    assert client.post("/todos/1/items", json={"name": "y"}, headers=h2).status_code == 404
    assert client.get("/todos/1/items/1", headers=h2).status_code == 404
    assert client.put("/todos/1/items/1", json={"name": "y"}, headers=h2).status_code == 404
    assert client.delete("/todos/1/items/1", headers=h2).status_code == 404
    assert client.get("/todos/1", headers=h1).json()["title"] == "a"
def test_update_and_delete(client):
    h = user(client, "a@b.gr")
    client.post("/todos", json={"title": "a"}, headers=h)
    assert client.put("/todos/1", json={"title": "b"}, headers=h).json()["title"] == "b"
    assert client.delete("/todos/1", headers=h).status_code == 204
    assert client.get("/todos/1", headers=h).status_code == 404
def test_items(client):
    h = user(client, "a@b.gr")
    client.post("/todos", json={"title": "a"}, headers=h)
    r = client.post("/todos/1/items", json={"name": "x"}, headers=h)
    assert r.status_code == 201 and r.json() == {"id": 1, "name": "x", "done": False}
    assert client.get("/todos/1/items/1", headers=h).json()["name"] == "x"
    r = client.put("/todos/1/items/1", json={"name": "y", "done": True}, headers=h)
    assert r.json() == {"id": 1, "name": "y", "done": True}
    assert client.get("/todos", headers=h).json()[0]["items"][0]["done"] is True
    assert client.delete("/todos/1/items/1", headers=h).status_code == 204
    assert client.get("/todos/1/items/1", headers=h).status_code == 404
def test_delete_todo_svinei_items(client):
    h = user(client, "a@b.gr")
    client.post("/todos", json={"title": "a"}, headers=h)
    client.post("/todos/1/items", json={"name": "x"}, headers=h)
    client.delete("/todos/1", headers=h)
    assert client.get("/todos/1/items/1", headers=h).status_code == 404
def test_item_lathos_pedia(client):
    h = user(client, "a@b.gr")
    client.post("/todos", json={"title": "a"}, headers=h)
    assert client.post("/todos/1/items", json={"name": ""}, headers=h).status_code == 422
    assert client.post("/todos/1/items", json={"name": "x", "done": "nai"}, headers=h).status_code == 422
