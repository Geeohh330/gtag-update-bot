import os
import subprocess
import requests

WEBHOOK = os.environ["https://discord.com/api/webhooks/1469860325506678978/oxHaXjaN8kq1OirEQkbb4ZE2lkgNHhZXk1sPvz9vrhLnH8BaU32_rdjmaspT4OvDSv9w"]

commit = subprocess.check_output(
    ["git", "rev-parse", "HEAD"]
).decode().strip()

last = open("last_commit.txt").read() if os.path.exists("last_commit.txt") else ""

if commit != last:
    requests.post(WEBHOOK, json={
        "content": "🟣 GTAG UpdateTracker repo updated!"
    })
    open("last_commit.txt", "w").write(commit)
