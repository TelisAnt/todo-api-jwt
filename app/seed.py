from app.deps import session_factory
from app.errors import Conflict
from app.repositories.sql import SqlUserRepository, SqlTodoRepository, SqlTokenRepository
from app.services.auth_service import AuthService
from app.services.todo_service import TodoService
EMAIL, PASSWORD = "demo@example.com", "demo1234"
def seed(auth, todos):
    try:
        user = auth.signup(EMAIL, PASSWORD)
    except Conflict:
        # ο demo χρηστης υπαρχει ηδη, ετσι η δευτερη εκτελεση δεν διπλογραφει τιποτα
        return False
    shopping = todos.create(user.id, "Shopping")
    for name in ("Milk", "Bread", "Eggs"):
        todos.add_item(user.id, shopping.id, name)
    todos.create(user.id, "Study for the exam")
    return True
if __name__ == "__main__":
    sf = session_factory()
    created = seed(AuthService(SqlUserRepository(sf), SqlTokenRepository(sf)), TodoService(SqlTodoRepository(sf)))
    print(f"demo user {EMAIL} / {PASSWORD}" if created else "demo data already exists")
