"""Körs EN gång på din egen dator: python3 hamta_youtube_nyckel.py
Loggar in på YouTube i webbläsaren och visar nyckeln som ska in i GitHub som YT_REFRESH_TOKEN.
Behöver inget extra installerat. Dela aldrig det som skrivs ut."""
import getpass, http.server, json, secrets, urllib.parse as u, urllib.request as q, webbrowser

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
print("\nKanal:", k[0]["snippet"]["title"] if k else "INGEN KANAL HITTADES")
print("Är det fel kanal, kör om och välj en annan.\n\nYT_REFRESH_TOKEN:\n" + t["refresh_token"])
