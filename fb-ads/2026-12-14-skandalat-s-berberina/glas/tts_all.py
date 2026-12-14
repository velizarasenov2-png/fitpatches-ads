"""Voice-over for the berberine-scandal video with Gemini 3.8 Flash TTS on kie.ai.

One TTS call per chunk of ../omni/chunks_vo_m.json (the text between « and »), same voice
and style for all, so the voice stays the same and no word is cut by a clip length.
Usage: python3 tts_all.py [Voice]   (default Enzo)
Output: ./<Voice>/<chunk_id>.wav
"""
import json, os, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = sys.argv[1] if len(sys.argv) > 1 else "Enzo"
STYLE = ("Native Bulgarian man in his 50s, deep warm documentary narrator voice, perfect standard Bulgarian "
         "pronunciation, calm and confident, steady natural pace, slight intrigue.")
H = {"Authorization": "Bearer dummy", "Content-Type": "application/json"}
API = "https://api.kie.ai/api/v1/jobs"


def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=H)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


chunks = json.load(open(os.path.join(HERE, "..", "omni", "chunks_vo_m.json"), encoding="utf-8"))
out_dir = os.path.join(HERE, VOICE)
os.makedirs(out_dir, exist_ok=True)
pending = {}
for c in chunks:
    if os.path.exists(os.path.join(out_dir, c["id"] + ".wav")):
        continue
    text = c["prompt"].split("«")[1].split("»")[0]
    body = {"model": "google/gemini-3-8-flash-tts", "input": {
        "temperature": 0.6, "speakers": [{"speaker_id": "Speaker 1", "voice_name": VOICE}],
        "dialogue_turns": [{"speaker_id": "Speaker 1", "text": text, "style": STYLE}]}}
    for attempt in range(4):
        r = call(API + "/createTask", body)
        if r.get("code") != 429:
            break
        time.sleep(10 * (attempt + 1))
    if r.get("code") != 200:
        print(c["id"], "NOT STARTED", r); continue
    pending[c["id"]] = r["data"]["taskId"]
    time.sleep(1.5)
while pending:
    time.sleep(5)
    for cid, tid in list(pending.items()):
        d = call(API + "/recordInfo?taskId=" + tid)["data"]
        if d["state"] == "success":
            url = json.loads(d["resultJson"])["resultUrls"][0]
            urllib.request.urlretrieve(url, os.path.join(out_dir, cid + ".wav"))
            print(cid, "done", flush=True); del pending[cid]
        elif d["state"] == "fail":
            print(cid, "FAILED", d.get("failMsg"), flush=True); del pending[cid]
