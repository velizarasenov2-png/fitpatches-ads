"""Assemble the narrated berberine-scandal video from the male-voice Omni Flash chunks.

- keeps the Omni audio (Bulgarian male voice-over);
- puts the "Стъпка N" paper card over the first 1.8 s of each step's first chunk;
- puts the one-word black cards over the last second of m06 ("КОРЕНЪТ") and m09 ("ДВА ПЪТИ");
- adds the medication note as small text on the last chunk.
Output: ./skandalat_s_berberina_9x16.mp4 (720x1280, 24 fps, AAC).
"""
import os, json, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, "video_vo_m")
TMP = os.path.join(HERE, "tmp_cards")
os.makedirs(TMP, exist_ok=True)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

spec = importlib.util.spec_from_file_location("ch", os.path.join(HERE, "sglobi_chernova.py"))
# reuse the card painters without running the draft assembly
src = open(os.path.join(HERE, "sglobi_chernova.py"), encoding="utf-8").read().split("\nparts = [")[0]
ns = {"__file__": os.path.join(HERE, "sglobi_chernova.py")}
exec(compile(src, "cards", "exec"), ns)
paper, black = ns["paper"], ns["black"]

STEP_CHUNKS = {"m02_s1a": 1, "m05a_s2a": 2, "m07_s3a": 3, "m09_s4": 4, "m10a_s5a": 5, "m18a_s6a": 6, "m20_s7a": 7}
END_CARDS = {"m06r_s2b": "КОРЕНЪТ", "m09_s4": "ДВА ПЪТИ"}
NOTE = "Ако пиеш лекарства за захар, първо питай лекаря."


def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout)


def build(cid):
    src = os.path.join(V, cid + ".mp4")
    out = os.path.join(TMP, cid + "_f.mp4")
    d = dur(src)
    chk = json.load(open(os.path.join(HERE, "vo_check.json"), encoding="utf-8")).get(cid)
    if chk:  # cut the dead air after the last word, keep a short breath
        d = max(3.0, min(d, chk["speech_end"] + 0.45))
    inputs, chain, last = ["-i", src], "[0:v]scale=720:1280,fps=24,setsar=1[v0]", "v0"
    k = 1
    if cid in STEP_CHUNKS:
        p = os.path.join(TMP, f"step{STEP_CHUNKS[cid]}.png"); paper(f"Стъпка {STEP_CHUNKS[cid]}", p)
        inputs += ["-loop", "1", "-t", str(d), "-i", p]
        chain += f";[{last}][{k}:v]overlay=0:0:enable='lt(t,1.8)'[v{k}]"; last = f"v{k}"; k += 1
    if cid in END_CARDS:
        p = os.path.join(TMP, f"end_{cid}.png"); black(END_CARDS[cid], p)
        inputs += ["-loop", "1", "-t", str(d), "-i", p]
        chain += f";[{last}][{k}:v]overlay=0:0:enable='gte(t,{d - 1.0:.2f})'[v{k}]"; last = f"v{k}"; k += 1
    if cid == "m23s_final":
        chain += (f";[{last}]drawtext=fontfile={FONT}:text='{NOTE}':fontsize=22:fontcolor=white:"
                  f"box=1:boxcolor=black@0.45:boxborderw=8:x=(w-text_w)/2:y=h-90[v{k}]"); last = f"v{k}"
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain, "-map", f"[{last}]", "-map", "0:a?",
           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2",
           "-t", str(d), out]
    subprocess.run(cmd, check=True)
    return out


chunks = [c["id"] for c in json.load(open(os.path.join(HERE, "chunks_vo_m.json"), encoding="utf-8"))]
parts = [build(c) for c in chunks]
lst = os.path.join(TMP, "list_final.txt")
with open(lst, "w") as f:
    for p in parts:
        f.write(f"file '{p}'\n")
out = os.path.join(HERE, "skandalat_s_berberina_9x16.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "20",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-movflags", "+faststart", out], check=True)
print(out, round(dur(out), 1))
