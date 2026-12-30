"""Körs av GitHub Actions. Laddar upp godkända avsnitt i ko/ till YouTube, i nummerordning, 10 per dag.
Hemligheter: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (skrivs aldrig ut). youtube_status.json hindrar dubbletter.
  python youtube.py --prov   laddar upp ett avsnitt som privat, utan att bocka av det
  python youtube.py          schemalägger kön, men bara när YT_GRANSKAD=ja
Googles regel: videor från ett projekt som inte är granskat låses som privata. Därför väntar kön på granskningen."""
import json, os, pathlib, sys, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import requests

TOKEN = "https://oauth2.googleapis.com/token"
API = "https://www.googleapis.com/youtube/v3"
UP = "https://www.googleapis.com/upload/youtube/v3"
TZ, MAX = ZoneInfo("Europe/Stockholm"), 10
TIDER = [divmod(450 + 90 * i, 60) for i in range(MAX)]  # 07:30, 09:00 ... 21:00
ST = pathlib.Path("youtube_status.json")


class Nej(Exception):
    pass


def kolla(r):
    if r.status_code < 400:
        return r
    try:
        e = r.json().get("error", {})
    except ValueError:
        e = {}
    if isinstance(e, str):  # svar från inloggningen
        raise Nej("nyckeln gäller inte längre. Kör hamta_youtube_nyckel.py igen." if e == "invalid_grant" else e)
    orsak = (e.get("errors") or [{}])[0].get("reason", "")
    raise Nej(f"{e.get('message', 'HTTP-fel')} ({orsak or r.status_code})")


def spara(st):
    ST.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def nasta_tid(tidigast):
    dag = tidigast.date()
    while True:
        for h, m in TIDER:
            t = datetime(dag.year, dag.month, dag.day, h, m, tzinfo=TZ)
            if t >= tidigast:
                return t
        dag += timedelta(days=1)


