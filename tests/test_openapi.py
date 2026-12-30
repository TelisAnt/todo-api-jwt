from app.main import app
spec = app.openapi()
def test_apaitoumena_endpoints():
    routes = {(m.upper(), p) for p, ops in spec["paths"].items() for m in ops}
    assert routes == {
        ("GET", "/health"), ("POST", "/signup"), ("POST", "/auth/login"), ("POST", "/auth/logout"),
        ("GET", "/todos"), ("POST", "/todos"),
        ("GET", "/todos/{todo_id}"), ("PUT", "/todos/{todo_id}"), ("DELETE", "/todos/{todo_id}"),
        ("POST", "/todos/{todo_id}/items"),
        ("GET", "/todos/{todo_id}/items/{item_id}"), ("PUT", "/todos/{todo_id}/items/{item_id}"),
        ("DELETE", "/todos/{todo_id}/items/{item_id}")}
def test_bearer_schema():
    assert spec["components"]["securitySchemes"]["HTTPBearer"]["scheme"] == "bearer"
