from fastapi import FastAPI
app = FastAPI(title="Todo API")
# ελεγχος οτι η εφαρμογη ζει
@app.get("/health")
def health():
    return {"status": "ok"}
