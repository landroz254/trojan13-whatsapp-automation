import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "trojan13-secret-key")
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
