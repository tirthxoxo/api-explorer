"""Transform Open-Meteo / GitHub payloads into compact UI models."""
def weather_summary(payload):
    cur=payload.get("current",{}); daily=payload.get("daily",{})
    days=[]
    for i,date in enumerate(daily.get("time",[])):
        days.append({"date":date,"max":daily.get("temperature_2m_max",[None]*99)[i],
                     "min":daily.get("temperature_2m_min",[None]*99)[i]})
    return {"temperature":cur.get("temperature_2m"),"wind":cur.get("wind_speed_10m"),
            "humidity":cur.get("relative_humidity_2m"),"days":days,
            "warmest":max(days,key=lambda d:d["max"] or -999) if days else None}
def hourly_points(payload,limit=24):
    h=payload.get("hourly",{}); times=h.get("time",[]); temps=h.get("temperature_2m",[])
    return [{"time":t,"temp":temps[i]} for i,t in enumerate(times[:limit])]
def github_summary(user,repos):
    langs={}
    for r in repos:
        if r.get("language"): langs[r["language"]]=langs.get(r["language"],0)+1
    top=sorted(repos,key=lambda r:r.get("stargazers_count",0),reverse=True)[:5]
    return {"login":user.get("login"),"followers":user.get("followers"),
            "public_repos":user.get("public_repos"),"languages":langs,
            "top_repos":[{"name":r["name"],"stars":r.get("stargazers_count",0)} for r in top],
            "total_stars":sum(r.get("stargazers_count",0) for r in repos)}
def cache_key(kind,query): return f"{kind}:{(query or '').strip().lower()}"
