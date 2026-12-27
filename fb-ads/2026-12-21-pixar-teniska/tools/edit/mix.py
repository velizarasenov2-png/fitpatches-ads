import json, subprocess
S = '/tmp/claude-0/s/214608072725/scratchpad/edit'
B = '/home/user/fitpatches-ads/fb-ads/2026-12-21-pixar-teniska'
P = json.load(open(S + '/plan.json'))
cut = {p['id']: p['start'] for p in P['plan']}
end = {p['id']: p['start'] + p['len'] for p in P['plan']}
TOTAL = P['total']

inputs = [B + '/audio/glas-desi-1.10x-v2.mp3']
chains, labels = [], []

def add(src, at, dur=None, gain_db=0.0, fin=0.0, fout=0.0, loop=False):
    i = len(inputs); inputs.append(src)
    f = f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo'
    if loop:
        f = f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,aloop=loop=-1:size=2000000'
    if dur:
        f += f',atrim=0:{dur:.3f},asetpts=PTS-STARTPTS'
    if fin:
        f += f',afade=t=in:d={fin}'
    if fout and dur:
        f += f',afade=t=out:st={max(0, dur - fout):.3f}:d={fout}'
    f += f',volume={gain_db}dB,adelay={int(at * 1000)}|{int(at * 1000)}[a{i}]'
    chains.append(f); labels.append(f'[a{i}]')

# ambience beds per location run
beach = [('01', '01'), ('22', '27'), ('29', '29')]
kitchen = [('11', '13'), ('15', '18'), ('20', '21'), ('28', '28')]
for a, b in beach:
    s, e = cut[a], (end[b] if b != '29' else TOTAL)
    add(S + '/sfx/beach_amb.mp3', s, e - s, 8.5, 0.25, 0.25, loop=True)
for a, b in kitchen:
    s, e = cut[a], end[b]
    add(S + '/sfx/kitchen_amb.mp3', s, e - s, 11.0, 0.25, 0.25, loop=True)

# whooshes on time jumps and graphics
for sid in ['04', '14', '19', '22']:
    add(S + '/sfx/whoosh.mp3', max(0, cut[sid] - 0.05), None, -6.0)
# light switch on "светнах"
add(S + '/sfx/switch.mp3', 9.70, None, 18.0)
# suitcase rolling away while he leaves
add(S + '/sfx/suitcase_roll.wav', cut['06'], end['06'] - cut['06'] + 0.3, 4.0, 0.2, 0.6)
# fridge door shuts on "Затворих"
add(S + '/sfx/fridge_close.mp3', 81.76, None, 0.0)
# bottle lands in the bin (~1.7 s into shot 29), sparkle on the wink
add(S + '/sfx/bottle_bin.mp3', cut['29'] + 1.70 - 0.45, None, 3.5)
add(S + '/sfx/sparkle.wav', cut['29'] + 0.62, None, -12.0)

n = len(labels) + 1
fc = ';'.join(chains) + f';[0:a]aresample=44100,aformat=channel_layouts=stereo[v];[v]{"".join(labels)}amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[out]'
cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']
for p in inputs:
    cmd += ['-i', p]
cmd += ['-filter_complex', fc, '-map', '[out]', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', S + '/mix.m4a']
subprocess.run(cmd, check=True)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', S + '/video_only.mp4', '-i', S + '/mix.m4a',
                '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', S + '/final.mp4'], check=True)
print('done')
