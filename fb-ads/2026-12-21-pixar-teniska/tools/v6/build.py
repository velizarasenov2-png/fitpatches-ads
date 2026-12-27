import json,re
import os
from pathlib import Path
HERE=Path(__file__).resolve().parent
S=str(HERE.parent)+os.sep
B=str(HERE.parents[1])+os.sep
REP=[('on the fur beside her navel','on the outer side of her upper arm just below the shoulder'),
 ("on the fur beside the cat's navel","on the outer side of the cat's upper arm just below the shoulder"),
 ("beside the cat's navel","on the cat's upper arm"),("beside her navel","on her upper arm"),("beside Desi's navel","on Desi's upper arm"),
 ('ordinary sporty two-piece swimsuit in warm coral-orange (a bikini top with wide straps and mid-rise bottoms)','ordinary red two-piece swimsuit (a bikini top with wide straps and mid-rise bottoms)'),
 ("Desi's coral-orange swimsuit","Desi's red swimsuit"),("Desi's swimsuit coral-orange","Desi's swimsuit red"),
 ('розовото кръгче до пъпа си','розовото кръгче на ръката си'),('с розовото кръгче до пъпа)','с розовото кръгче на ръката)'),('розовото кръгче до пъпа ѝ','розовото кръгче на ръката ѝ'),
 ('на кожата на корема, до пъпа, има малко розово кръгче','на горната част на ръката, малко под рамото, има малко розово кръгче'),
 ('sits on the skin line at the front of the belly at navel height, about 52% down,','sits on the skin line of the upper arm just below the shoulder (the silhouette shows the arm hanging beside the body), about 52% down,')]
def fix(t):
    for a,b in REP: t=t.replace(a,b)
    return t
shots=json.load(open(S+'v5/final_shots.json'))['shots']
P={}
for f in ('review_1','review_2','review_3'):
    for s in json.load(open(S+f'v5/{f}.json'))['shots']: P[s['id']]={k:(fix(v) if isinstance(v,str) else v) for k,v in s.items()}
bible=json.load(open(S+'v5/bible_new.json'))
refs=json.load(open(B+'ref/refs.json'))
for c in bible['characters']:
    c['outfits']=fix(c['outfits']); c['descriptor']=fix(c['descriptor'])
    if c['key']=='DESI_PAST': c['descriptor']=refs['_notes']['DESI_PAST_descriptor']
    if c['key']=='DESI_NOW': c['descriptor']=refs['_notes']['DESI_NOW_descriptor']
for l in bible['locations']: l['descriptor']=fix(l['descriptor']); l['light']=fix(l['light'])
bible['color_arc']=fix(bible['color_arc'])
json.dump(P,open(S+'v6/prompts_fixed.json','w'),ensure_ascii=False,indent=1)
json.dump(bible,open(S+'v6/bible_fixed.json','w'),ensure_ascii=False,indent=1)
left=[k for k,v in P.items() if re.search(r'navel(?! ring)|coral-orange \(a bikini|до пъпа',json.dumps(v,ensure_ascii=False))]
print('left navel/coral in prompts:',left)
# timings scaled to the approved voice (119.7 s)
TOTAL=119.7
L=[len(s['vo']) for s in shots]; tot=sum(L); t=0.0; T=[]
for s,l in zip(shots,L):
    d=TOTAL*l/tot; T.append((t,t+d)); t+=d
fm=lambda x: f"{int(x//60)}:{int(round(x%60)):02d}" if round(x%60)<60 else f"{int(x//60)+1}:00"
# narrator tab section
n=['Копито по кадри (29 кадъра, около 2:00)','']
nh=[('H2','Копито по кадри (29 кадъра, около 2:00)')]
for s,(a,b) in zip(shots,T):
    p=P[s['id']]; h=f"Кадър {s['id']} · {fm(a)}–{fm(b)}"
    n+= [h, 'Казва се: '+s['vo'], 'Златна дума: '+s['golden_word'], 'Картина: '+p['picture_bg']]
    if s.get('overlay_text'): n.append('Надпис в монтажа: '+s['overlay_text'])
    n.append(''); nh.append(('H3',h))
