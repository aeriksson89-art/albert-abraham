"""Körs av GitHub Actions. Schemalägger godkända avsnitt i ko/ som Reels på Facebook, i nummerordning.
Nyckeln kommer från hemligheten FB_USER_TOKEN och skrivs aldrig ut. status.json hindrar dubbletter."""
import json, os, pathlib, sys, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import requests

V, SIDA, NAMN, MAX = "v26.0", "104403921754655", "Albert & Abraham", 25
G, UP, TZ = f"https://graph.facebook.com/{V}", f"https://rupload.facebook.com/video-upload/{V}", ZoneInfo("Europe/Stockholm")
ST = pathlib.Path("status.json")


class Nej(Exception):
    sakert = False  # True när Facebook uttryckligen sagt nej


def call(m, url, tok, **k):
    h = {"Authorization": f"OAuth {tok}", **k.pop("headers", {})}
    r = requests.request(m, url, headers=h, timeout=k.pop("timeout", 120), **k)
    try:
        d = r.json()
    except ValueError:
        d = {}
    if r.status_code >= 400 or "error" in d:
        e = d.get("error", {})
        x = Nej(f"{e.get('error_user_msg') or e.get('message') or 'HTTP-fel'} (kod {e.get('code', r.status_code)})")
        x.sakert = 400 <= r.status_code < 500 or e.get("code") in (389, 6000, 6001)
        raise x
    return d


def spara(st):
    ST.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    st = json.loads(ST.read_text(encoding="utf-8")) if ST.exists() else {}
    if any(v["status"] == "osäker" for v in st.values()):
        sys.exit("STOPP: ett avsnitt har osäker status. Kontrollera det i Meta Business Suite och rätta status.json.")
    ko = sorted((int(p.parent.name), p) for p in pathlib.Path("ko").glob("*/meta.json"))
    ko = [(n, p, json.loads(p.read_text(encoding="utf-8"))) for n, p in ko if str(n) not in st]
    ko = [x for x in ko if x[2].get("godkand") is True]
    if not ko:
        return print("Inget att schemalägga.")
    user = os.environ.get("FB_USER_TOKEN", "").strip()
    if not user:
        return print("::warning::Hemligheten FB_USER_TOKEN saknas i GitHub. Avsnitten ligger kvar i kön.")
    sida = call("GET", f"{G}/{SIDA}", user, params={"fields": "id,name,access_token"})
    if sida.get("name") != NAMN or not sida.get("access_token"):
        sys.exit("STOPP: nyckeln når inte sidan Albert & Abraham.")
    tok = sida["access_token"]
    for n, p, m in ko:
        nu = datetime.now(TZ)
        if sum(v.get("skickad", 0) > time.time() - 86400 for v in st.values()) >= MAX:
            return print("Dygnsgränsen är nådd. Resten tas i nästa körning.")
        nar = datetime.fromisoformat(m["publiceras"])
        nar = nar if nar.tzinfo else nar.replace(tzinfo=TZ)
        sist = max((v["tid"] for v in st.values()), default=0)
        ts = int(max(nar.timestamp(), (nu + timedelta(minutes=40)).timestamp(), sist + 600))  # aldrig före föregående avsnitt
        film = p.parent / "video.mp4"
        print(f"Avsnitt {n}: laddar upp", flush=True)
        vid = call("POST", f"{G}/{SIDA}/video_reels", tok, data={"upload_phase": "start"})["video_id"]
        with open(film, "rb") as f:
            call("POST", f"{UP}/{vid}", tok, data=f, timeout=1800,
                 headers={"offset": "0", "file_size": str(film.stat().st_size), "Content-Type": "application/octet-stream"})
        st[str(n)] = {"status": "osäker", "video_id": vid, "tid": ts, "skickad": time.time()}
        spara(st)
        try:
            call("POST", f"{G}/{SIDA}/video_reels", tok, data={"upload_phase": "finish", "video_id": vid, "video_state": "SCHEDULED",
                 "scheduled_publish_time": ts, "title": m["titel"], "description": m["text"]})
        except Nej as x:
            if x.sakert:
                st.pop(str(n))
                spara(st)
            raise
        st[str(n)]["status"] = "schemalagd"
        spara(st)
        print(f"Avsnitt {n}: schemalagt till {datetime.fromtimestamp(ts, TZ):%Y-%m-%d %H:%M}")
        try:
            call("POST", f"{G}/{vid}/thumbnails", tok, data={"is_preferred": "true"},
                 files={"source": ("omslag.jpg", (p.parent / "omslag.jpg").read_bytes(), "image/jpeg")})
        except (Nej, requests.RequestException, OSError) as x:
            print(f"Avsnitt {n}: omslaget kom inte med ({x if isinstance(x, Nej) else type(x).__name__}).")


if __name__ == "__main__":
    try:
        main()
    except Nej as x:
        sys.exit(f"STOPP: Facebook svarade: {x}")
    except requests.RequestException as x:
        sys.exit(f"STOPP: anslutningen bröts ({type(x).__name__}).")
