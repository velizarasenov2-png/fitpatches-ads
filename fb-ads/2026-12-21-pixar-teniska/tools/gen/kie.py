import json,sys,time,subprocess,urllib.request,os
API='https://api.kie.ai/api/v1/jobs'
# Locally set KIE_API_KEY in the environment; in the Claude cloud the proxy injects it ('dummy').
H={'Authorization':'Bearer '+os.environ.get('KIE_API_KEY','dummy'),'Content-Type':'application/json'}
def req(url,data=None):
    r=urllib.request.Request(url,data=json.dumps(data).encode() if data is not None else None,headers=H,method='POST' if data is not None else 'GET')
    return json.loads(urllib.request.urlopen(r,timeout=60).read())
def create(prompt,image_input=None,aspect='9:16',res='2K',model='nano-banana-pro'):
    inp={'prompt':prompt,'image_input':image_input or [],'aspect_ratio':aspect,'resolution':res,'output_format':'png'}
    r=req(API+'/createTask',{'model':model,'input':inp})
    if r.get('code')!=200: raise SystemExit(json.dumps(r,ensure_ascii=False))
    return r['data']['taskId']
def wait(tid,timeout=600):
    t0=time.time()
    while time.time()-t0<timeout:
        r=req(API+'/recordInfo?taskId='+tid)['data']
        st=r.get('state')
        if st=='success': return json.loads(r['resultJson'])['resultUrls']
        if st=='fail': return 'FAIL: '+str(r.get('failMsg') or r.get('failCode'))
        time.sleep(6)
    return 'TIMEOUT'
def get(url,path): subprocess.run(['curl','-sS','-m','180','-o',path,url],check=True)
