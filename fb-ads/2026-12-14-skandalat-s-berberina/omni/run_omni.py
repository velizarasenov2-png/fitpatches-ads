"""Generate the video chunks for the berberine-scandal ad with Gemini Omni 1.2 Flash on kie.ai.

Usage:
  python3 run_omni.py [chunk_id ...] [--res 720p] [--ref URL]

Without chunk ids it generates every chunk in chunks.json that has no mp4 yet.
--ref adds a style reference image (public URL) to every request.
Results go to ./video/<chunk_id>.mp4; task ids are kept in ./tasks.json.
The API key is injected by the environment's proxy for api.kie.ai.
"""
import json, os, sys, time, urllib.request

API = "https://api.kie.ai/api/v1/jobs"
HDR = {"Authorization": "Bearer dummy", "Content-Type": "application/json"}
HERE = os.path.dirname(os.path.abspath(__file__))


def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=HDR)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    args = sys.argv[1:]
    res, ref, cfile, vdir = "720p", None, "chunks.json", "video"
    if "--file" in args:
        i = args.index("--file"); cfile = args[i + 1]; vdir = "video_" + cfile.replace("chunks_","").replace(".json",""); del args[i:i + 2]
    if "--res" in args:
        i = args.index("--res"); res = args[i + 1]; del args[i:i + 2]
    if "--ref" in args:
        i = args.index("--ref"); ref = args[i + 1]; del args[i:i + 2]
    chunks = json.load(open(os.path.join(HERE, cfile), encoding="utf-8"))
    os.makedirs(os.path.join(HERE, vdir), exist_ok=True)
    todo = [c for c in chunks if (not args or c["id"] in args)
            and not os.path.exists(os.path.join(HERE, vdir, c["id"] + ".mp4"))]
    tasks_path = os.path.join(HERE, "tasks.json")
    tasks = json.load(open(tasks_path)) if os.path.exists(tasks_path) else {}
    pending = {}
    for c in todo:
        inp = {"prompt": c["prompt"], "duration": c["duration"], "aspect_ratio": "9:16", "resolution": res}
        if ref:
            inp["image_urls"] = [ref]
        for attempt in range(4):
            r = call(API + "/createTask", {"model": "google/gemini-omni-flash-1-2", "input": inp})
            if r.get("code") != 429:
                break
            time.sleep(10 * (attempt + 1))
        time.sleep(2)
        if r.get("code") != 200:
            print(c["id"], "NOT STARTED:", r.get("code"), r.get("msg")); continue
        tid = r["data"]["taskId"]; pending[c["id"]] = tid; tasks[c["id"]] = tid
        print(c["id"], "started", tid)
    json.dump(tasks, open(tasks_path, "w"), indent=1)
    while pending:
        time.sleep(15)
        for cid, tid in list(pending.items()):
            d = call(API + "/recordInfo?taskId=" + tid)["data"]
            if d["state"] == "success":
                url = json.loads(d["resultJson"])["resultUrls"][0]
                urllib.request.urlretrieve(url, os.path.join(HERE, vdir, cid + ".mp4"))
                print(cid, "done"); del pending[cid]
            elif d["state"] == "fail":
                print(cid, "FAILED:", d.get("failMsg")); del pending[cid]


if __name__ == "__main__":
    main()
