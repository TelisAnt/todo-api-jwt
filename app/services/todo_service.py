from app.errors import NotFound
from app.models import Todo, Item
class TodoService:
    def __init__(self, todos):
        self.todos = todos
    def list_todos(self, user_id):
        return self.todos.list_by_user(user_id)
    def create(self, user_id, title):
        return self.todos.add(Todo(title=title, created_by=user_id))
    def get(self, user_id, todo_id):
        todo = self.todos.get(todo_id)
        # 404 και οχι 403, ωστε να μη φαινεται οτι το todo υπαρχει
        if not todo or todo.created_by != user_id:
            raise NotFound("todo not found")
        return todo
    def update(self, user_id, todo_id, title):
        todo = self.get(user_id, todo_id)
        todo.title = title
        return self.todos.update(todo)
    def delete(self, user_id, todo_id):
        self.get(user_id, todo_id)
        self.todos.delete(todo_id)
    def add_item(self, user_id, todo_id, name, done=False):
        self.get(user_id, todo_id)
        return self.todos.add_item(todo_id, Item(name=name, done=done))
    def get_item(self, user_id, todo_id, item_id):
        self.get(user_id, todo_id)
        item = self.todos.get_item(todo_id, item_id)
        if not item:
            raise NotFound("item not found")
        return item
    def update_item(self, user_id, todo_id, item_id, name, done):
        item = self.get_item(user_id, todo_id, item_id)
        item.name, item.done = name, done
        return self.todos.update_item(todo_id, item)
    def delete_item(self, user_id, todo_id, item_id):
        self.get_item(user_id, todo_id, item_id)
        self.todos.delete_item(todo_id, item_id)
