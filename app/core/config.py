from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # App
    PROJECT_NAME: str = "FastAPI Project"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    SECRET_KEY: str = "django-insecure-lkf5y1dm%8eo%k@pyam+c*mu_#b+djr(l=32e=!e1xhh#l*xe)"
    
    # Database
    DATABASE_URL: str = "sqlite:///./db.sqlite3"
    
    # Email
    EMAIL_HOST: str = "smtp.gmail.com"
    EMAIL_PORT: int = 587
    EMAIL_USE_TLS: bool = True
    EMAIL_USE_SSL: bool = False
    EMAIL_HOST_USER: str = "info.star.way25@gmail.com"
    EMAIL_HOST_PASSWORD: str = "frcdmlicoybnmvad"
    DEFAULT_FROM_EMAIL: str = "info.star.way25@gmail.com"
    
    # CORS
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ]
    
    # Media
    MEDIA_ROOT: str = "./media"
    MEDIA_URL: str = "/media"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

