from fastapi import APIRouter, Depends
from app.deps import get_auth_service, get_token, current_user
from app.schemas import Credentials, UserOut, TokenOut
router = APIRouter(tags=["auth"])
@router.post("/signup", status_code=201, response_model=UserOut, summary="Sign up",
             responses={409: {"description": "Email already registered"}})
def signup(body: Credentials, service=Depends(get_auth_service)):
    user = service.signup(body.email, body.password)
    return UserOut(id=user.id, email=user.email)
@router.post("/auth/login", response_model=TokenOut, summary="Log in and get a JWT",
             responses={401: {"description": "Invalid email or password"}})
def login(body: Credentials, service=Depends(get_auth_service)):
    return TokenOut(access_token=service.login(body.email, body.password))
@router.post("/auth/logout", status_code=204, dependencies=[Depends(current_user)], summary="Log out (revoke the token)",
             responses={401: {"description": "Missing, invalid or already revoked token"}})
def logout(token=Depends(get_token), service=Depends(get_auth_service)):
    # current_user ελεγχει οτι το token ισχυει και δεν εχει ακυρωθει ηδη
    service.logout(token)
