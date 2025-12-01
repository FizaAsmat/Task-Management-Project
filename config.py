import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database URL (SQLite)
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Security
SECRET_KEY = "devsecret"
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

# App info
APP_NAME = "Task Management System"
APP_VERSION = "1.0.0"
DEBUG = True
