"""Tiny Etsy Open API v3 client for the manager. x-api-key is injected by the session proxy; OAuth tokens live in the
session scratchpad (never in the repo). Usage: from etsy_api import api; api("GET", "/application/users/me")."""
import json, os, time, urllib.request, urllib.parse, uuid

SCRATCH = os.environ.get("ETSY_SCRATCH", "/tmp/claude-0/-home-user-road-to-glory/d022f2fe-6b2d-57d4-ba28-2b2c85785b98/scratchpad")
TOK, PKCE = SCRATCH + "/etsy_tokens.json", SCRATCH + "/etsy_pkce.json"
BASE = "https://api.etsy.com/v3"
RELAY = "https://tichnun.netlify.app/api/etsy"  # owner-approved relay (session proxy strips Authorization for api.etsy.com)
STATS = SCRATCH + "/stats_token.txt"


def _tokens():
    t = json.load(open(TOK))
    if time.time() > t["obtained_at"] + t["expires_in"] - 120:
        p = json.load(open(PKCE))
        body = urllib.parse.urlencode({"grant_type": "refresh_token", "client_id": p["client_id"], "refresh_token": t["refresh_token"]}).encode()
        req = urllib.request.Request(BASE + "/public/oauth/token", data=body, headers={"Content-Type": "application/x-www-form-urlencoded"})
        n = json.load(urllib.request.urlopen(req)); n["obtained_at"] = int(time.time())
        json.dump(n, open(TOK, "w")); os.chmod(TOK, 0o600); t = n
    return t


def api(method, path, data=None, files=None, form=None):
    t = _tokens()
    headers = {"X-Etsy-Token": t["access_token"], "X-Stats-Token": open(STATS).read().strip()}
    body = None
    if files:  # multipart
        b = "----tp" + uuid.uuid4().hex
        parts = []
        for k, v in (form or {}).items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        for k, (fname, content, ctype) in files.items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{fname}"\r\nContent-Type: {ctype}\r\n\r\n'.encode() + content + b"\r\n")
        parts.append(f"--{b}--\r\n".encode())
        body = b"".join(parts); headers["Content-Type"] = "multipart/form-data; boundary=" + b
    elif form is not None:
        body = urllib.parse.urlencode(form, doseq=True).encode(); headers["Content-Type"] = "application/x-www-form-urlencoded"
    elif data is not None:
        body = json.dumps(data).encode(); headers["Content-Type"] = "application/json"
    p_, _, q = path.partition("?")
    url = RELAY + "?" + urllib.parse.urlencode({"path": "/v3" + p_}) + ("&" + q if q else "")
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as r:
            txt = r.read()
            return json.loads(txt) if txt else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {path} -> {e.code}: {e.read()[:600].decode(errors='replace')}")
