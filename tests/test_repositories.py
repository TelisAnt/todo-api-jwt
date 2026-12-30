import pytest
from app.db import make_session_factory
from app.models import User, Todo, Item
from app.repositories import memory, sql
def build(kind, tmp_path, memory_repo, sql_repo):
    if kind == "memory":
        return memory_repo()
    return sql_repo(make_session_factory(f"sqlite:///{tmp_path}/test.db"))
# τα ιδια tests τρεχουν και για τις δυο υλοποιησεις του repository
@pytest.fixture(params=["memory", "sql"])
def user_repo(request, tmp_path):
    return build(request.param, tmp_path, memory.MemoryUserRepository, sql.SqlUserRepository)
@pytest.fixture(params=["memory", "sql"])
def todo_repo(request, tmp_path):
    return build(request.param, tmp_path, memory.MemoryTodoRepository, sql.SqlTodoRepository)
@pytest.fixture(params=["memory", "sql"])
def token_repo(request, tmp_path):
    return build(request.param, tmp_path, memory.MemoryTokenRepository, sql.SqlTokenRepository)
def test_xristis_prosthiki_kai_anagnosi(user_repo):
    u = user_repo.add(User(email="a@b.gr", password_hash="h"))
    assert u.id == 1
    assert user_repo.get(1) == u and user_repo.get_by_email("a@b.gr") == u
    assert user_repo.get(2) is None and user_repo.get_by_email("x@b.gr") is None
def test_todo_prosthiki_kai_lista_xristi(todo_repo):
    todo_repo.add(Todo(title="a", created_by=1))
    todo_repo.add(Todo(title="b", created_by=2))
    assert [t.title for t in todo_repo.list_by_user(1)] == ["a"]
def test_todo_enimerosi_kai_diagrafi(todo_repo):
    t = todo_repo.add(Todo(title="a", created_by=1))
    t.title = "b"
    todo_repo.update(t)
    assert todo_repo.get(t.id).title == "b"
    todo_repo.delete(t.id)
    assert todo_repo.get(t.id) is None
def test_item_crud(todo_repo):
    t = todo_repo.add(Todo(title="a", created_by=1))
    i = todo_repo.add_item(t.id, Item(name="x"))
    assert todo_repo.get_item(t.id, i.id) == i
    i.done = True
    todo_repo.update_item(t.id, i)
    assert todo_repo.get_item(t.id, i.id).done is True
    todo_repo.delete_item(t.id, i.id)
    assert todo_repo.get_item(t.id, i.id) is None
def test_item_den_vrisketai_apo_allo_todo(todo_repo):
    t1 = todo_repo.add(Todo(title="a", created_by=1))
    t2 = todo_repo.add(Todo(title="b", created_by=1))
    i = todo_repo.add_item(t1.id, Item(name="x"))
    assert todo_repo.get_item(t2.id, i.id) is None
def test_diagrafi_todo_svinei_items(todo_repo):
    t = todo_repo.add(Todo(title="a", created_by=1))
    i = todo_repo.add_item(t.id, Item(name="x"))
    todo_repo.delete(t.id)
    assert todo_repo.get_item(t.id, i.id) is None
def test_akyrwsi_token(token_repo):
    assert not token_repo.is_revoked("j1")
    token_repo.revoke("j1")
    assert token_repo.is_revoked("j1") and not token_repo.is_revoked("j2")
