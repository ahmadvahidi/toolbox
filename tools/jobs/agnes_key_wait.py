
import json, time, subprocess, os
key = open("/opt/data/workspace/.secrets/agnes.env").read().split("=",1)[1].strip()
OUT = "/opt/data/workspace/toolbox-repo/out"
SUB = "/tmp/agnes_submit.json"
def post(url, data):
    return subprocess.run(["curl","-s","-m","90","-X","POST",url,"-H","Authorization: Bearer "+key,
                           "-H","Content-Type: application/json","-d",data],capture_output=True,text=True).stdout
def get(url):
    return subprocess.run(["curl","-s","-m","60",url,"-H","Authorization: Bearer "+key],capture_output=True,text=True).stdout
payload = open(SUB).read()
deadline = time.time() + 45*60
tid = None
while time.time() < deadline:
    r = post("https://apihub.agnes-ai.com/v1/videos", payload)
    print(time.strftime("%H:%M:%S"), "submit:", r[:160].replace("\n"," "), flush=True)
    try:
        j = json.loads(r)
    except Exception:
        j = {}
    tid = j.get("id") or j.get("task_id") or (j.get("data") or {}).get("id")
    if tid:
        break
    time.sleep(45)
if not tid:
    print("NO_TASK", flush=True); raise SystemExit(0)
print("TASK", tid, flush=True)
while time.time() < deadline + 30*60:
    s = get(f"https://apihub.agnes-ai.com/v1/videos/{tid}")
    print(time.strftime("%H:%M:%S"), "poll:", s[:200].replace("\n"," "), flush=True)
    try:
        st = json.loads(s)
    except Exception:
        st = {}
    status = (st.get("status") or (st.get("data") or {}).get("status") or "").lower()
    if status in ("completed","succeeded","success"):
        path = os.path.join(OUT, "agnes-key-test-clip.mp4")
        subprocess.run(["curl","-sL","-m","180","-o",path,f"https://apihub.agnes-ai.com/v1/videos/{tid}/content","-H","Authorization: Bearer "+key])
        print("SAVED", path, os.path.getsize(path) if os.path.exists(path) else "missing", flush=True)
        break
    if status in ("failed","error"):
        print("FAILED", flush=True); break
    time.sleep(30)
