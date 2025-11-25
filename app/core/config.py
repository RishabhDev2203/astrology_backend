from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # App Configuration
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    PROJECT_NAME: str = "Astrology Backend"
    VERSION: str = "0.1.0"
    
    # Database
    DATABASE_URL: str = "mysql+pymysql://root:root@localhost:3306/astrology_db"
    
    # JWT Configuration
    JWT_SECRET_KEY: str = "5FuqcBwILmBECcpw1_ao6cokB-St5cHa1hntp60qBG0"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # OTP Configuration
    OTP_EXPIRE_MINUTES: int = 5
    OTP_LENGTH: int = 6
    
    # CORS
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    
    @property
    def allowed_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

