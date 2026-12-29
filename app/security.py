import uuid
from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash
from app import config
from app.errors import Unauthorized
hasher = PasswordHash.recommended()
def hash_password(password):
    return hasher.hash(password)
def verify_password(password, password_hash):
    return hasher.verify(password, password_hash)
def create_token(user_id, minutes=60):
    # το sub πρεπει να ειναι string, το jti χρησιμευει για το logout
    exp = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    payload = {"sub": str(user_id), "jti": uuid.uuid4().hex, "exp": exp}
    return jwt.encode(payload, config.SECRET_KEY, algorithm="HS256")
def decode_token(token):
    # ορισμενος αλγοριθμος, ωστε να μην δεχεται αλλον ο ελεγχος
    try:
        return jwt.decode(token, config.SECRET_KEY, algorithms=["HS256"])
    except jwt.PyJWTError:
        raise Unauthorized("invalid token")
