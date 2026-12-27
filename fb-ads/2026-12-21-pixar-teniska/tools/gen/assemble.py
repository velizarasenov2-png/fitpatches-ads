import json,re,sys
sys.path.insert(0,'.')
import kie
import os
from pathlib import Path
HERE=Path(__file__).resolve().parent
S=str(HERE.parent)+os.sep
B=str(HERE.parents[1])+os.sep
STYLE=json.load(open(S+'v4/result_fixed.json'))['style'].strip()
bible=json.load(open(S+'v6/bible_fixed.json'))
refs=json.load(open(B+'ref/refs.json'))
CH={c['key']:c['descriptor'].strip() for c in bible['characters']}
CH['DESI_PAST']=refs['_notes']['DESI_PAST_descriptor'].strip()
CH['DESI_NOW']=refs['_notes']['DESI_NOW_descriptor'].strip()
LOC={l['key']:l for l in bible['locations']}
SHOTS={s['id']:s for s in json.load(open(S+'v5/final_shots.json'))['shots']}
def prompts():
    return json.load(open(S+'v6/prompts_fixed.json'))
def fill(text):
    text=text.replace('{STYLE}',STYLE)
    for k,v in CH.items(): text=text.replace('{'+k+'}',v if v.endswith('.') else v+'.')
    for k,l in LOC.items(): text=text.replace('{LOC_'+k+'}',l['descriptor'] if l['descriptor'].endswith('.') else l['descriptor']+'.')
    left=re.findall(r'\{[A-Z_]+\}',text)
    assert not left,left
    return text
LOCSHEET=str(HERE/'loc'/'urls.json')
def loc_url(key):
    try: u=json.load(open(LOCSHEET))
    except FileNotFoundError: u={}
    return u.get(key)
def make_loc_sheet(key,time,hue,accent,surface,animals):
    T=open(HERE/'loc_tmpl.txt').read()
    d=LOC[key]['descriptor'].rstrip('.')
    p=(T.replace('[LOCATION DESCRIPTOR]',d).replace('[time of day]',time).replace('[hue]',hue).replace('[color]',accent)
        .replace('the main surface where the action happens',surface).replace('[the animals who use it]',animals))
    p+=' Fully rendered 3D CG like a frame from a big-studio animated feature, soft global illumination, physically based materials and textures, no outlines, not a 2D illustration, not a drawing, not a comic.'
    r=kie.wait(kie.create(p,[],aspect='16:9'))
    assert not isinstance(r,str),r
    kie.get(r[0],f'loc/{key.lower()}-sheet.png')
    try: u=json.load(open(LOCSHEET))
    except FileNotFoundError: u={}
    u[key]=r[0]; json.dump(u,open(LOCSHEET,'w'),indent=1)
    return r[0]
def image_input(sid):
    s=SHOTS[sid]
    return [refs[c]['sheet_url'] for c in s['characters']]+([loc_url(s['location'])] if s['location']!='GRAPHIC' else [])
