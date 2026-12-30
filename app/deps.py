from fastapi import Depends
from fastapi.security import HTTPBearer
from app.errors import Unauthorized
from functools import lru_cache
from app import config
from app.db import make_session_factory
from app.repositories.sql import SqlUserRepository, SqlTodoRepository, SqlTokenRepository
from app.services.auth_service import AuthService
from app.services.todo_service import TodoService
bearer = HTTPBearer(auto_error=False)
@lru_cache
def session_factory():
    # δημιουργειται στην πρωτη χρηση, ετσι τα tests δεν ανοιγουν βαση
    return make_session_factory(config.DATABASE_URL)
def get_user_repo():
    return SqlUserRepository(session_factory())
def get_todo_repo():
    return SqlTodoRepository(session_factory())
def get_token_repo():
    return SqlTokenRepository(session_factory())
def get_todo_service(todos=Depends(get_todo_repo)):
    return TodoService(todos)
def get_auth_service(users=Depends(get_user_repo), tokens=Depends(get_token_repo)):
    return AuthService(users, tokens)
def get_token(creds=Depends(bearer)):
    # auto_error=False ωστε η απουσια token να δινει 401 και οχι 403
    if not creds:
        raise Unauthorized("missing token")
    return creds.credentials
def current_user(token=Depends(get_token), service=Depends(get_auth_service)):
    return service.authenticate(token)
