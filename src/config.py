from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
INCOMING_DIR = DATA_DIR / "incoming"
OUTPUT_DIR = BASE_DIR / "output"

FIELDPULSE_API_KEY = os.getenv("FIELDPULSE_API_KEY_MU")
FIELDPULSE_BASE_URL = os.getenv("FIELDPULSE_BASE_URL")