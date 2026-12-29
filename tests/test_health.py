import importlib
from fastapi.testclient import TestClient
from app import config
from app.main import app
client = TestClient(app)
def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}
def test_config_apo_env(monkeypatch):
    # οι ρυθμισεις διαβαζονται απο μεταβλητες περιβαλλοντος
    monkeypatch.setenv("DATABASE_URL", "sqlite:///test.db")
    importlib.reload(config)
    assert config.DATABASE_URL == "sqlite:///test.db"
    monkeypatch.undo()
    importlib.reload(config)
