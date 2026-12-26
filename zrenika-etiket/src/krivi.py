# Файл за качване: текстът става на криви, после връща заоблените ъгли на линиите, които Ghostscript губи.
import re,subprocess
from pypdf import PdfReader,PdfWriter
from pypdf.generic import StreamObject,NameObject,DictionaryObject,DecodedStreamObject
I,O='../etiket-pechat.pdf','../Zrenika-etiket.pdf'
subprocess.run(['gs','-q','-dNOPAUSE','-dBATCH','-dSAFER','-sDEVICE=pdfwrite','-dNoOutputFonts','-dCompatibilityLevel=1.6','-dAutoRotatePages=/None','-sColorConversionStrategy=LeaveColorUnchanged','-sOutputFile='+O,I],check=True)
w=PdfWriter(clone_from=PdfReader(O)); n=0
def fix(d):
    global n
    a=re.findall(rb'(?m)(?<![\w.])(\d) j(?=\s)',d); b=re.findall(rb'(?m)(?<![\w.])(\d) J(?=\s)',d)
    print('joins',a,'caps',b[:8]); n+=1
    d=re.sub(rb'(?m)(?<![\w.])\d j(?=\s)',b'1 j',d)
    return b'1 j\n'+d
p=w.pages[0]; c=p.get_contents(); s=DecodedStreamObject(); s.set_data(fix(c.get_data())); p[NameObject('/Contents')]=w._add_object(s.flate_encode())
for o in w._objects:
    if isinstance(o,StreamObject) and o.get('/Subtype')=='/Form': o.set_data(fix(o.get_data()))
w.add_metadata({'/Title':'Zrenika - етикет'}); w.write(O)
