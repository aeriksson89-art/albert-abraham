import asyncio,sys,subprocess,base64,http.server,threading,os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)));E=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main(mode,*a):
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('FEL',e))
        await pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html?{E}');await pg.evaluate("Promise.all(['400 40px S','500 40px O','600 40px O'].map(f=>document.fonts.load(f)))");await pg.wait_for_timeout(300)
        tot=await pg.evaluate('window.__total');J="t=>{window.__render(t);return document.getElementById('c').toDataURL('image/jpeg',.92).split(',')[1]}"
        if mode=='still':
            for t in a:open(f'{E}/st_{t}.jpg','wb').write(base64.b64decode(await pg.evaluate(J,float(t))))
        else:
            k=int(a[0]);N=int(tot*30)
            f=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{E}/part{k}.mp4'],stdin=subprocess.PIPE)
            for i in range(N*k//2,N*(k+1)//2):f.stdin.write(base64.b64decode(await pg.evaluate(J,i/30)))
            f.stdin.close();f.wait()
        await b.close()
asyncio.run(main(*sys.argv[2:]))
