from sqlalchemy import select
from app.db import UserRow, TodoRow, ItemRow, RevokedTokenRow
from app.models import User, Todo, Item
from app.repositories.base import UserRepository, TodoRepository, TokenRepository
def to_user(r):
    return User(email=r.email, password_hash=r.password_hash, id=r.id) if r else None
def to_item(r):
    return Item(name=r.name, done=r.done, id=r.id)
def to_todo(r):
    return Todo(title=r.title, created_by=r.created_by, id=r.id, items=[to_item(i) for i in r.items]) if r else None
class SqlUserRepository(UserRepository):
    def __init__(self, session_factory):
        self.sf = session_factory
    def add(self, user):
        with self.sf() as s:
            row = UserRow(email=user.email, password_hash=user.password_hash)
            s.add(row)
            s.commit()
            user.id = row.id
        return user
    def get(self, user_id):
        with self.sf() as s:
            return to_user(s.get(UserRow, user_id))
    def get_by_email(self, email):
        with self.sf() as s:
            return to_user(s.scalar(select(UserRow).where(UserRow.email == email)))
class SqlTodoRepository(TodoRepository):
    def __init__(self, session_factory):
        self.sf = session_factory
    def add(self, todo):
        with self.sf() as s:
            row = TodoRow(title=todo.title, created_by=todo.created_by)
            s.add(row)
            s.commit()
            todo.id = row.id
        return todo
    def get(self, todo_id):
        with self.sf() as s:
            return to_todo(s.get(TodoRow, todo_id))
    def list_by_user(self, user_id):
        with self.sf() as s:
            rows = s.scalars(select(TodoRow).where(TodoRow.created_by == user_id).order_by(TodoRow.id))
            return [to_todo(r) for r in rows]
    def update(self, todo):
        with self.sf() as s:
            s.get(TodoRow, todo.id).title = todo.title
            s.commit()
        return todo
    def delete(self, todo_id):
        with self.sf() as s:
            row = s.get(TodoRow, todo_id)
            if row:
                # το cascade του relationship σβηνει και τα items
                s.delete(row)
                s.commit()
    def add_item(self, todo_id, item):
        with self.sf() as s:
            row = ItemRow(todo_id=todo_id, name=item.name, done=item.done)
            s.add(row)
            s.commit()
            item.id = row.id
        return item
    def get_item(self, todo_id, item_id):
        with self.sf() as s:
            row = s.get(ItemRow, item_id)
            return to_item(row) if row and row.todo_id == todo_id else None
    def update_item(self, todo_id, item):
        with self.sf() as s:
            row = s.get(ItemRow, item.id)
            row.name, row.done = item.name, item.done
            s.commit()
        return item
    def delete_item(self, todo_id, item_id):
        with self.sf() as s:
            row = s.get(ItemRow, item_id)
            if row and row.todo_id == todo_id:
                s.delete(row)
                s.commit()
class SqlTokenRepository(TokenRepository):
    def __init__(self, session_factory):
        self.sf = session_factory
    def revoke(self, jti):
        with self.sf() as s:
            s.merge(RevokedTokenRow(jti=jti))
            s.commit()
    def is_revoked(self, jti):
        with self.sf() as s:
            return s.get(RevokedTokenRow, jti) is not None
