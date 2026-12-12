"""Walking routes from nearby stations to Golden Cross House (routing.openstreetmap.de, foot)."""
import json, os, urllib.request
HOME = [-0.12610, 51.50830]
ST = {
  "Charing Cross": {"zh": "查令十字站", "start": [-0.12440, 51.50790]},
  "Embankment": {"zh": "Embankment 站", "start": [-0.12238, 51.50710]},
  "Leicester Square": {"zh": "Leicester Square 站", "start": [-0.12810, 51.51130]},
}
out = {}
for n, s in ST.items():
    a, b = s["start"], HOME
    u = f"https://routing.openstreetmap.de/routed-foot/route/v1/foot/{a[0]},{a[1]};{b[0]},{b[1]}?overview=full&geometries=geojson"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "uxc-concept/1.0"})))["routes"][0]
    mins = max(1, round(r["distance"] / 80))  # 80 m a minute
    out[n] = {"zh": s["zh"], "start": a, "dist": round(r["distance"]), "min": mins, "osrm_min": round(r["duration"] / 60, 1), "coords": [[round(x, 5), round(y, 5)] for x, y in r["geometry"]["coordinates"]]}
    print(n, out[n]["dist"], "m", mins, "min")
json.dump(out, open(os.path.join(os.path.dirname(__file__), "routes.json"), "w"))