def starta(tok, m, film, nar):
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False}
    if nar:
        status["publishAt"] = nar.astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")
    rent = lambda s: s.replace("<", "").replace(">", "")
    taggar = [o[1:] for o in m["text"].split() if o.startswith("#") and len(o) > 1]
    r = kolla(requests.post(f"{UP}/videos", params={"uploadType": "resumable", "part": "snippet,status"}, timeout=120,
        headers={"Authorization": f"Bearer {tok}", "X-Upload-Content-Type": "video/mp4",
                 "X-Upload-Content-Length": str(film.stat().st_size)},
        json={"snippet": {"title": rent(m["titel"])[:100], "description": rent(m["text"]), "tags": taggar,
                          "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "en"}, "status": status}))
    return r.headers["Location"]


def skicka(tok, url, film):
    """Skickar filen. Bryts det frågar vi YouTube hur långt den kom och fortsätter därifrån."""
    n, fran = film.stat().st_size, 0
    for forsok in range(6):
        try:
            with open(film, "rb") as f:
                f.seek(fran)
                r = requests.put(url, data=f, timeout=1800, headers={"Authorization": f"Bearer {tok}",
                    "Content-Length": str(n - fran), "Content-Range": f"bytes {fran}-{n - 1}/{n}"})
            if r.status_code < 300:
                return r.json()["id"]
            if r.status_code < 500 and r.status_code != 308:
                kolla(r)
        except requests.RequestException:
            pass
        time.sleep(2 ** forsok)
        try:
            r = requests.put(url, timeout=120, headers={"Authorization": f"Bearer {tok}",
                             "Content-Length": "0", "Content-Range": f"bytes */{n}"})
        except requests.RequestException:
            continue
        if r.status_code < 300:
            return r.json()["id"]
        if r.status_code == 308:
            fran = int(r.headers["Range"].split("-")[1]) + 1 if "Range" in r.headers else 0
    raise requests.ConnectionError("uppladdningen gick inte att slutföra")


def omslag(tok, vid, bild, n):
    try:
        kolla(requests.post(f"{UP}/thumbnails/set", params={"videoId": vid}, data=bild.read_bytes(), timeout=120,
                            headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"}))
    except (Nej, requests.RequestException, OSError) as x:
        print(f"Avsnitt {n}: omslaget kom inte med ({x if isinstance(x, Nej) else type(x).__name__}).")


def main():
    prov = "--prov" in sys.argv
    if not prov and os.environ.get("YT_GRANSKAD", "").strip().lower() != "ja":
        return print("Väntar: YT_GRANSKAD är inte 'ja'. Inget laddas upp.")
    env = {k: os.environ.get(k, "").strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    if saknas := [k for k, v in env.items() if not v]:
        sys.exit(f"STOPP: hemligheter saknas i GitHub: {', '.join(saknas)}")
    st = json.loads(ST.read_text(encoding="utf-8")) if ST.exists() else {}
    if any(v["status"] == "osäker" for v in st.values()):
        sys.exit("STOPP: ett avsnitt har osäker status. Kontrollera det i YouTube Studio och rätta youtube_status.json.")
    ko = sorted((int(p.parent.name), p) for p in pathlib.Path("ko").glob("*/meta.json"))
    ko = [(n, p, json.loads(p.read_text(encoding="utf-8"))) for n, p in ko if str(n) not in st]
    ko = [x for x in ko if x[2].get("godkand") is True]
    if not ko:
        return print("Inget att ladda upp.")
    tok = kolla(requests.post(TOKEN, timeout=60, data={"client_id": env["YT_CLIENT_ID"], "client_secret": env["YT_CLIENT_SECRET"],
                "refresh_token": env["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"})).json()["access_token"]
    kanal = kolla(requests.get(f"{API}/channels", params={"part": "snippet", "mine": "true"}, timeout=60,
                               headers={"Authorization": f"Bearer {tok}"})).json().get("items")
    if not kanal:
        sys.exit("STOPP: kontot har ingen YouTube-kanal.")
    print(f"Kanal: {kanal[0]['snippet']['title']}")
    if prov:
        n, p, m = ko[0]
        vid = skicka(tok, starta(tok, m, p.parent / "video.mp4", None), p.parent / "video.mp4")
        omslag(tok, vid, p.parent / "omslag.jpg", n)
        return print(f"Prov klart: avsnitt {n} ligger som privat, https://studio.youtube.com/video/{vid}/edit")
    for n, p, m in ko:
        if sum(v["skickad"] > time.time() - 86400 for v in st.values()) >= MAX:
            return print("Dagens 10 är uppladdade. Resten tas i kommande körningar.")
        nar = datetime.fromisoformat(m["publiceras"])
        nar = nar if nar.tzinfo else nar.replace(tzinfo=TZ)
        sist = datetime.fromtimestamp(max((v["tid"] for v in st.values()), default=0) + 60, TZ)
        nar = nasta_tid(max(nar, datetime.now(TZ) + timedelta(minutes=40), sist).astimezone(TZ))
        film = p.parent / "video.mp4"
        url = starta(tok, m, film, nar)
        st[str(n)] = {"status": "osäker", "tid": int(nar.timestamp()), "skickad": time.time()}
        spara(st)
        try:
            vid = skicka(tok, url, film)
        except Nej:  # YouTube sa uttryckligen nej, så inget ligger uppe
            st.pop(str(n))
            spara(st)
            raise
        st[str(n)].update(status="schemalagd", video_id=vid)
        spara(st)
        print(f"Avsnitt {n}: schemalagt till {nar:%Y-%m-%d %H:%M}", flush=True)
        omslag(tok, vid, p.parent / "omslag.jpg", n)


if __name__ == "__main__":
    try:
        main()
    except Nej as x:
        sys.exit(f"STOPP: YouTube svarade: {x}")
    except requests.RequestException as x:
        sys.exit(f"STOPP: anslutningen bröts ({type(x).__name__}).")
