from app.main import app
spec = app.openapi()
def test_endpoints_tis_ekfwnisis():
    got = {(m.upper(), p) for p, ops in spec["paths"].items() for m in ops}
    assert got == {
        ("GET", "/health"), ("POST", "/signup"), ("POST", "/auth/login"), ("POST", "/auth/logout"),
        ("GET", "/todos"), ("POST", "/todos"),
        ("GET", "/todos/{todo_id}"), ("PUT", "/todos/{todo_id}"), ("DELETE", "/todos/{todo_id}"),
        ("POST", "/todos/{todo_id}/items"),
        ("GET", "/todos/{todo_id}/items/{item_id}"), ("PUT", "/todos/{todo_id}/items/{item_id}"),
        ("DELETE", "/todos/{todo_id}/items/{item_id}")}
def test_bearer_scheme():
    assert spec["components"]["securitySchemes"]["HTTPBearer"]["scheme"] == "bearer"
def test_prostasia_me_token():
    open_paths = {"/health", "/signup", "/auth/login"}
    for path, ops in spec["paths"].items():
        for op in ops.values():
            assert ("security" in op) == (path not in open_paths), path
def test_perigrafes_stous_kodikous():
    # καθε endpoint εχει summary και τα προστατευμενα εχουν 401
    for path, ops in spec["paths"].items():
        for op in ops.values():
            assert op.get("summary") and "Fastapi" not in op["summary"], path
            if "security" in op:
                assert "401" in op["responses"], path
