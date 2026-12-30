from app.models import Todo, Item
def test_ta_todos_den_moirazontai_items():
    # καθε todo εχει δικη του λιστα items
    a, b = Todo(title="a", created_by=1), Todo(title="b", created_by=1)
    a.items.append(Item(name="x"))
    assert b.items == []
