from itertools import count
from app.models import User, Todo, Item
from app.repositories.base import UserRepository, TodoRepository, TokenRepository
class MemoryUserRepository(UserRepository):
    def __init__(self):
        self.users = {}
        self.ids = count(1)
    def add(self, user):
        user.id = next(self.ids)
        self.users[user.id] = user
        return user
    def get(self, user_id):
        return self.users.get(user_id)
    def get_by_email(self, email):
        return next((u for u in self.users.values() if u.email == email), None)
class MemoryTodoRepository(TodoRepository):
    def __init__(self):
        self.todos = {}
        self.todo_ids = count(1)
        self.item_ids = count(1)
    def add(self, todo):
        todo.id = next(self.todo_ids)
        self.todos[todo.id] = todo
        return todo
    def get(self, todo_id):
        return self.todos.get(todo_id)
    def list_by_user(self, user_id):
        return [t for t in self.todos.values() if t.created_by == user_id]
    def update(self, todo):
        self.todos[todo.id] = todo
        return todo
    def delete(self, todo_id):
        self.todos.pop(todo_id, None)
    def add_item(self, todo_id, item):
        item.id = next(self.item_ids)
        self.todos[todo_id].items.append(item)
        return item
    def get_item(self, todo_id, item_id):
        todo = self.todos.get(todo_id)
        return next((i for i in todo.items if i.id == item_id), None) if todo else None
    def update_item(self, todo_id, item):
        items = self.todos[todo_id].items
        items[[i.id for i in items].index(item.id)] = item
        return item
    def delete_item(self, todo_id, item_id):
        todo = self.todos[todo_id]
        todo.items = [i for i in todo.items if i.id != item_id]
class MemoryTokenRepository(TokenRepository):
    def __init__(self):
        self.revoked = set()
    def revoke(self, jti):
        self.revoked.add(jti)
    def is_revoked(self, jti):
        return jti in self.revoked
