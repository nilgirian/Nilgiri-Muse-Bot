#!/usr/bin/env python3
"""Session preflight: local SOP/script copies vs repo main (source of truth).
Read-only. Exit 0 = all match, 1 = drift found."""
import base64, hashlib, json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
BASE = "https://api.github.com/repos/nilgirian/Nilgiri-Muse-Bot"
FILES = [
    ("~/workspace/nilgiri/DRIVER_BRIEF_TEMPLATE.md", "DRIVER_BRIEF_TEMPLATE.md"),
    ("~/workspace/nilgiri/LESSONS_LEARNED.md", "LESSONS_LEARNED.md"),
    ("~/workspace/nilgiri/OPERATOR_RUNBOOK.md", "OPERATOR_RUNBOOK.md"),
    ("~/workspace/nilgiri/run/closeout_check.py", "run/closeout_check.py"),
    ("~/workspace/nilgiri/run/xp_chart.py", "run/xp_chart.py"),
]
import os
drift = 0
for local, repo in FILES:
    path = os.path.expanduser(local)
    try:
        data = open(path, "rb").read()
    except OSError as e:
        print(f"MISSING local {repo}: {e}"); drift += 1; continue
    local_sha = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    req = urllib.request.Request(f"{BASE}/contents/{repo}?ref=main")
    req.add_header("Accept", "application/vnd.github+json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com"])
    try:
        meta = read_json_response(urllib.request.urlopen(req))
    except Exception as e:
        print(f"UNCHECKED {repo}: {e}"); drift += 1; continue
    if meta.get("sha") == local_sha:
        print(f"OK    {repo} matches main")
    else:
        print(f"DRIFT {repo}: local != main (sync before launch)"); drift += 1
print("PREFLIGHT CLEAN" if drift == 0 else f"PREFLIGHT: {drift} item(s) need attention")
sys.exit(0 if drift == 0 else 1)
