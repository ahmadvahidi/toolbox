import http.server, ssl, threading, time, os, json, pathlib
from playwright.sync_api import sync_playwright

EXT = '/opt/data/workspace/pose-studio/extension-dist'
HERE = pathlib.Path('/opt/data/cache/scratch/pose-test')
SHOT = HERE / 'shots'
SHOT.mkdir(exist_ok=True)

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Gemini</title><style>
body{font-family:system-ui;background:#131314;color:#e3e3e3;margin:0;padding:40px}
.box{max-width:760px;margin:auto}
textarea{width:100%;height:90px;background:#1e1f20;border:1px solid #444;color:#eee;border-radius:24px;padding:16px}
button{background:#1e1f20;color:#eee;border:1px solid #444;border-radius:18px;padding:8px 14px}
</style></head><body><div class="box"><h1>Gemini</h1>
<div id="chat"><p>Fake Gemini page for a local extension test.</p></div>
<div class="input-area"><div contenteditable="true" id="msg" role="textbox"
 style="min-height:48px;border:1px solid #444;border-radius:24px;padding:12px;background:#1e1f20"></div>
<button id="send" aria-label="Send message">Send</button>
<button id="tools" aria-label="Tools">Create image</button>
</div></div></body></html>"""

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGE.encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a):
        pass

srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8443), H)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(str(HERE/'cert.pem'), str(HERE/'key.pem'))
srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
threading.Thread(target=srv.serve_forever, daemon=True).start()
print('https server on 127.0.0.1:8443')

profile = str(HERE/'profile')
results = {}
with sync_playwright() as p:
    c = p.chromium.launch_persistent_context(
        profile,
        executable_path='/opt/hermes/tools/chromium-1248/chrome-linux64/chrome',
        headless=True,
        args=[
            f'--disable-extensions-except={EXT}',
            f'--load-extension={EXT}',
            '--host-resolver-rules=MAP gemini.google.com 127.0.0.1:8443',
            '--ignore-certificate-errors',
            '--no-sandbox',
        ],
        viewport={'width': 1400, 'height': 1000},
    )
    page = c.pages[0] if c.pages else c.new_page()
    page.goto('https://gemini.google.com/', wait_until='load', timeout=30000)
    print('URL:', page.url, '| title:', page.title())

    # wait for the content script to inject its shadow host
    try:
        page.wait_for_selector('#pose-studio-host', state='attached', timeout=25000)
        print('content script injected: #pose-studio-host present')
    except Exception as e:
        print('NO HOST:', e)
        page.screenshot(path=str(SHOT/'fail.png'))
        raise

    # extension service worker
    sw = c.service_workers[0] if c.service_workers else c.wait_for_event('serviceworker', timeout=20000)
    print('service worker:', sw.url)

    # emulate the toolbar-icon click: chrome.action.onClicked -> toggleOn(tabId)
    info = sw.evaluate("""async () => {
        const tabs = await chrome.tabs.query({active: true, currentWindow: true});
        const t = tabs[0];
        await chrome.tabs.sendMessage(t.id, {type: 'toggle'});
        return {tabId: t.id, url: t.url};
    }""")
    print('toggle sent:', info)
    time.sleep(2.5)

    # overlay lives in a shadow root; reach into it
    state = page.evaluate("""() => {
        const host = document.getElementById('pose-studio-host');
        const sr = host && host.shadowRoot;
        if (!sr) return {error: 'no shadow root'};
        const root = sr.getElementById('root');
        const grid = sr.getElementById('grid');
        const slots = sr.getElementById('slots');
        const prompt = sr.getElementById('prompt');
        return {
            rootClass: root ? root.className : null,
            visible: root ? getComputedStyle(root).display : null,
            slots: slots ? slots.innerText.replace(/\\s+/g,' ').slice(0,160) : null,
            gridCards: grid ? grid.children.length : 0,
            prompt: prompt ? prompt.value.slice(0,400) : null,
            filters: sr.getElementById('filters') ? sr.getElementById('filters').innerText.replace(/\\s+/g,' ').slice(0,200) : null,
            styleOptions: [...sr.querySelectorAll('#style option')].map(o=>o.value),
        };
    }""")
    print(json.dumps(state, ensure_ascii=False, indent=1))
    page.screenshot(path=str(SHOT/'01-overlay.png'))

    # click the first card in each slot tab to build a real recipe
    def click_first_card():
        return page.evaluate("""() => {
            const sr = document.getElementById('pose-studio-host').shadowRoot;
            const card = sr.querySelector('#grid .card, #grid [data-id], #grid button, #grid > *');
            if (!card) return 'no card';
            card.click();
            return card.getAttribute('data-id') || card.title || 'clicked';
        }""")

    picks = {}
    for tab_label in ['Portrait', 'Costume', 'Pose']:
        r = page.evaluate("""(label) => {
            const sr = document.getElementById('pose-studio-host').shadowRoot;
            const slots = [...sr.querySelectorAll('#slots .slot, #slots [data-slot], #slots > *')];
            const el = slots.find(s => s.innerText && s.innerText.toLowerCase().includes(label.toLowerCase()));
            if (!el) return {error: 'slot not found', slots: slots.map(s=>s.innerText)};
            el.click();
            return {ok: true, text: el.innerText.replace(/\\s+/g,' ').slice(0,80)};
        }""", tab_label)
        time.sleep(1.2)
        picks[tab_label] = {'slot': r, 'card': click_first_card()}
        time.sleep(1.2)
        print(tab_label, picks[tab_label])

    after = page.evaluate("""() => {
        const sr = document.getElementById('pose-studio-host').shadowRoot;
        return {
            slots: sr.getElementById('slots').innerText.replace(/\\s+/g,' ').slice(0,200),
            prompt: sr.getElementById('prompt').value,
            gridCards: sr.getElementById('grid').children.length,
        };
    }""")
    print('PROMPT>>>'); print(after['prompt']); print('<<<PROMPT')
    (HERE/'prompt.txt').write_text(after['prompt'])
    page.screenshot(path=str(SHOT/'02-selected.png'), full_page=False)
    c.close()
print('done')
