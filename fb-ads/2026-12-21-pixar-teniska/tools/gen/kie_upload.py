import sys,json,base64,urllib.request; sys.path.insert(0,'.'); import kie
def upload(path, name):
    b=base64.b64encode(open(path,'rb').read()).decode()
    data={'base64Data':'data:image/png;base64,'+b,'uploadPath':'images/user-uploads','fileName':name}
    r=urllib.request.Request('https://kieai.redpandaai.co/api/file-base64-upload',data=json.dumps(data).encode(),headers=kie.H,method='POST')
    return json.loads(urllib.request.urlopen(r,timeout=120).read())
if __name__=='__main__':
    r=upload(sys.argv[1],sys.argv[2]); print(json.dumps(r)[:600])
