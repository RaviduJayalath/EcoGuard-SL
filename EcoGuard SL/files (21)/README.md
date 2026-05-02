# ⬡ EcoGuard SL

Autonomous air quality monitoring for 25 Sri Lankan district bus stands.

## Quick Start

```bash
# 1. Clone & install
pip install -r requirements.txt

# 2. Configure keys
cp .env.example .env
# Edit .env with your API keys

# 3. Launch dashboard
streamlit run app.py

# 4. Start autonomous agent (separate terminal)
python agent.py
```

## File Structure

```
ecoguard_sl/
├── .env                  ← Your secrets (never commit)
├── .env.example          ← Template — safe to commit
├── .gitignore
├── config.py             ← All env vars loaded here
├── nodes.py              ← 25 district node definitions
├── agent.py              ← Autonomous polling agent
├── app.py                ← Streamlit launcher
├── dashboard.html        ← Full interactive UI
├── requirements.txt
└── utils/
    ├── waqi.py           ← WAQI API client + mock fallback
    ├── ai.py             ← Anthropic reasoning client
    └── telegram.py       ← Telegram bot alerts
```

## API Keys Needed

| Key | Where to get |
|-----|-------------|
| `ANTHROPIC_API_KEY` | console.anthropic.com |
| `WAQI_API_KEY` | aqicn.org/data-platform/token |
| `TELEGRAM_BOT_TOKEN` | @BotFather on Telegram |
| `TELEGRAM_CHAT_ID` | @userinfobot on Telegram |

Keys are loaded from `.env` only — never hardcoded, never shown in the UI.
