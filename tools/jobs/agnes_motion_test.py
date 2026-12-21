
import json, time, subprocess, os
key = open("/opt/data/workspace/.secrets/agnes.env").read().split("=",1)[1].strip()
def post(path, data):
    return subprocess.run(["curl","-s","-m","90","-X","POST","https://apihub.agnes-ai.com"+path,
        "-H","Authorization: Bearer "+key,"-H","Content-Type: application/json","-d",data],capture_output=True,text=True).stdout
def get(path):
    return subprocess.run(["curl","-s","-m","60","https://apihub.agnes-ai.com"+path,"-H","Authorization: Bearer "+key],capture_output=True,text=True).stdout
prompt = ("Close-up of two steel gears meshing. The gears turn continuously and visibly: each tooth travels from the top "
          "of the frame to the bottom, the smaller gear spinning twice as fast as the larger one. Camera locked off. "
          "Real mechanical motion, rigid metal, no morphing, no text.")
payload = json.dumps({"model":"agnes-video-2.5-flash","prompt":prompt,"mode":"text","seconds":"4","size":"720P","aspect_ratio":"9:16"})
tid=None
for i in range(20):
    r=post("/v1/videos", payload); print(i, r[:120].replace("\n"," "), flush=True)
    try: j=json.loads(r)
    except Exception: j={}
    tid=j.get("id") or j.get("task_id")
    if tid: break
    time.sleep(30)
if not tid: raise SystemExit("no task")
print("TASK", tid, flush=True)
for i in range(60):
    s=get(f"/v1/videos/{tid}"); d=json.loads(s)
    st=(d.get("status") or "").lower(); prog=d.get("progress")
    print(i, st, prog, flush=True)
    if st in ("completed","succeeded"):
        out="/opt/data/workspace/toolbox-repo/out/agnes-key-test-clip2.mp4"
        subprocess.run(["curl","-sL","-m","180","-o",out,f"https://apihub.agnes-ai.com/v1/videos/{tid}/content","-H","Authorization: Bearer "+key])
        print("SAVED", out, os.path.getsize(out)); break
    if st in ("failed","error"): print("FAILED", s[:200]); break
    time.sleep(20)
