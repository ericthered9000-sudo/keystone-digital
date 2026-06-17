#!/usr/bin/env python3
"""Check Vercel project status - no token in code, reads from file"""
import json, urllib.request
from urllib.error import HTTPError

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
    except HTTPError as e:
        return {"error": e.code, "message": e.read().decode()[:500]}

# Project info
p = api("v9/projects/prj_EoXsUgHIpKEHQqXFuiM2zsJ76I6U")
if "error" in p:
    print(f"PROJECT ERROR: {p}")
else:
    link = p.get("link", {})
    print(f"GitHub integration: {link.get('type', 'NONE')}")
    print(f"Repo: {link.get('repo', 'N/A')}")
    print(f"Framework: {p.get('framework', 'N/A')}")

# Recent deployments
print("\n=== Recent Deployments ===")
deps = api("v6/deployments?limit=10")
if "error" in deps:
    print(f"DEPLOY ERROR: {deps}")
else:
    for d in deps.get("deployments", []):
        meta = d.get("meta", {})
        git_msg = meta.get("githubCommitMessage", "")[:50]
        print(f"  {d.get('url','?'):45s} state={d.get('state','?'):10s} target={d.get('target','?'):10s} msg={git_msg}")