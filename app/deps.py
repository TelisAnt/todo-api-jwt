from fastapi import Depends
from fastapi.security import HTTPBearer
from app.errors import Unauthorized
from app.repositories.memory import MemoryUserRepository, MemoryTokenRepository
from app.services.auth_service import AuthService
users = MemoryUserRepository()
tokens = MemoryTokenRepository()
bearer = HTTPBearer(auto_error=False)
def get_user_repo():
    return users
def get_token_repo():
    return tokens
def get_auth_service(users=Depends(get_user_repo), tokens=Depends(get_token_repo)):
    return AuthService(users, tokens)
def get_token(creds=Depends(bearer)):
    # auto_error=False ωστε η απουσια token να δινει 401 και οχι 403
    if not creds:
        raise Unauthorized("missing token")
    return creds.credentials
def current_user(token=Depends(get_token), service=Depends(get_auth_service)):
    return service.authenticate(token)
