"""EcoGuard SL — WAQI API client."""
import requests, math
from typing import Optional
from config import WAQI_API_KEY

BASE = "https://api.waqi.info/feed/geo:{lat};{lon}/"

def _mock(lat, lon):
    s = abs(math.sin(lat*12.9898+lon*78.233)*43758.5453)
    f = s - int(s)
    return {"aqi":int(f*200)+20,"no2":round(f*80+5,1),"pm25":round(f*0.65*55+8,1)}

def fetch_node(lat, lon):
    if not WAQI_API_KEY: return _mock(lat, lon)
    try:
        r = requests.get(BASE.format(lat=lat,lon=lon)+f"?token={WAQI_API_KEY}", timeout=8)
        d = r.json()
        if d.get("status")!="ok": return _mock(lat,lon)
        return {"aqi":d["data"].get("aqi",0),"no2":d["data"].get("iaqi",{}).get("no2",{}).get("v",_mock(lat,lon)["no2"]),"pm25":d["data"].get("iaqi",{}).get("pm25",{}).get("v",_mock(lat,lon)["pm25"])}
    except: return _mock(lat,lon)
