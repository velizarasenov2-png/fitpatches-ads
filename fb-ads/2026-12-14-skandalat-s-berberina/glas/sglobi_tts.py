"""Final assembly: Omni Flash pictures under one consistent Gemini TTS voice, with blue subtitles.

For every chunk of ../omni/chunks_vo_m.json:
  - voice: ./<Voice>/<id>.wav with the silence trimmed, a short breath added after it;
  - picture: ../omni/video_vo_m/<id>.mp4 without its own audio, fitted to the voice length
    (cut if longer; slowed down up to 1.3x and then held on the last frame if shorter);
  - "Стъпка N" card over the first 1.8 s of each step, the one-word black cards over the last second
    of m06r and m09, the medication note on the last chunk.
Subtitles: the script text (not the recognised text), 2-3 words at a time, timed on the voice with
Whisper word timestamps, bold blue with a white outline, burned in at the end.
Usage: python3 sglobi_tts.py [Voice]   ->  ../skandalat_s_berberina_9x16_final.mp4
"""
import os, sys, json, re, subprocess, difflib, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OMNI = os.path.join(HERE, "..", "omni")
VOICE = sys.argv[1] if len(sys.argv) > 1 else "Enzo"
TMP = os.path.join(HERE, "tmp")
os.makedirs(TMP, exist_ok=True)
W, H, FPS = 720, 1280, 24
LEAD, TAIL = 0.10, 0.35
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

src = open(os.path.join(OMNI, "sglobi_chernova.py"), encoding="utf-8").read().split("\nparts = [")[0]
ns = {"__file__": os.path.join(OMNI, "sglobi_chernova.py")}
exec(compile(src, "cards", "exec"), ns)
paper, black = ns["paper"], ns["black"]

STEP_CHUNKS = {"m02_s1a": 1, "m05a_s2a": 2, "m07_s3a": 3, "m09_s4": 4, "m10a_s5a": 5, "m18a_s6a": 6, "m20_s7a": 7}
END_CARDS = {"m06r_s2b": "КОРЕНЪТ", "m09_s4": "ДВА ПЪТИ"}
NOTE = "Ако пиеш лекарства за захар, първо питай лекаря."
LAST = "m23s_final"


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout)


def trim_voice(cid):
    out = os.path.join(TMP, cid + "_v.wav")
    af = (f"silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
          f"areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,atempo=1.12,"
          f"adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=pad_dur={TAIL}")
    run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, VOICE, cid + ".wav"), "-af", af,
         "-ar", "48000", "-ac", "2", out])
    return out


