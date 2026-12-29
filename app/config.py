import os
# ρυθμισεις απο env, με τιμες για τοπικη χρηση
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")
