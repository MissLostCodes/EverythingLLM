from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

CHROMA_DIR = BASE_DIR / "app" / "db" / "chroma"

RATE_LIMIT_REQUESTS = 30
RATE_LIMIT_WINDOW = 60  # seconds
