import os
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-only-for-local-use-change-me")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")
