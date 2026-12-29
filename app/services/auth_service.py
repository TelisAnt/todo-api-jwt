from app.errors import Conflict, Unauthorized
from app.models import User
from app.security import hash_password, verify_password, create_token, decode_token
class AuthService:
    def __init__(self, users, tokens):
        self.users = users
        self.tokens = tokens
    def signup(self, email, password):
        if self.users.get_by_email(email):
            raise Conflict("email already registered")
        return self.users.add(User(email=email, password_hash=hash_password(password)))
    def login(self, email, password):
        user = self.users.get_by_email(email)
        # ιδιο μηνυμα για λαθος email και λαθος κωδικο, ωστε να μη φαινεται ποιο ισχυει
        if not user or not verify_password(password, user.password_hash):
            raise Unauthorized("invalid credentials")
        return create_token(user.id)
    def logout(self, token):
        self.tokens.revoke(decode_token(token)["jti"])
    def authenticate(self, token):
        data = decode_token(token)
        if self.tokens.is_revoked(data["jti"]):
            raise Unauthorized("token revoked")
        user = self.users.get(int(data["sub"]))
        if not user:
            raise Unauthorized("unknown user")
        return user
