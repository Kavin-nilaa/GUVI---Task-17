"""Project settings. Credentials are read from environment variables / .env only."""
import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    login_url: str = "https://app.zenclass.in/login"
    timeout_ms: int = 20_000
    email: str = field(default=os.getenv("ZEN_EMAIL", ""), repr=False)
    password: str = field(default=os.getenv("ZEN_PASSWORD", ""), repr=False)
