"""
Settings — loads and validates all configuration from .env using Pydantic.
"""

from pydantic import BaseSettings, validator
from pathlib import Path


class Settings(BaseSettings):
    # Portal credentials
    bls_email: str
    bls_password: str

    # URLs
    base_url: str = "https://algeria.blsspainglobal.com"
    login_url: str = "https://algeria.blsspainglobal.com/Global/account/login"
    appointment_url: str = "https://algeria.blsspainglobal.com/Global/bls/VisaTypeVerification"

    # Appointment preferences
    center: str = "Oran"
    category: str = "Normal"
    visa_type: str = "Tourist"

    # Polling intervals (seconds)
    poll_interval_min: int = 25
    poll_interval_max: int = 55

    # Paths
    session_state_path: str = "config/storage_state.json"
    reports_dir: str = "reports"
    log_file: str = "logs/bot.log"
    log_level: str = "INFO"

    @validator("poll_interval_max")
    def max_must_exceed_min(cls, v, values):
        if "poll_interval_min" in values and v <= values["poll_interval_min"]:
            raise ValueError("poll_interval_max must be greater than poll_interval_min")
        return v

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