narr='\n'.join(n).rstrip('\n')+'\n'
# prompts tab
CHN={'DESI_PAST':'DESI_PAST','DESI_NOW':'DESI_NOW','PLAMEN':'PLAMEN','INSTRUCTOR':'INSTRUCTOR','INGRID':'INGRID','BOYKO':'BOYKO'}
pb=['Видео: промптове по кадри','',
 'За всеки кадър: начален кадър за Nano Banana Pro (kie.ai nano-banana-pro, 9:16, 2K; в image_input се прикачват одобрените листове на героите в кадъра и после листът на мястото, в реда, който промптът назовава) и движение за Kling 2.5 Turbo Pro (image-to-video от одобрения начален кадър, 5 сек). Описанията зад {…} са в таба „Видео: герои, места, глас“. Лепенката е винаги на горната част на ръката; в близките планове тя е истинският продукт с надпис „FitPatches“ по ръба (снимките на продукта се прикачват като референция). Одобрените снимки и видеа са в репото, папка fb-ads/2026-12-21-pixar-teniska/shots.','']
ph=[('H1','Видео: промптове по кадри')]
for s,(a,b) in zip(shots,T):
    p=P[s['id']]; h=f"Кадър {s['id']} · {fm(a)}–{fm(b)}"
    who=', '.join(s['characters']) if s['characters'] else '—'
    pb+=[h,'Казва се: '+s['vo'],f"Герои: {who} · Място: {s['location'] if s['location']=='GRAPHIC' else 'LOC_'+s['location']}",
         ('2D графика: ' if s['graphic'] else 'Начален кадър: ')+p['start_frame'],'Движение (Kling): '+p['motion_kling'],'']
    ph.append(('H3',h))
tabB='\n'.join(pb).rstrip('\n')+'\n'
# tab A upper part
STYLE=json.load(open(S+'v4/result_fixed.json'))['style'].strip()
a=['Стил (STYLE)','',STYLE,'',
 'Одобрени референции (папка fb-ads/2026-12-21-pixar-teniska/ref в репото): cat-past-sheet.jpg (Деси преди), cat-now-sheet.jpg (Деси сега, червен бански), walrus-sheet.jpg (Пламен), flamingo-sheet.jpg (инструкторката), owl-sheet.jpg (Ингрид), bear-sheet.jpg (Бойко), beach-sheet.jpg (плажът), снимките на продукта product-patch-closeup.jpg, product-patch-on-arm.jpg, product-pouch.jpg.',
 'Лепенката: винаги на горната част на ръката, малко под рамото, никога на корема или до пъпа. В близките планове е истинският продукт: розова кръгла лепенка с надпис „FitPatches“ по ръба.','',
 'Герои','']
ah=[('H2','Стил (STYLE)'),('H2','Герои')]
for c in bible['characters']:
    a+=[c['key'],c['descriptor'].strip(),'Дрехи: '+c['outfits'].strip(),'']; ah.append(('H3',c['key']))
a+=['Места','']; ah.append(('H2','Места'))
for l in bible['locations']:
    a+=['LOC_'+l['key'] if l['key']!='GRAPHIC' else 'GRAPHIC',l['descriptor'].strip(),'Светлина: '+l['light'].strip(),'']; ah.append(('H3','LOC_'+l['key'] if l['key']!='GRAPHIC' else 'GRAPHIC'))
a+=['Цветова дъга','',bible['color_arc'].strip(),'']; ah.append(('H2','Цветова дъга'))
tabA='\n'.join(a)
for name,txt,h in [('narr',narr,nh),('tabB',tabB,ph),('tabA_upper',tabA,ah)]:
    open(S+f'v6/{name}.txt','w').write(txt); json.dump(h,open(S+f'v6/{name}_heads.json','w'),ensure_ascii=False)
    print(name,len(txt))
print([fm(b) for a,b in T][-3:])