def picture(cid, T):
    src = os.path.join(OMNI, "video_vo_m", cid + ".mp4")
    vd = dur(src)
    vf = f"scale={W}:{H},setsar=1,fps={FPS}"
    if vd < T:
        f = min(1.3, T / vd)
        vf = f"setpts={f:.4f}*PTS," + vf
        if vd * f < T:
            vf += f",tpad=stop_mode=clone:stop_duration={T - vd * f + 0.2:.2f}"
    inputs, chain, last, k = ["-i", src], f"[0:v]{vf}[v0]", "v0", 1
    if cid in STEP_CHUNKS:
        p = os.path.join(TMP, f"step{STEP_CHUNKS[cid]}.png"); paper(f"Стъпка {STEP_CHUNKS[cid]}", p)
        inputs += ["-loop", "1", "-t", f"{T:.2f}", "-i", p]
        chain += f";[{last}][{k}:v]overlay=0:0:enable='lt(t,1.8)'[v{k}]"; last = f"v{k}"; k += 1
    if cid in END_CARDS:
        p = os.path.join(TMP, f"end_{cid}.png"); black(END_CARDS[cid], p)
        inputs += ["-loop", "1", "-t", f"{T:.2f}", "-i", p]
        chain += f";[{last}][{k}:v]overlay=0:0:enable='gte(t,{T - 1.0:.2f})'[v{k}]"; last = f"v{k}"; k += 1
    if cid == LAST:
        chain += (f";[{last}]drawtext=fontfile={FONT}:text='{NOTE}':fontsize=22:fontcolor=white:"
                  f"box=1:boxcolor=black@0.45:boxborderw=8:x=(w-text_w)/2:y=h-90[v{k}]"); last = f"v{k}"
    out = os.path.join(TMP, cid + "_p.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain, "-map", f"[{last}]", "-an",
         "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), out])
    return out


def word_times(wav, words):
    """Times (start, end) for each script word, from Whisper word timestamps aligned to the script."""
    from faster_whisper import WhisperModel
    global _M
    if "_M" not in globals():
        _M = WhisperModel("small", device="cpu", compute_type="int8")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    segs, _ = _M.transcribe(a, language="bg", beam_size=5, word_timestamps=True)
    rec = [(w.word, w.start, w.end) for s in segs for w in (s.words or [])]
    norm = lambda t: re.sub(r"[^а-яa-z0-9]", "", t.lower())
    A, B = [norm(w) for w in words], [norm(r[0]) for r in rec]
    times = [None] * len(words)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for j in range(blk.size):
            times[blk.a + j] = (rec[blk.b + j][1], rec[blk.b + j][2])
    total = len(a) / 16000
    speech_start = rec[0][1] if rec else LEAD
    speech_end = rec[-1][2] if rec else total - TAIL
    # fill gaps by spreading the missing words between their known neighbours, by length
    i = 0
    while i < len(words):
        if times[i] is not None:
            i += 1; continue
        j = i
        while j < len(words) and times[j] is None:
            j += 1
        t0 = times[i - 1][1] if i > 0 else speech_start
        t1 = times[j][0] if j < len(words) else speech_end
        lens = [max(1, len(words[x])) for x in range(i, j)]
        acc = t0
        for x, L in zip(range(i, j), lens):
            d = (t1 - t0) * L / sum(lens)
            times[x] = (acc, acc + d); acc += d
        i = j
    return times


def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


chunks = json.load(open(os.path.join(OMNI, "chunks_vo_m.json"), encoding="utf-8"))
parts, events, t_global = [], [], 0.0
for c in chunks:
    cid = c["id"]
    voice = trim_voice(cid)
    T = dur(voice)
    pic = picture(cid, T)
    part = os.path.join(TMP, cid + "_f.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", voice, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-ar", "48000", "-ac", "2", "-shortest", part])
    parts.append(part)
    text = c["prompt"].split("«")[1].split("»")[0]
    words = [w for w in re.sub(r"\s+–\s+", " – ", text).split() if w != "–"]
    times = word_times(voice, words)
    # groups of up to 3 words, break after sentence punctuation
    g = []
    for w, (s, e) in zip(words, times):
        g.append((w, s, e))
        if len(g) == 3 or re.search(r"[.?!:]$|[.?!]“$", w):
            events.append((t_global + g[0][1], t_global + g[-1][2], " ".join(x[0] for x in g))); g = []
    if g:
        events.append((t_global + g[0][1], t_global + g[-1][2], " ".join(x[0] for x in g)))
    t_global += T
    print(cid, round(T, 2), flush=True)

lst = os.path.join(TMP, "list.txt")
with open(lst, "w") as f:
    for p in parts:
        f.write(f"file '{p}'\n")
joined = os.path.join(TMP, "joined.mp4")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])

ass = os.path.join(TMP, "subs.ass")
with open(ass, "w", encoding="utf-8") as f:
    f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nWrapStyle: 0\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
            "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
            "Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: Blue,DejaVu Sans,58,&H00FF6A1E,&H00FF6A1E,&H00FFFFFF,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,2,50,50,360,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    for i, (s, e, t) in enumerate(events):
        nxt = events[i + 1][0] if i + 1 < len(events) else e + 0.4
        e = max(e + 0.08, min(nxt, e + 0.4))  # hold a moment, never overlap the next group
        t = t.upper().replace("„", "").replace("“", "")
        f.write(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Blue,,0,0,0,,{t}\n")

out = os.path.join(HERE, "..", "skandalat_s_berberina_9x16_final.mp4")
run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-vf", f"ass={ass}", "-c:v", "libx264", "-crf", "20",
     "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out])
print(os.path.abspath(out), round(dur(out), 1))
