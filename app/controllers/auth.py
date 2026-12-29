from fastapi import APIRouter, Depends
from app.deps import get_auth_service, get_token, current_user
from app.schemas import Credentials, UserOut, TokenOut
router = APIRouter(tags=["auth"])
@router.post("/signup", status_code=201, response_model=UserOut)
def signup(body: Credentials, service=Depends(get_auth_service)):
    user = service.signup(body.email, body.password)
    return UserOut(id=user.id, email=user.email)
@router.post("/auth/login", response_model=TokenOut)
def login(body: Credentials, service=Depends(get_auth_service)):
    return TokenOut(access_token=service.login(body.email, body.password))
@router.post("/auth/logout", status_code=204, dependencies=[Depends(current_user)])
def logout(token=Depends(get_token), service=Depends(get_auth_service)):
    # current_user ελεγχει οτι το token ισχυει και δεν εχει ακυρωθει ηδη
    service.logout(token)
