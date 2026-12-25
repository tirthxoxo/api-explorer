"""API Explorer backend proxy/cache — Python stdlib only.
Caches Open-Meteo + GitHub responses (TTL) so the frontend is faster and
rate-limit friendly. Run: python3 backend/proxy.py -> :8001
Endpoints: /health /api/weather?lat=23.21&lon=72.68 /api/github/<user>
"""
import json, time, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class TTLCache:
    def __init__(self, ttl=300): self.ttl, self.store = ttl, {}
    def get(self, key):
        hit = self.store.get(key)
        return hit[1] if hit and time.time() - hit[0] < self.ttl else None
    def set(self, key, value): self.store[key] = (time.time(), value)

cache = TTLCache()
def fetch_json(url, opener=None):
    cached = cache.get(url)
    if cached is not None: return cached, True
    open_fn = opener or (lambda u: urllib.request.urlopen(u, timeout=8).read())
    data = json.loads(open_fn(url)); cache.set(url, data); return data, False

def weather_url(lat, lon):
    return (f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            "&current=temperature_2m,weather_code&hourly=temperature_2m&daily=temperature_2m_max,temperature_2m_min&timezone=auto")
def github_url(user): return f"https://api.github.com/users/{user}"

class Handler(BaseHTTPRequestHandler):
    def _json(self, obj, code=200):
        body = json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type", "application/json"); self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        try:
            if u.path == "/health": self._json({"status": "ok", "service": "api-explorer-proxy", "cache_entries": len(cache.store)})
            elif u.path == "/api/weather":
                data, hit = fetch_json(weather_url(q["lat"][0], q["lon"][0])); self._json({"cached": hit, "data": data})
            elif u.path.startswith("/api/github/"):
                data, hit = fetch_json(github_url(u.path.split("/")[-1])); self._json({"cached": hit, "data": data})
            else: self._json({"error": "not found"}, 404)
        except Exception as e: self._json({"error": str(e)}, 502)
    def log_message(self, *a): pass

if __name__ == "__main__":
    print("API Explorer proxy on http://localhost:8001"); HTTPServer(("0.0.0.0", 8001), Handler).serve_forever()
