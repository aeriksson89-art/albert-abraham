"""Körs av GitHub Actions en gång om dagen. Hämtar statistik för publicerade avsnitt till statistik.json och statistik.md.
Läser bara, ändrar inget på Facebook. Nyckeln kommer från hemligheten FB_USER_TOKEN och skrivs aldrig ut."""
import json, os, pathlib, sys, time
from datetime import datetime

import requests
from publicera import G, NAMN, SIDA, TZ, Nej, call

UT, MD = pathlib.Path("statistik.json"), pathlib.Path("statistik.md")
MATT = {  # Facebooks namn -> vårt namn
    "blue_reels_play_count": "visningar", "fb_reels_total_plays": "visningar_med_omspel", "post_impressions_unique": "rackvidd",
    "post_video_avg_time_watched": "snitt_sek", "post_video_view_time": "total_sek", "post_video_followers": "nya_foljare",
    "post_video_social_actions": "interaktioner", "post_video_likes_by_reaction_type": "reaktioner", "post_video_retention_graph": "kvar_kurva"}
MS = {"post_video_avg_time_watched", "post_video_view_time"}  # Facebook svarar i millisekunder


def las(vid, tok, namn):
    d = call("GET", f"{G}/{vid}/video_insights", tok, params={"metric": ",".join(namn), "period": "lifetime"})
    ut = {}
    for x in d.get("data", []):
        v = (x.get("values") or [{}])[0].get("value")
        if x.get("name") in MATT and v is not None:
            ut[MATT[x["name"]]] = round(v / 1000, 1) if x["name"] in MS and isinstance(v, (int, float)) else v
    return ut


def hamta(vid, tok):
    kvar = list(MATT)
    try:
        return las(vid, tok, kvar)
    except Nej as x:
        if "(kod 100)" not in str(x):
            raise
    ut = {}  # något mått finns inte längre: ta dem ett i taget
    for m in kvar:
        try:
            ut.update(las(vid, tok, [m]))
        except Nej as x:
            if "(kod 100)" not in str(x):
                raise
            print(f"Måttet {m} gick inte att läsa för film {vid}: {x}")
    return ut


def tabell(st):
    f = lambda v: "–" if v is None else str(v).replace(".", ",")
    r = [f"# Statistik\n\nHämtad {st['hamtad']}. Få visningar ger osäkra siffror: jämför först när ett avsnitt har minst 100.\n",
         "| Avsnitt | Ute sedan | Visningar | Räckvidd | Snittid (s) | Nya följare |", "|---|---|---|---|---|---|"]
    for n, a in sorted(st["avsnitt"].items(), key=lambda x: -(x[1].get("visningar") or 0)):
        r.append(f"| {n} {a['titel'].split(' | ')[0]} | {a['publicerad'][:10]} | {f(a.get('visningar'))} | {f(a.get('rackvidd'))} | {f(a.get('snitt_sek'))} | {f(a.get('nya_foljare'))} |")
    return "\n".join(r) + "\n"


def main():
    user = os.environ.get("FB_USER_TOKEN", "").strip()
    if not user:
        sys.exit("STOPP: hemligheten FB_USER_TOKEN saknas i GitHub.")
    status = json.loads(pathlib.Path("status.json").read_text(encoding="utf-8"))
    ute = {n: v for n, v in status.items() if v["status"] == "schemalagd" and v["tid"] < time.time()}
    sida = call("GET", f"{G}/{SIDA}", user, params={"fields": "id,name,access_token"})
    if sida.get("name") != NAMN or not sida.get("access_token"):
        sys.exit("STOPP: nyckeln når inte sidan Albert & Abraham.")
    tok, nu = sida["access_token"], datetime.now(TZ)
    gammal = json.loads(UT.read_text(encoding="utf-8"))["avsnitt"] if UT.exists() else {}
    nya, fel = {}, []
    for n, v in sorted(ute.items(), key=lambda x: int(x[0])):
        try:
            d = hamta(v["video_id"], tok)
        except Nej as x:
            if any(k in str(x) for k in ("(kod 10)", "(kod 190)", "(kod 200)")):
                sys.exit(f"STOPP: nyckeln får inte läsa statistik (behörigheten read_insights krävs). Facebook svarade: {x}")
            fel.append(n)
            print(f"Avsnitt {n}: {x}")
            continue
        if not d:
            fel.append(n)
            continue
        meta = json.loads(pathlib.Path(f"ko/{n}/meta.json").read_text(encoding="utf-8"))
        hist = gammal.get(n, {}).get("historik", {})
        if d.get("visningar") is not None:
            hist[f"{nu:%Y-%m-%d}"] = d["visningar"]
        nya[n] = {"titel": meta["titel"], "publicerad": datetime.fromtimestamp(v["tid"], TZ).isoformat(timespec="minutes"), **d, "historik": hist}
    print(f"Statistik för {len(nya)} av {len(ute)} publicerade avsnitt." + (f" Utan siffror: {', '.join(fel)}." if fel else ""))
    if ute and not nya:
        sys.exit("STOPP: Facebook lämnade ingen statistik. Kontrollera behörigheten read_insights.")
    st = {"hamtad": f"{nu:%Y-%m-%d %H:%M}", "avsnitt": {**gammal, **nya}}
    UT.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    MD.write_text(tabell(st), encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except Nej as x:
        sys.exit(f"STOPP: Facebook svarade: {x}")
    except requests.RequestException as x:
        sys.exit(f"STOPP: anslutningen bröts ({type(x).__name__}).")
