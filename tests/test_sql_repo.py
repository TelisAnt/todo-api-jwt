import pytest
from sqlalchemy.exc import IntegrityError
from app.db import make_session_factory, normalize_url
from app.models import User, Todo, Item
from app.repositories.sql import SqlUserRepository, SqlTodoRepository
def test_unique_email(tmp_path):
    repo = SqlUserRepository(make_session_factory(f"sqlite:///{tmp_path}/t.db"))
    repo.add(User(email="a@b.gr", password_hash="h"))
    with pytest.raises(IntegrityError):
        repo.add(User(email="a@b.gr", password_hash="h2"))
def test_dedomena_meneis_meta_tin_epanekkinisi(tmp_path):
    url = f"sqlite:///{tmp_path}/t.db"
    repo = SqlTodoRepository(make_session_factory(url))
    t = repo.add(Todo(title="a", created_by=1))
    repo.add_item(t.id, Item(name="x"))
    neo = SqlTodoRepository(make_session_factory(url))
    assert [i.name for i in neo.get(t.id).items] == ["x"]
def test_normalize_url():
    assert normalize_url("postgres://u:p@h/db") == "postgresql+psycopg://u:p@h/db"
    assert normalize_url("postgresql://u:p@h/db") == "postgresql+psycopg://u:p@h/db"
    assert normalize_url("sqlite:///x.db") == "sqlite:///x.db"
