# API Explorer — Live Data, Beautifully Explored

## 🚀 Live Demo
https://tirthxoxo.github.io/api/

![API Explorer live](https://tirthxoxo.github.io/screenshots/api-explorer.svg)

**Live demo:** https://tirthxoxo.github.io/api/

## About
API Explorer is a minimal Swiss-editorial web app by Tirth Darji that explores real public APIs live in the browser — no keys, no signup. Search any city for weather, or any GitHub username for a full profile breakdown.

## Features
- Weather explorer (Open-Meteo): city search with live suggestions, current conditions, 24-hour temperature chart, 7-day forecast with range bars
- GitHub profile finder: avatar, stats, top repositories by stars, language chart
- Opens pre-loaded with Gandhinagar weather and @tirthxoxo GitHub profile
- Loading, error and rate-limit states with clearly labelled offline sample fallback
- Session search-history chips and visible GET endpoint lines for learning APIs
- Fully responsive, fast, no backend

## Stack
HTML · CSS · JavaScript · Open-Meteo API · GitHub REST API

## How to install / run
### Use instantly (no install)
Open https://tirthxoxo.github.io/api/ — works on phone and laptop.

### Run locally
```bash
git clone https://github.com/tirthxoxo/api-explorer.git
cd api-explorer
python -m http.server 8000
# open http://localhost:8000
```
No API keys or environment variables needed — both APIs are free and public.

## Author
Tirth Darji — [github.com/tirthxoxo](https://github.com/tirthxoxo) · https://tirthxoxo.github.io
© 2026 Darji Tirthkumar Ketankumar

## Languages & architecture
- **HTML/CSS/JavaScript** — Swiss minimal frontend (live)
- **Python** — `backend/proxy.py` caching proxy for Open-Meteo + GitHub (TTL cache, rate-limit friendly)
- **TypeScript** — `src/types.ts` typed API responses + proxy client with direct-API fallback

### Run backend
```bash
python3 backend/proxy.py         # http://localhost:8001/health
cd backend && python3 -m unittest test_proxy -v
```
