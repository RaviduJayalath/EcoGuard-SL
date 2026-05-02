"""
EcoGuard SL — Autonomous Agent
Polls WAQI, reasons with AI, fires Telegram alerts.
Run: python agent.py
"""
import time
import schedule
from datetime import datetime
from nodes import NODES
from waqi import fetch_node
from ai import reason_all_nodes
from telegram import send_heartbeat, send_critical_alert, send_policy_digest
from config import validate, POLL_INTERVAL, ALERT_AQI, ALERT_NO2, HB_MINUTES, GROQ_API_KEY

def log(msg: str) -> None:
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")


def poll_cycle() -> None:
    log("=== Poll cycle starting ===")
    for node in NODES:
        data = fetch_node(node.lat, node.lon)
        if data:
            node.aqi, node.no2, node.pm25 = data["aqi"], data["no2"], data["pm25"]
            log(f"  {node.district}: AQI={node.aqi}, NO2={node.no2}")

    critical = [n for n in NODES if n.aqi and n.aqi > ALERT_AQI]
    no2_over = [n for n in NODES if n.no2 and n.no2 > ALERT_NO2]

    for node in critical:
        send_critical_alert(node.district, node.aqi, node.no2,
                            f"AQI {node.aqi} exceeds threshold {ALERT_AQI}.")

    if GROQ_API_KEY:
        summary = "\n".join(
            f"{n.district}: AQI={n.aqi}, NO2={n.no2}μg/m³, PM25={n.pm25}μg/m³"
            for n in NODES if n.aqi is not None
        )
        try:
            result = reason_all_nodes(summary, [n.district for n in critical])
            log(f"AI reasoning: {result.get('reasoning','')}")
            if result.get("policies"):
                send_policy_digest(result["policies"])
        except Exception as e:
            log(f"AI error: {e}")

    log(f"Cycle done. Critical: {len(critical)}, NO2 violations: {len(no2_over)}")


def heartbeat() -> None:
    critical = len([n for n in NODES if n.aqi and n.aqi > ALERT_AQI])
    send_heartbeat(len(NODES), critical)
    log("Heartbeat sent to Telegram")


if __name__ == "__main__":
    validate()
    log("EcoGuard SL agent starting…")
    poll_cycle()
    schedule.every(POLL_INTERVAL).seconds.do(poll_cycle)
    schedule.every(HB_MINUTES).minutes.do(heartbeat)
    while True:
        schedule.run_pending()
        time.sleep(5)
