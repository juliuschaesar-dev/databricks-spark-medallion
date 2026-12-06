"""Central configuration, sourced from environment variables (.env.uc, plus .env for local credentials)."""
import os
from pathlib import Path

from dotenv import load_dotenv

# .env.uc: non-secret UC layout, committed and deployed with the bundle (repo root).
# .env: credentials, gitignored, local only.
load_dotenv(Path(__file__).resolve().parents[2] / ".env.uc")
load_dotenv()


def _env(key: str) -> str:
    try:
        return os.environ[key]
    except KeyError:
        raise RuntimeError(
            f"Missing required environment variable {key}; set it in .env (see .env.example)"
        ) from None


CATALOG = _env("UC_CATALOG")
BRONZE_SCHEMA = _env("UC_BRONZE_SCHEMA")
SILVER_SCHEMA = _env("UC_SILVER_SCHEMA")
GOLD_SCHEMA = _env("UC_GOLD_SCHEMA")
LANDING_VOLUME = _env("UC_LANDING_VOLUME")
SOURCE_VOLUME_PATH = _env("SOURCE_VOLUME_PATH")


def table(schema: str, name: str) -> str:
    """Fully-qualified three-level Unity Catalog table name."""
    return f"{CATALOG}.{schema}.{name}"
