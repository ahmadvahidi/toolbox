import http.server, ssl, threading, time, json, pathlib
from playwright.sync_api import sync_playwright
EXT='/opt/data/workspace/pose-studio/extension-dist'
HERE=pathlib.Path('/opt/data/cache/scratch/pose-test')
PAGE="<html><body><h1>gemini</h1></body></html>"
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        b=PAGE.encode(); self.send_response(200)
        self.send_header('Content-Type','text/html'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8443),H)
c=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); c.load_cert_chain(str(HERE/'cert.pem'),str(HERE/'key.pem'))
srv.socket=c.wrap_socket(srv.socket,server_side=True)
threading.Thread(target=srv.serve_forever,daemon=True).start()
URLS=['https://ai-portrait-gallery.pages.dev/img/full/f71f980dde3.png',
      'https://ai-costume-gallery.pages.dev/png/SPR-0001.png',
      'https://ai-pose-gallery.pages.dev/img/full_single_P001_front.png']
with sync_playwright() as p:
    ctx=p.chromium.launch_persistent_context(str(HERE/'profile'),
        executable_path='/opt/hermes/tools/chromium-1248/chrome-linux64/chrome', headless=True,
        args=[f'--disable-extensions-except={EXT}',f'--load-extension={EXT}',
              '--host-resolver-rules=MAP gemini.google.com 127.0.0.1:8443','--ignore-certificate-errors','--no-sandbox'])
    pg=ctx.pages[0]; pg.goto('https://gemini.google.com/',wait_until='load',timeout=30000)
    sw=ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event('serviceworker',timeout=20000)
    out=sw.evaluate("""async (urls) => {
        const res=[];
        for (const u of urls) {
            try {
                const r = await fetch(u, {credentials:'include'});
                const b = await r.blob();
                res.push({url:u, status:r.status, type:b.type, bytes:b.size});
            } catch(e) { res.push({url:u, error:String(e)}); }
        }
        return res;
    }""", URLS)
    print(json.dumps(out,indent=1))
    (HERE/'remote_fetch.json').write_text(json.dumps(out,indent=1))
    ctx.close()
