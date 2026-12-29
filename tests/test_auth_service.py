import pytest
from app.errors import Conflict, Unauthorized
from app.repositories.memory import MemoryUserRepository, MemoryTokenRepository
from app.security import create_token, decode_token
from app.services.auth_service import AuthService
@pytest.fixture
def service():
    return AuthService(MemoryUserRepository(), MemoryTokenRepository())
def test_signup_kryptografei_ton_kodiko(service):
    u = service.signup("a@b.gr", "secret1")
    assert u.id == 1 and u.password_hash != "secret1"
def test_signup_idio_email(service):
    service.signup("a@b.gr", "secret1")
    with pytest.raises(Conflict):
        service.signup("a@b.gr", "allos")
def test_login_epistrefei_token(service):
    u = service.signup("a@b.gr", "secret1")
    token = service.login("a@b.gr", "secret1")
    assert decode_token(token)["sub"] == str(u.id)
def test_login_lathos_stoixeia(service):
    service.signup("a@b.gr", "secret1")
    with pytest.raises(Unauthorized):
        service.login("a@b.gr", "lathos")
    with pytest.raises(Unauthorized):
        service.login("x@b.gr", "secret1")
def test_authenticate_epistrefei_user(service):
    u = service.signup("a@b.gr", "secret1")
    token = service.login("a@b.gr", "secret1")
    assert service.authenticate(token) is u
def test_logout_akyrwnei_to_token(service):
    service.signup("a@b.gr", "secret1")
    token = service.login("a@b.gr", "secret1")
    service.logout(token)
    with pytest.raises(Unauthorized):
        service.authenticate(token)
def test_authenticate_agnwsto_token(service):
    with pytest.raises(Unauthorized):
        service.authenticate("den.einai.token")
def test_authenticate_user_pou_den_uparxei(service):
    with pytest.raises(Unauthorized):
        service.authenticate(create_token(99))
