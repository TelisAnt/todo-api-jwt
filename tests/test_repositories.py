import pytest
from app.models import User, Todo, Item
from app.repositories.memory import MemoryUserRepository, MemoryTodoRepository, MemoryTokenRepository
def test_user_add_and_get():
    repo = MemoryUserRepository()
    u = repo.add(User(email="a@b.gr", password_hash="h"))
    assert u.id == 1
    assert repo.get(1) is u and repo.get_by_email("a@b.gr") is u
    assert repo.get(2) is None and repo.get_by_email("x@b.gr") is None
def test_todo_add_and_list_by_user():
    repo = MemoryTodoRepository()
    repo.add(Todo(title="a", created_by=1))
    repo.add(Todo(title="b", created_by=2))
    assert [t.title for t in repo.list_by_user(1)] == ["a"]
def test_todo_update_and_delete():
    repo = MemoryTodoRepository()
    t = repo.add(Todo(title="a", created_by=1))
    t.title = "b"
    repo.update(t)
    assert repo.get(t.id).title == "b"
    repo.delete(t.id)
    assert repo.get(t.id) is None
def test_item_crud():
    repo = MemoryTodoRepository()
    t = repo.add(Todo(title="a", created_by=1))
    i = repo.add_item(t.id, Item(name="x"))
    assert repo.get_item(t.id, i.id) is i
    i.done = True
    repo.update_item(t.id, i)
    assert repo.get_item(t.id, i.id).done is True
    repo.delete_item(t.id, i.id)
    assert repo.get_item(t.id, i.id) is None
def test_item_den_vrisketai_se_allo_todo():
    # το id ενος item δεν πρεπει να δουλευει μεσα απο αλλο todo
    repo = MemoryTodoRepository()
    t1 = repo.add(Todo(title="a", created_by=1))
    t2 = repo.add(Todo(title="b", created_by=1))
    i = repo.add_item(t1.id, Item(name="x"))
    assert repo.get_item(t2.id, i.id) is None
def test_delete_todo_svinei_ta_items():
    repo = MemoryTodoRepository()
    t = repo.add(Todo(title="a", created_by=1))
    repo.add_item(t.id, Item(name="x"))
    repo.delete(t.id)
    assert repo.list_by_user(1) == []
def test_token_revoke():
    repo = MemoryTokenRepository()
    assert not repo.is_revoked("j1")
    repo.revoke("j1")
    assert repo.is_revoked("j1") and not repo.is_revoked("j2")
