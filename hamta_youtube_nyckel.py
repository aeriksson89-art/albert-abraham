"""Körs EN gång på din egen dator: python3 hamta_youtube_nyckel.py
Läser filen client_secret*.json som du laddade ner från Google, loggar in på YouTube i webbläsaren och
lägger de tre nycklarna som hemligheter i GitHub (via gh). Finns inte gh visas de så att du kan klistra in dem själv.
Behöver inget extra installerat. Dela aldrig nycklarna."""
import getpass, http.server, json, pathlib, secrets, shutil, subprocess, urllib.parse as u, urllib.request as q, webbrowser

REPO = "aeriksson89-art/albert-abraham"

SCOPE = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"
svar, state = {}, secrets.token_urlsafe(24)


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        d = dict(u.parse_qsl(u.urlparse(self.path).query))
        ok = d.get("state") == state
        if ok:
            svar.update(d)
        self.send_response(200 if ok else 400)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write("Klart. Gå tillbaka till terminalen.".encode() if ok else b"")

    def log_message(self, *a):
        pass


filer = [f for d in (pathlib.Path.cwd(), *(pathlib.Path.home() / m for m in ("Downloads", "Hämtningar", "Hämtade filer", "Desktop", "Skrivbord")))
         if d.is_dir() for f in d.glob("client_secret*.json")]
cid = hem = ""
for f in sorted(filer, key=lambda f: f.stat().st_mtime, reverse=True):
    d = json.loads(f.read_text(encoding="utf-8")).get("installed", {})
    if d.get("client_id") and d.get("client_secret"):
        cid, hem = d["client_id"], d["client_secret"]
        print("Använder", f)
        break
if not cid:
    print("Hittade ingen client_secret-fil, så klistra in uppgifterna.")
    cid = input("Client ID: ").strip()
    hem = getpass.getpass("Client secret (syns inte när du klistrar in): ").strip()
s = http.server.HTTPServer(("127.0.0.1", 0), H)
till = f"http://127.0.0.1:{s.server_port}"
lank = "https://accounts.google.com/o/oauth2/v2/auth?" + u.urlencode({"client_id": cid, "redirect_uri": till,
    "response_type": "code", "scope": SCOPE, "access_type": "offline", "prompt": "consent", "state": state})
print("\nLogga in och välj rätt YouTube-kanal. Öppnas inget, klistra in länken själv:\n" + lank)
webbrowser.open(lank)
while not svar:
    s.handle_request()
if "code" not in svar:
    raise SystemExit(f"Avbrutet: {svar.get('error')}")
t = json.load(q.urlopen("https://oauth2.googleapis.com/token", u.urlencode({"client_id": cid, "client_secret": hem,
    "code": svar["code"], "redirect_uri": till, "grant_type": "authorization_code"}).encode()))
k = json.load(q.urlopen(q.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true",
    headers={"Authorization": "Bearer " + t["access_token"]}))).get("items", [])
if not k:
    raise SystemExit("Ingen YouTube-kanal hittades på det valet. Kör om och välj rätt kanal.")
print("\nKanal:", k[0]["snippet"]["title"])
if input("Är det rätt kanal? (j/n) ").strip().lower() not in ("j", "ja", "y"):
    raise SystemExit("Inget sparat. Kör om och välj rätt kanal.")
hemligheter = {"YT_CLIENT_ID": cid, "YT_CLIENT_SECRET": hem, "YT_REFRESH_TOKEN": t["refresh_token"]}
gh = shutil.which("gh")
if gh and all(subprocess.run([gh, "secret", "set", n, "--repo", REPO], input=v, text=True).returncode == 0
              for n, v in hemligheter.items()):
    print("\nKlart! Alla tre hemligheter ligger i GitHub.")
else:
    print(f"\nLägg in de här tre på https://github.com/{REPO}/settings/secrets/actions/new")
    for n, v in hemligheter.items():
        print(f"\n{n}\n{v}")
