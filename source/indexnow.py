"""Notify IndexNow only about changes observed on the live canonical site."""
import hashlib, json, pathlib, urllib.request, urllib.error, urllib.parse
HOST = "techbasics.pages.dev"
BASE = "https://" + HOST + "/"
KEY = "d8f722c5ea9948fca565856cf9abf07e"
STATE = pathlib.Path(".indexnow-state/state.json")
def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"TechBasics-IndexNow/1.0"}), timeout=30) as response:
        if response.status != 200 or response.geturl() != url:
            raise RuntimeError("Unexpected response or redirect: " + url)
        return response.read()
assert fetch(BASE + KEY + ".txt").decode().strip() == KEY
urls = sorted(set(fetch(BASE + "sitemap.txt").decode().split()))
assert urls and all(u.startswith(BASE) and urllib.parse.urlsplit(u).netloc == HOST for u in urls)
old = json.loads(STATE.read_text()) if STATE.exists() else {}
current = {u: hashlib.sha256(fetch(u)).hexdigest() for u in urls}
changed = [u for u in current if old.get(u) != current[u]]
for u in old.keys() - current.keys():
    try:
        fetch(u)
    except urllib.error.HTTPError as exc:
        if exc.code not in (404, 410):
            raise
        changed.append(u)
    else:
        raise RuntimeError("Removed sitemap URL still returns 200: " + u)
if changed:
    payload = json.dumps({"host":HOST,"key":KEY,"keyLocation":BASE+KEY+".txt","urlList":changed}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=payload, headers={"Content-Type":"application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as response:
        if response.status not in (200,202):
            raise RuntimeError("Unexpected IndexNow status: " + str(response.status))
        print("IndexNow HTTP", response.status, "URLs:", len(changed), *changed, sep="\n")
else:
    print("No live page changes; no submission needed.")
STATE.parent.mkdir(parents=True, exist_ok=True)
STATE.write_text(json.dumps(current, sort_keys=True))
