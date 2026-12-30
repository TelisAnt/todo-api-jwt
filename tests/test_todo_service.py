import pytest
from app.errors import NotFound
from app.repositories.memory import MemoryTodoRepository
from app.services.todo_service import TodoService
@pytest.fixture
def service():
    return TodoService(MemoryTodoRepository())
def test_dimiourgia_kai_lista_mono_dika_mou(service):
    service.create(1, "a")
    service.create(2, "b")
    assert [t.title for t in service.list_todos(1)] == ["a"]
def test_todo_allou_xristi(service):
    t = service.create(1, "a")
    with pytest.raises(NotFound):
        service.get(2, t.id)
    with pytest.raises(NotFound):
        service.get(1, 99)
def test_enimerosi(service):
    t = service.create(1, "a")
    assert service.update(1, t.id, "b").title == "b"
    with pytest.raises(NotFound):
        service.update(2, t.id, "c")
def test_diagrafi_svinei_ta_items(service):
    t = service.create(1, "a")
    service.add_item(1, t.id, "x")
    service.delete(1, t.id)
    with pytest.raises(NotFound):
        service.get(1, t.id)
def test_diagrafi_todo_allou_xristi(service):
    t = service.create(1, "a")
    with pytest.raises(NotFound):
        service.delete(2, t.id)
    assert service.get(1, t.id).title == "a"
def test_items_crud(service):
    t = service.create(1, "a")
    i = service.add_item(1, t.id, "x")
    assert i.done is False
    assert service.get_item(1, t.id, i.id) is i
    service.update_item(1, t.id, i.id, "y", True)
    assert service.get_item(1, t.id, i.id).name == "y" and i.done is True
    service.delete_item(1, t.id, i.id)
    with pytest.raises(NotFound):
        service.get_item(1, t.id, i.id)
def test_items_todo_allou_xristi(service):
    t = service.create(1, "a")
    i = service.add_item(1, t.id, "x")
    with pytest.raises(NotFound):
        service.add_item(2, t.id, "y")
    with pytest.raises(NotFound):
        service.get_item(2, t.id, i.id)
    with pytest.raises(NotFound):
        service.update_item(2, t.id, i.id, "y", True)
    with pytest.raises(NotFound):
        service.delete_item(2, t.id, i.id)
def test_item_apo_allo_todo(service):
    t1, t2 = service.create(1, "a"), service.create(1, "b")
    i = service.add_item(1, t1.id, "x")
    with pytest.raises(NotFound):
        service.get_item(1, t2.id, i.id)
