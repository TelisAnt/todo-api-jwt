from app.models import User, Todo, Item
def test_user_add_and_get(repos):
    repo = repos[0]
    u = repo.add(User(email="a@b.gr", password_hash="h"))
    assert u.id == 1
    assert repo.get(1) == u and repo.get_by_email("a@b.gr") == u
    assert repo.get(2) is None and repo.get_by_email("x@b.gr") is None
def test_todo_add_and_list_by_user(repos):
    repo = repos[1]
    repo.add(Todo(title="a", created_by=1))
    repo.add(Todo(title="b", created_by=2))
    assert [t.title for t in repo.list_by_user(1)] == ["a"]
def test_todo_update_and_delete(repos):
    repo = repos[1]
    t = repo.add(Todo(title="a", created_by=1))
    t.title = "b"
    repo.update(t)
    assert repo.get(t.id).title == "b"
    repo.delete(t.id)
    assert repo.get(t.id) is None
def test_item_crud(repos):
    repo = repos[1]
    t = repo.add(Todo(title="a", created_by=1))
    i = repo.add_item(t.id, Item(name="x"))
    assert repo.get_item(t.id, i.id) == i
    i.done = True
    repo.update_item(t.id, i)
    assert repo.get_item(t.id, i.id).done is True
    assert repo.get(t.id).items == [i]
    repo.delete_item(t.id, i.id)
    assert repo.get_item(t.id, i.id) is None
def test_item_den_vrisketai_se_allo_todo(repos):
    # το id ενος item δεν πρεπει να δουλευει μεσα απο αλλο todo
    repo = repos[1]
    t1 = repo.add(Todo(title="a", created_by=1))
    t2 = repo.add(Todo(title="b", created_by=1))
    i = repo.add_item(t1.id, Item(name="x"))
    assert repo.get_item(t2.id, i.id) is None
def test_delete_todo_svinei_ta_items(repos):
    repo = repos[1]
    t = repo.add(Todo(title="a", created_by=1))
    i = repo.add_item(t.id, Item(name="x"))
    repo.delete(t.id)
    assert repo.list_by_user(1) == []
    assert repo.get_item(t.id, i.id) is None
def test_token_revoke(repos):
    repo = repos[2]
    assert not repo.is_revoked("j1")
    repo.revoke("j1")
    repo.revoke("j1")
    assert repo.is_revoked("j1") and not repo.is_revoked("j2")
