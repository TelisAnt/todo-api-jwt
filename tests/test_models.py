import pytest
from app.models import User, Todo, Item
from app.errors import NotFound, Conflict, Unauthorized
def test_item_default_done_false():
    # ενα νεο item δεν ειναι ολοκληρωμενο
    assert Item(name="γαλα").done is False
def test_todo_default_xoris_items():
    t = Todo(title="σουπερ μαρκετ", created_by=1)
    assert t.items == [] and t.id is None
def test_todo_items_den_moirazontai():
    # καθε todo εχει δικη του λιστα items
    a, b = Todo(title="a", created_by=1), Todo(title="b", created_by=1)
    a.items.append(Item(name="x"))
    assert b.items == []
def test_user_pedia():
    u = User(email="a@b.gr", password_hash="h")
    assert u.email == "a@b.gr" and u.id is None
@pytest.mark.parametrize("err", [NotFound, Conflict, Unauthorized])
def test_errors_are_exceptions(err):
    with pytest.raises(err):
        raise err("μηνυμα")
