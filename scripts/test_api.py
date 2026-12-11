# API-Football bağlantı testi: anahtar çalışıyor mu, güncel sezon verisi geliyor mu?
import os, json, urllib.request

KEY = os.environ["API_FOOTBALL_KEY"].strip()
BASE = "https://v3.football.api-sports.io"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"x-apisports-key": KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

s = get("/status")
r = s.get("response")
if isinstance(r, dict):
    print("Plan:", json.dumps(r.get("subscription"), ensure_ascii=False))
    print("Bugunku istekler:", json.dumps(r.get("requests"), ensure_ascii=False))
else:
    print("Status hatasi:", s.get("errors"))

for season in (2026, 2025):
    f = get(f"/fixtures?league=203&season={season}&status=FT")
    print(f"Super Lig sezon {season}: {f.get('results')} bitmis mac | hatalar: {f.get('errors')}")
    if f.get("results"):
        fx = f["response"][-1]
        st = get(f"/fixtures/statistics?fixture={fx['fixture']['id']}")
        print("Ornek mac:", fx["teams"]["home"]["name"], fx["goals"]["home"], "-",
              fx["goals"]["away"], fx["teams"]["away"]["name"], fx["fixture"]["date"][:10])
        for team in st.get("response", []):
            vals = {x["type"]: x["value"] for x in team["statistics"]}
            print("  ", team["team"]["name"], json.dumps({k: vals.get(k) for k in
                  ["Corner Kicks", "Yellow Cards", "Red Cards", "Offsides", "Fouls", "Total Shots"]}, ensure_ascii=False))
        print("Mevcut istatistik turleri:", [x["type"] for x in (st.get("response") or [{"statistics": []}])[0]["statistics"]])
        print("Istatistik hatalari:", st.get("errors"))
        break
