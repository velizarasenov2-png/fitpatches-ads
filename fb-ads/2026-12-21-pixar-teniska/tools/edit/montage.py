import json, subprocess, math, sys
import os
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = os.environ.get('PIXAR_DIR') or str(next(p for p in [HERE, *HERE.parents] if (p / 'shots').is_dir() and (p / 'audio').is_dir()))
OUT = os.environ.get('PIXAR_OUT') or os.path.join(B, 'edit', 'out')
os.makedirs(OUT, exist_ok=True)
import numpy as np, cv2

VOICE = B + '/audio/glas-desi-1.10x-v2.mp3'
FPS = 24
OW, OH = 1080, 1920
LEAD = 0.06          # cut this much before the first word of the line
TAIL = 0.6           # hold after the last word

starts = json.load(open(os.path.join(B, 'edit', 'shot_starts.json')))
ids = sorted(starts, key=lambda k: starts[k])
vdur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VOICE],
                            capture_output=True, text=True).stdout)

# zoom plan: (kind, a, b, punch_time_abs or None, punch_amount, cx, cy)
FX = {
 '01': ('ease_out', 1.14, 1.02), '02': ('lin', 1.00, 1.06), '03': ('punch', 1.00, 1.02, 8.84, 0.08),
 '04': ('lin', 1.08, 1.00), '05': ('lin', 1.00, 1.07), '06': ('lin', 1.00, 1.05),
 '07': ('punch', 1.00, 1.02, 27.96, 0.10), '08': ('punchlin', 1.00, 1.04, 31.50, 0.08), '09': ('punchlin', 1.00, 1.05, 37.20, 0.10),
 '10': ('lin', 1.00, 1.03), '11': ('lin', 1.00, 1.06), '12': ('lin', 1.06, 1.00),
 '13': ('lin', 1.00, 1.02), '14': ('lin', 1.00, 1.03), '15': ('lin', 1.00, 1.05),
 '16': ('punch', 1.00, 1.02, 65.36, 0.10), '17': ('lin', 1.06, 1.00), '18': ('lin', 1.00, 1.01),
 '19': ('lin', 1.00, 1.03), '20': ('lin', 1.00, 1.06), '21': ('lin', 1.06, 1.00),
 '22': ('lin', 1.00, 1.02), '23': ('lin', 1.00, 1.05), '24': ('punch', 1.00, 1.02, 94.52, 0.10),
 '25': ('lin', 1.00, 1.05), '26': ('lin', 1.00, 1.01), '27': ('punch', 1.00, 1.02, 105.82, 0.10),
 '28': ('lin', 1.00, 1.04), '29': ('lin', 1.00, 1.05),
}

PRE = {'23': 0.30}   # hold the first frame so the head turns land on their words

def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def zoom_at(sid, t, L, t_abs):
    f = FX[sid]
    kind, a, b = f[0], f[1], f[2]
    u = t / L
    if kind == 'ease_out':
        z = b + (a - b) * (1 - smooth(min(1, u * 2.2)))
    elif kind == 'punchlin':
        z = a + (b - a) * min(1.0, u)
    else:
        z = a + (b - a) * smooth(u)
    if kind in ('punch', 'punchlin'):
        tp, amt = f[3], f[4]
        z += amt * smooth((t_abs - tp) / 0.18)
    return z

def probe(p):
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries',
                                   'stream=width,height,r_frame_rate,nb_frames:format=duration', '-of', 'json', p],
                                  capture_output=True, text=True).stdout)
    st = o['streams'][0]
    n, d = st['r_frame_rate'].split('/')
    return st['width'], st['height'], float(n) / float(d), float(o['format']['duration'])

# cut points on the frame grid
cuts = [0]
for sid in ids[1:]:
    cuts.append(round((starts[sid] - LEAD) * FPS))
total = round((vdur + TAIL) * FPS)
cuts.append(total)

plan = []
enc = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                        '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-', '-vf', 'unsharp=5:5:0.35',
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                        os.path.join(OUT, 'video_only.mp4')], stdin=subprocess.PIPE)

for k, sid in enumerate(ids):
    clip = f'{B}/shots/s{sid}-video.mp4'
    sw, sh, sfps, D = probe(clip)
    n0, n1 = cuts[k], cuts[k + 1]
    nfr = n1 - n0
    L = nfr / FPS
    r = 1.0 if D >= L else max(0.8, D / L)
    dec = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', clip, '-f', 'rawvideo',
                            '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    fsz = sw * sh * 3
    frames, cur_i, last_src = {}, -1, 0
    c = max(OW / sw, OH / sh)
    pre = PRE.get(sid, 0.0)
    for j in range(nfr):
        t = j / FPS
        pos = max(0.0, t - pre) * r * sfps
        k = int(pos + 1e-6)
        need = k + 1 if r < 1.0 else k
        while cur_i < need:
            buf = dec.stdout.read(fsz)
            if len(buf) < fsz:
                break
            cur_i += 1
            frames[cur_i] = np.frombuffer(buf, np.uint8).reshape(sh, sw, 3)
            frames.pop(cur_i - 3, None)
        k = min(k, cur_i)
        a = pos - k if (r < 1.0 and k + 1 <= cur_i) else 0.0
        cur = frames[k] if a < 0.02 else cv2.addWeighted(frames[k], 1 - a, frames[k + 1], a, 0)
        last_src = k
        z = zoom_at(sid, t, L, (n0 + j) / FPS)
        s = c * z
        cx, cy = sw / 2, sh / 2
        cx = min(max(cx, OW / 2 / s), sw - OW / 2 / s)
        cy = min(max(cy, OH / 2 / s), sh - OH / 2 / s)
        M = np.float32([[s, 0, OW / 2 - s * cx], [0, s, OH / 2 - s * cy]])
        out = cv2.warpAffine(cur, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        enc.stdin.write(out.tobytes())
    dec.stdout.close(); dec.wait()
    held = max(0.0, L - (last_src + 1) / sfps / r)
    plan.append({'id': sid, 'start': n0 / FPS, 'len': L, 'clip_len': D, 'speed': round(r, 3),
                 'held_s': round(held, 2), 'fx': FX[sid][0]})
    print(sid, f'start {n0/FPS:6.2f} len {L:5.2f} clip {D:4.2f} speed {r:.2f} hold {held:.2f}', flush=True)

enc.stdin.close(); enc.wait()
json.dump({'cuts': [c / FPS for c in cuts], 'plan': plan, 'total': total / FPS}, open(os.path.join(OUT, 'plan.json'), 'w'), indent=1)
print('total', total / FPS)
