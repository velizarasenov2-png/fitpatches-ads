# Изрязва PDF-а точно до 165x59,5 mm (Chrome закръгля страницата нагоре и оставя светла ивица).
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
P='../etiket-pechat.pdf'; r=PdfReader(P); p=r.pages[0]; H=float(p.mediabox.height); k=72/25.4
b=RectangleObject([0,H-59.5*k,165*k,H])
for n in ('mediabox','cropbox','trimbox','bleedbox','artbox'): setattr(p,n,b)
w=PdfWriter(); w.add_page(p); w.write(P)
