#!/usr/bin/env python3
"""Check Vercel project settings and deploy status"""
import json, urllib.request, sys
from urllib.error import HTTPError

TOKEN = open(".vercel-token").read().strip()
TEAM_ID = "team_3sBjsy5kTj1cCqZFMdZGnKZ2"
PROJECT_ID = "prj_EoXsUgHIpKEHQqXFuiM2zsJ76I6U"

def api(path):
    url = f"https://api.vercel.com/{path}"
    if TEAM_ID:
        sep = "&" if "?" in url else "?"
        url += f"{sep}teamId={TEAM_ID}"
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {TOKEN}"
    })
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except HTTPError as e:
        return {"error": e.code, "message": e.read().decode()[:500]}

# 1) Project details - check GitHub integration
print("=== PROJECT SETTINGS ===")
proj = api(f"v9/projects/{PROJECT_ID}")
if "link" in proj:
    print(f"GitHub: {proj['link'].get('type','NONE')}")
    print(f"Repo: {proj['link'].get('repo','N/A')}")
    print(f"Branch: {proj['link'].get('branch','N/A')}")
    print(f"Root Dir: {proj['link'].get('rootDirectory','N/A')}")
else:
    print("No GitHub integration!")
    print(f"Framework: {proj.get('framework','N/A')}")
    print(f"Node: {proj.get('nodeVersion','N/A')}")

# 2) Recent deployments
print("\n=== RECENT DEPLOYMENTS ===")
deps = api("v6/deployments?limit=5")
for d in deps.get("deployments", []):
    print(f"  {d.get('url','?'):50s} state={d.get('state','?'):12s} target={d.get('target','N/A')}")

# 3) Check if the latest commit triggered a deploy
print("\n=== LATEST GIT-BASED DEPLOY ===")
latest_deps = api("v6/deployments?limit=3")
for d in latest_deps.get("deployments", []):
    meta = d.get("meta", {})
    if meta.get("githubCommitRef"):
        print(f"  From commit: {meta.get('githubCommitMessage','?')[:60]}")
        print(f"  Branch: {meta.get('githubCommitRef')}")
        print(f"  SHA: {meta.get('githubCommitSha','?')[:12]}")
        print(f"  State: {d.get('state')}")
        print(f"  URL: {d.get('url')}")
        print()