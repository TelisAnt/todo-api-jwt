import pytest
from app import config
from app.errors import Unauthorized
from app.security import hash_password, verify_password, create_token, decode_token
def test_hash_kai_elegxos():
    h = hash_password("secret1")
    assert h != "secret1"
    assert verify_password("secret1", h)
    assert not verify_password("lathos", h)
def test_token_dimiourgia_kai_apokodikopoiisi():
    data = decode_token(create_token(7))
    assert data["sub"] == "7" and data["jti"]
def test_token_monadiko_jti():
    assert decode_token(create_token(1))["jti"] != decode_token(create_token(1))["jti"]
def test_lixi_token():
    with pytest.raises(Unauthorized):
        decode_token(create_token(1, minutes=-1))
def test_akyro_token():
    with pytest.raises(Unauthorized):
        decode_token("den.einai.token")
def test_token_allo_kleidi(monkeypatch):
    token = create_token(1)
    monkeypatch.setattr(config, "SECRET_KEY", "allo-kleidi-gia-to-test-megalo-32-bytes")
    with pytest.raises(Unauthorized):
        decode_token(token)
