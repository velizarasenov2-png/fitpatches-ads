import json,sys,subprocess,os,glob
sys.path.insert(0,'.')
import kie
sid=sys.argv[1]; start=sys.argv[2]; prompt=sys.argv[3]; dur=int(sys.argv[4]); tag=sys.argv[5] if len(sys.argv)>5 else 't1'
body={'model':'google/gemini-omni-flash-1-2','input':{'prompt':prompt,'first_frame_url':start,'duration':dur,'aspect_ratio':'9:16','resolution':os.environ.get('RES','720p')}}
r=kie.req(kie.API+'/createTask',body); print(r)
tid=r['data']['taskId']; res=kie.wait(tid,timeout=900)
out={'model':'google/gemini-omni-flash-1-2','body':body,'result':res}
if not isinstance(res,str):
    p=f'shots/s{sid}-omni-{tag}.mp4'; kie.get(res[0],p); out['file']=p
    d=f'shots/f{sid}_omni_{tag}'; os.makedirs(d,exist_ok=True)
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',p,'-vf','fps=1.2,scale=360:-1',d+'/%02d.jpg'],check=True)
    from PIL import Image
    ims=[Image.open(f) for f in sorted(glob.glob(d+'/*.jpg'))[:7]]
    w,h=ims[0].size; row=Image.new('RGB',(w*len(ims),h),'white')
    for k,i in enumerate(ims): row.paste(i,(k*w,0))
    row.save(f'shots/s{sid}_omni_{tag}_frames.jpg',quality=85)
json.dump(out,open(f'shots/s{sid}_omni_{tag}.json','w'),indent=1)
print(out.get('file'),res)
