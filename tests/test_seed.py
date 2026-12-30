from app.repositories.memory import MemoryUserRepository, MemoryTodoRepository, MemoryTokenRepository
from app.seed import seed
from app.services.auth_service import AuthService
from app.services.todo_service import TodoService
def test_seed_trexei_mia_fora():
    todos = MemoryTodoRepository()
    auth = AuthService(MemoryUserRepository(), MemoryTokenRepository())
    todo_service = TodoService(todos)
    assert seed(auth, todo_service) is True
    assert seed(auth, todo_service) is False
    assert len(todos.list_by_user(1)) == 2
