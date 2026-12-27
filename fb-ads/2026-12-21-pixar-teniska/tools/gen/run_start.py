import os
import json,sys,concurrent.futures as cf
sys.path.insert(0,'.')
import assemble as A, kie
sid=sys.argv[1]; takes=[int(x) for x in sys.argv[2].split(',')]
extra=sys.argv[3] if len(sys.argv)>3 else ''
p=A.prompts()[sid]['start_frame']
p=A.fill(p)
if extra: p=p.replace(' Keep each character exactly as on the attached sheet', ' '+extra+' Keep each character exactly as on the attached sheet',1)
open(f'shots/s{sid}_prompt.txt','w').write(p)
ii=A.image_input(sid)+[x for x in os.environ.get('EXTRA_REFS','').split(',') if x]
def run(t):
    r=kie.wait(kie.create(p,ii,aspect='9:16',model=os.environ.get('IMG_MODEL','nano-banana-pro')))
    if isinstance(r,str): return (t,r)
    path=f'shots/s{sid}-start-t{t}.png'; kie.get(r[0],path); return (t,path,r[0])
with cf.ThreadPoolExecutor(len(takes)) as ex: res=list(ex.map(run,takes))
json.dump({'prompt_file':f'shots/s{sid}_prompt.txt','image_input':ii,'takes':res},open(f'shots/s{sid}_start.json','w'),indent=1)
from PIL import Image
ims=[Image.open(r[1]).convert('RGB') for r in res if len(r)>2]
for i in ims: i.thumbnail((640,1140))
s=Image.new('RGB',(640*len(ims),1140),'white')
for k,i in enumerate(ims): s.paste(i,(k*640,0))
s.save(f'shots/contact_s{sid}.jpg',quality=88)
print(res)
