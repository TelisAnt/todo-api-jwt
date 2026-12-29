from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.controllers import auth
from app.errors import NotFound, Conflict, Unauthorized
app = FastAPI(title="Todo API")
app.include_router(auth.router)
for exc, code in {NotFound: 404, Conflict: 409, Unauthorized: 401}.items():
    app.add_exception_handler(exc, lambda request, e, code=code: JSONResponse({"detail": str(e)}, status_code=code))
@app.get("/health")
def health():
    return {"status": "ok"}
