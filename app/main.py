from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.controllers import auth, todos
from app.errors import NotFound, Conflict, Unauthorized
app = FastAPI(
    title="Todo API",
    version="1.0.0",
    description="REST API for todo lists with items. Sign up, log in to get a JWT, "
                "then press Authorize and paste the token. Each user sees only their own todos.")
app.include_router(auth.router)
app.include_router(todos.router)
for exc, code in {NotFound: 404, Conflict: 409, Unauthorized: 401}.items():
    app.add_exception_handler(exc, lambda request, e, code=code: JSONResponse({"detail": str(e)}, status_code=code))
@app.get("/health", summary="Health check")
def health():
    return {"status": "ok"}
