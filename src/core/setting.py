from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

CONFIG_DIR = BASE_DIR / "src" / "core"

# env
load_dotenv(BASE_DIR / ".env")

SECREET_KEY_LOGS = os.getenv("SECREET_KEY_LOGS")
