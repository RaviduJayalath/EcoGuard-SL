"""EcoGuard SL — Telegram bot alerts."""
import requests
from datetime import datetime
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

BASE = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

def _send(text, parse_mode="Markdown"):
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print(f"[Telegram] No credentials — msg:\n{text}"); return False
    try:
        r = requests.post(BASE, json={"chat_id":TELEGRAM_CHAT_ID,"text":text,"parse_mode":parse_mode}, timeout=10)
        return r.status_code==200
    except Exception as e:
        print(f"[Telegram] Error: {e}"); return False

def send_heartbeat(node_count, critical):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return _send(f"💚 *EcoGuard SL — Heartbeat*\n`{ts} IST`\n\n📡 Nodes: *{node_count}*\n🔴 Critical: *{critical}*\n🟢 Agent running")

def send_critical_alert(district, aqi, no2, reasoning):
    return _send(f"🚨 *CRITICAL ALERT*\n\n📍 *{district}*\n💨 AQI: *{aqi}*\n🧪 NO₂: *{no2} μg/m³*\n\n🤖 _{reasoning}_")

def send_policy_digest(policies):
    lines = ["📋 *Policy Digest — EcoGuard SL*\n"]
    for p in policies[:8]:
        icon = "🔴" if p.get("priority")=="Critical" else "🟡" if p.get("priority")=="High" else "🟢"
        lines.append(f"{icon} *{p['district']}*: {p['action']}")
    return _send("\n".join(lines))
