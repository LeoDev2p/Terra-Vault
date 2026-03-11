import os
from pathlib import Path

from argon2 import PasswordHasher
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent.parent

# env
load_dotenv(ROOT / ".env.example")

SECREET_KEY_LOGS = os.getenv("SECREET_KEY_LOGS")

# path file database
DB_PATH = ROOT / os.getenv("DB_PATH")
LOGS_PATH = ROOT / os.getenv("LOGS_DIR")

# Settting argon2
PH = PasswordHasher(
    time_cost=4,
    memory_cost=65536,
    parallelism=2,
    hash_len=32,
    salt_len=16,
    encoding="utf-8",
)

# Fernet salt
SALT_FERNET = os.getenv("SALT_LOGS")
