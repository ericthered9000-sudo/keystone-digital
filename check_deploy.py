#!/usr/bin/env python3
"""Check if the latest Vercel deploy went through"""
import urllib.request, urllib.error, json, time

TOKEN = open("/home/james/.openclaw/workspace/keystone-digital/.vercel-token").read().strip()
TEAM_ID = "team_3sBjsy5kTj1cCqZFMdZGnKZ2"

def api(path):
    url = f"https://api.vercel.com/{path}"
    if TEAM_ID:
        sep = "&" if "?" in url else "?"
        url += f"{sep}teamId={TEAM_ID}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {TOKEN}"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return {"error": e.code, "message": e.read().decode()[:500]}

# Check deployments
deps = api("v6/deployments?limit=5")
if "error" in deps:
    print(f"API Error: {deps}")
else:
    deployments = deps.get("deployments", [])
    if not deployments:
        print("No deployments found")
    else:
        for d in deployments:
            url = d.get("url", "?")
            state = d.get("state", "?")
            target = d.get("target", "N/A")
            created = d.get("createdAt", "?")
            print(f"URL: {url}")
            print(f"State: {state}")
            print(f"Target: {target}")
            print(f"Created: {created}")
            print("---")

# Check production domain
print("\n=== Production domain check ===")
req2 = urllib.request.Request("https://keystonedigitalcorp.com/")
try:
    with urllib.request.urlopen(req2, timeout=10) as resp:
        body = resp.read().decode()
        if "play.google.com" in body and "decisiontarot" in body:
            print("LIVE: Play Store link found on homepage")
        else:
            print("STALE: Old content still on homepage")
            # Show tarot section
            for line in body.split("\n"):
                if "tarot" in line.lower():
                    print(f"  {line.strip()[:120]}")
except Exception as e:
    print(f"Error checking production: {e}")
