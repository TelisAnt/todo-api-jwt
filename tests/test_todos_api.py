import pytest
def login(client, email):
    cred = {"email": email, "password": "secret1"}
    client.post("/signup", json=cred)
    token = client.post("/auth/login", json=cred).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
@pytest.fixture
def owner(client):
    return login(client, "a@b.gr")
@pytest.fixture
def other(client):
    return login(client, "c@d.gr")
@pytest.fixture
def todo(client, owner):
    # todo 1 με ενα item 1, που ανηκει στον owner
    client.post("/todos", json={"title": "a"}, headers=owner)
    client.post("/todos/1/items", json={"name": "x"}, headers=owner)
def test_xoris_token(client):
    assert client.get("/todos").status_code == 401
    assert client.post("/todos", json={"title": "a"}).status_code == 401
def test_dimiourgia_kai_anagnosi(client, owner):
    r = client.post("/todos", json={"title": "a"}, headers=owner)
    assert r.status_code == 201
    assert r.json() == {"id": 1, "title": "a", "created_by": 1, "items": []}
    assert client.get("/todos/1", headers=owner).json()["title"] == "a"
def test_adeios_titlos(client, owner):
    assert client.post("/todos", json={"title": ""}, headers=owner).status_code == 422
def test_lista_mono_ta_dika_mou(client, todo, owner, other):
    assert len(client.get("/todos", headers=owner).json()) == 1
    assert client.get("/todos", headers=other).json() == []
def test_allos_xristis_den_vlepei_todo(client, todo, owner, other):
    assert client.get("/todos/1", headers=other).status_code == 404
    assert client.put("/todos/1", json={"title": "b"}, headers=other).status_code == 404
    assert client.delete("/todos/1", headers=other).status_code == 404
    assert client.get("/todos/1", headers=owner).json()["title"] == "a"
def test_allos_xristis_den_vlepei_items(client, todo, other):
    assert client.post("/todos/1/items", json={"name": "y"}, headers=other).status_code == 404
    assert client.get("/todos/1/items/1", headers=other).status_code == 404
    assert client.put("/todos/1/items/1", json={"name": "y"}, headers=other).status_code == 404
    assert client.delete("/todos/1/items/1", headers=other).status_code == 404
def test_enimerosi_kai_diagrafi_todo(client, todo, owner):
    assert client.put("/todos/1", json={"title": "b"}, headers=owner).json()["title"] == "b"
    assert client.delete("/todos/1", headers=owner).status_code == 204
    assert client.get("/todos/1", headers=owner).status_code == 404
def test_item_crud(client, todo, owner):
    assert client.get("/todos/1/items/1", headers=owner).json() == {"id": 1, "name": "x", "done": False}
    r = client.put("/todos/1/items/1", json={"name": "y", "done": True}, headers=owner)
    assert r.json() == {"id": 1, "name": "y", "done": True}
    assert client.get("/todos", headers=owner).json()[0]["items"][0]["done"] is True
    assert client.delete("/todos/1/items/1", headers=owner).status_code == 204
    assert client.get("/todos/1/items/1", headers=owner).status_code == 404
def test_dimiourgia_item(client, todo, owner):
    r = client.post("/todos/1/items", json={"name": "z"}, headers=owner)
    assert r.status_code == 201 and r.json() == {"id": 2, "name": "z", "done": False}
def test_diagrafi_todo_svinei_items(client, todo, owner):
    client.delete("/todos/1", headers=owner)
    assert client.get("/todos/1/items/1", headers=owner).status_code == 404
def test_item_lathos_pedia(client, todo, owner):
    assert client.post("/todos/1/items", json={"name": ""}, headers=owner).status_code == 422
    assert client.post("/todos/1/items", json={"name": "x", "done": "maybe"}, headers=owner).status_code == 422
