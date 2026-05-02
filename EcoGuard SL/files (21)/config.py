"""
EcoGuard SL — config.py
Single source of truth for all environment variables.
Import this module instead of calling os.getenv() anywhere else.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ── AI / LLM ──────────────────────────────────────────────
GROQ_API_KEY: str      = os.getenv("GROQ_API_KEY", "")

# ── Air Quality Data ──────────────────────────────────────
WAQI_API_KEY: str      = os.getenv("WAQI_API_KEY", "")

# ── Telegram ──────────────────────────────────────────────
TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID: str   = os.getenv("TELEGRAM_CHAT_ID", "")

# ── Agent Behaviour ───────────────────────────────────────
POLL_INTERVAL: int      = int(os.getenv("POLL_INTERVAL_SECONDS", 60))
ALERT_AQI: int          = int(os.getenv("ALERT_AQI_THRESHOLD", 150))
ALERT_NO2: int          = int(os.getenv("ALERT_NO2_THRESHOLD", 40))
HB_MINUTES: int         = int(os.getenv("TELEGRAM_HEARTBEAT_MINUTES", 30))

WHO_NO2_LIMIT: float    = 40.0   # μg/m³  annual mean
WHO_PM25_LIMIT: float   = 15.0   # μg/m³  annual mean (2021 guideline)


def validate() -> None:
    """Raise EnvironmentError if any critical key is missing."""
    required = {
        "GROQ_API_KEY":      GROQ_API_KEY,
        "WAQI_API_KEY":      WAQI_API_KEY,
        "TELEGRAM_BOT_TOKEN": TELEGRAM_BOT_TOKEN,
        "TELEGRAM_CHAT_ID":  TELEGRAM_CHAT_ID,
    }
    missing = [k for k, v in required.items() if not v]
    if missing:
        raise EnvironmentError(
            f"[EcoGuard SL] Missing required env vars: {', '.join(missing)}\n"
            "Copy .env.example → .env and fill in your keys."
        )
