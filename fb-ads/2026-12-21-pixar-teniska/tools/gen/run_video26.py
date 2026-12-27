import json,sys,concurrent.futures as cf,subprocess,os,glob
sys.path.insert(0,'.')
import kie
sid=sys.argv[1]; start_url=sys.argv[2]; prompt=sys.argv[3]; takes=[int(x) for x in sys.argv[4].split(',')]
body={'model':'kling-2.6/image-to-video','input':{'prompt':prompt,'image_urls':[start_url],'sound':False,'duration':'5'}}
ids=[(t,kie.req(kie.API+'/createTask',body)['data']['taskId']) for t in takes]
def run(x):
    t,tid=x; r=kie.wait(tid,timeout=900)
    if isinstance(r,str): return (t,r)
    p=f'shots/s{sid}-k26-t{t}.mp4'; kie.get(r[0],p); return (t,p,r[0])
with cf.ThreadPoolExecutor(len(ids)) as ex: res=list(ex.map(run,ids))
json.dump({'model':'kling-2.6/image-to-video','prompt':prompt,'start_url':start_url,'takes':res},open(f'shots/s{sid}_video26.json','w'),indent=1)
from PIL import Image
rows=[]
for r in res:
    if len(r)<3: continue
    d=f'shots/f{sid}_k{r[0]}'; os.makedirs(d,exist_ok=True)
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',r[1],'-vf','fps=1.2,scale=360:-1',d+'/%02d.jpg'],check=True)
    ims=[Image.open(f) for f in sorted(glob.glob(d+'/*.jpg'))[:6]]
    w,h=ims[0].size; row=Image.new('RGB',(w*len(ims),h),'white')
    for k,i in enumerate(ims): row.paste(i,(k*w,0))
    rows.append(row)
if rows:
    s=Image.new('RGB',(max(r.size[0] for r in rows),sum(r.size[1] for r in rows)),'white'); y=0
    for r in rows: s.paste(r,(0,y)); y+=r.size[1]
    s.save(f'shots/s{sid}_vframes26.jpg',quality=85)
print(res)
