import os
D=os.path.dirname(os.path.abspath(__file__))+'/'
ff=''
CY='U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'
for fam,base,ws in [('Sofia XC','sofia-sans-extra-condensed',['500-normal','800-normal']),('SSerif','source-serif-4',['400-normal','600-italic']),('Playfair','playfair-display',['500-normal','600-italic']),('Manrope','manrope',['500-normal','700-normal','800-normal']),('Sofia','sofia-sans',['400-normal','700-normal'])]:
    for w in ws:
        n,st=w.split('-')
        for s in ('cyrillic','latin'):
            ff+=f"@font-face{{font-family:'{fam}';font-weight:{n};font-style:{st};src:url(fonts/{base}-{s}-{w}.woff2);{'unicode-range:'+CY+';' if s=='cyrillic' else ''}}}\n"
for f,n,st in [('ExtraBold',800,'normal'),('ExtraBoldItalic',800,'italic'),('Medium',500,'normal'),('MediumItalic',500,'italic'),('SemiBold',600,'normal'),('SemiBoldItalic',600,'italic')]:
    ff+=f"@font-face{{font-family:'InterD';font-weight:{n};font-style:{st};src:url(fonts/InterDisplay-{f}.otf)}}\n"
base=ff+"""
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
.ad{position:relative;width:1080px;height:1350px;overflow:hidden}.abs{position:absolute}.c{left:0;right:0;text-align:center}
"""
IC={
'plate':'<circle cx="12" cy="12" r="5"/><path d="M3 4v5a1.6 1.6 0 0 0 3.2 0V4M4.6 10.6V20M20.4 4c-1.6 1-2 3-2 5s.6 3 2 3zM20.4 12v8"/>',
'candy':'<circle cx="12" cy="12" r="4.2"/><path d="M8.6 9.4 4 6.5l.6 4.6L4 15.5l4.9-1M15.4 14.6l4.6 2.9-.6-4.6.6-4.4-4.9 1M4 4l16 16"/>',
'bolt':'<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
'patch':'<circle cx="12" cy="12" r="8.6"/><path d="m8 12.3 2.8 2.8L16.2 9.5"/>',
'eye':'<path d="M2 12s3.6-6.6 10-6.6S22 12 22 12s-3.6 6.6-10 6.6S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
'shield':'<path d="M12 2.8 4.5 5.6v5.6c0 4.6 3.1 8.2 7.5 10 4.4-1.8 7.5-5.4 7.5-10V5.6z"/><path d="m8.6 12 2.4 2.4 4.4-4.6"/>',
'caps':'<rect x="2.6" y="8" width="18.8" height="8" rx="4" transform="rotate(-35 12 12)"/><path d="m9.7 8.7 4.6 6.6"/>',
}
def ic(n,s,c): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</svg>'

css1="""
body{font-family:InterD;color:#fff}.h{font-weight:800;text-transform:uppercase;line-height:1.02;letter-spacing:-.5px}
.fade{font-style:italic;font-weight:800;text-transform:uppercase;line-height:1}
.sub{font-weight:500;font-size:37px;line-height:1.25}
.btn{left:240px;width:600px;height:90px;border-radius:50px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;letter-spacing:.3px;background:#fff}
.b{font-weight:800;font-size:47px;line-height:1.05;letter-spacing:-.5px}.i{font-style:italic;font-weight:500;font-size:33px;margin-top:7px;opacity:.95}
.col{width:330px;text-align:center}.col .t{font-weight:800;font-size:31px;line-height:1.14;margin-top:10px}.col .n{font-weight:500;font-size:27px;margin-top:7px;color:#A9CBEA}
"""
def page(n,css,body): open(D+n+'.html','w').write(f'<!doctype html><html lang="bg"><head><meta charset="utf-8"><style>{base}{css}</style></head><body><div class="ad">{body}</div></body></html>')

page('fitpatches-1-zabravyash',css1+".ad{background:#A51D54}.btn{color:#A51D54}",f"""
<svg width="0" height="0" style="position:absolute"><filter id="er" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".075" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter></svg>
<img class="abs" src="img/fp-logo.png" style="left:482px;top:20px;width:116px;filter:brightness(0) invert(1)">
<div class="abs c h" style="top:152px;font-size:66px">Лепенката, с която</div>
<div class="abs c fade" style="top:221px;font-size:134px;color:#DA8CAA;filter:url(#er)">Забравяш</div>
<div class="abs c h" style="top:358px;font-size:66px">за хладилника</div>
<div class="abs" style="left:116px;top:500px;width:330px;height:330px;border-radius:50%;background:#fff"></div>
<div class="abs" style="left:170px;top:900px;width:190px;height:190px;border-radius:50%;background:#fff"></div>
<div class="abs" style="left:800px;top:640px;width:210px;height:210px;border-radius:50%;background:#fff"></div>
<img class="abs" src="img/pouch-camo.png" style="left:226px;top:462px;width:628px;height:656px">
<div class="abs" style="left:226px;width:628px;text-align:center;top:626px"><div class="b">По-малко глад за сладко</div><div class="i">Тортата остава за гостите.</div></div>
<div class="abs" style="left:226px;width:628px;text-align:center;top:774px"><div class="b">Сваля апетита</div><div class="i">Една чиния стига.</div></div>
<div class="abs" style="left:226px;width:628px;text-align:center;top:922px"><div class="b">Повече енергия</div><div class="i">Без клюмане на бюрото в три.</div></div>
<img class="abs" src="img/patch.png" style="left:782px;top:950px;width:200px;transform:rotate(-10deg);filter:drop-shadow(0 16px 24px rgba(50,0,20,.5))">
<div class="abs c sub" style="top:1146px;font-weight:600">Една лепенка сутрин, на рамото.</div>
<div class="abs btn" style="top:1218px">ИСКАМ ДА ЗАБРАВЯ</div>
""")
def col(x,y,i,t,n): return f'<div class="abs col" style="left:{x}px;top:{y}px">{ic(i,66,"#FFB224")}<div class="t">{t}</div><div class="n">{n}</div></div>'
page('zrenika-1-razmazano',css1+".ad{background:#142B50}.btn{color:#142B50}",f"""
<img class="abs" src="img/zrenika-logo-white.png" style="left:402px;top:40px;width:276px">
<div class="abs c h" style="top:132px;font-size:66px">Нека само тук да е</div>
<div class="abs c fade" style="top:203px;font-size:134px;color:#C3D3E8;filter:blur(7px)">Размазано</div>
<div class="abs c h" style="top:342px;font-size:66px">А пътят да е ясен</div>
<div class="abs c sub" style="top:430px">Една капсула на ден за очите,<br>с които се прибираш вкъщи.</div>
<div class="abs" style="left:112px;top:556px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,#fff 0 46%,rgba(255,255,255,.55) 55%,rgba(190,214,245,.18) 70%,transparent 100%)"></div>
<div class="abs" style="left:568px;top:556px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,#fff 0 46%,rgba(255,255,255,.55) 55%,rgba(190,214,245,.18) 70%,transparent 100%)"></div>
<img class="abs" src="img/bottle.png" style="left:426px;top:544px;width:228px;filter:drop-shadow(0 0 26px rgba(8,22,48,.75))">
{col(30,1006,'eye','Поддържа<br>нормалното зрение','цинк')}{col(375,1006,'shield','Антиоксидантна<br>защита','витамини C и E')}{col(720,1006,'bolt','По-малко умора<br>и отпадналост','витамин C')}
<div class="abs btn" style="top:1234px;height:84px">ВИЖ ZRENIKA</div>
""")
css2="""
.h2{line-height:1.06;letter-spacing:-.5px}.s2{line-height:1.3}
.pill{left:270px;width:540px;border-radius:50px;display:flex;align-items:center;justify-content:center;font-weight:800;letter-spacing:.3px}
.card{overflow:hidden;text-align:center;border-radius:26px}.tab{display:flex;align-items:center;justify-content:center}
.ph{border-radius:50%;background-size:cover;background-position:center}
.ben{display:flex;align-items:center;gap:14px;font-weight:700;line-height:1.12}
"""
page('fitpatches-2-sled-vecherya',css2+"""body{font-family:Sofia;color:#FFF3EC}.ad{background:linear-gradient(100deg,#7A1741 0%,#4A0D28 55%,#2C0617 100%)}
.h2{font-family:Playfair;font-weight:500;font-size:76px}.tab{height:80px;font-family:Playfair;font-style:italic;font-weight:600;font-size:36px}
.card{width:466px;height:560px}.l1{background:rgba(255,205,222,.13)}.l1 .tab{background:rgba(255,205,222,.25);color:#FFE3EC}.l2{background:#FFF3EC;color:#3A0A20}.l2 .tab{background:#E98BAF;color:#3A0A20}
.l1 p{font-size:34px;line-height:2;color:#F3CFDC}.pill{background:#FFF3EC;color:#3A0A20;font-size:33px;height:86px}.ben{font-size:34px}""",f"""
<img class="abs" src="img/fp-logo.png" style="left:482px;top:18px;width:116px;filter:brightness(0) invert(1)">
<div class="abs c h2" style="top:148px">Това заглавие е по-дълго<br>от списъка с нещата, които<br>дояждаш след вечеря</div>
<div class="abs c s2" style="top:406px;font-size:36px">С една лепенка сутрин. Без нея списъкът е друг:</div>
<div class="abs card l1" style="left:60px;top:482px"><div class="tab">Без FitPatches</div><p style="margin-top:22px">две бисквити<br>парче кашкавал<br>остатъкът от баницата<br>още две бисквити<br>лъжица течен шоколад<br>„само да изравня“ тортата</p></div>
<div class="abs card l2" style="left:554px;top:482px"><div class="tab">С FitPatches</div><div style="font-family:Playfair;font-weight:500;font-size:118px;line-height:1;margin-top:30px">чай</div><div class="ph" style="width:264px;height:264px;margin:28px auto 0;background-image:url(img/patch-arm.jpg);background-size:135%;background-position:62% 62%"></div></div>
<div class="abs ben" style="left:60px;top:1082px;width:280px">{ic('plate',72,'#F2A3C0')}<span>Сваля<br>апетита</span></div>
<div class="abs ben" style="left:366px;top:1082px;width:330px">{ic('candy',72,'#F2A3C0')}<span>По-малко глад<br>за сладко</span></div>
<div class="abs ben" style="left:706px;top:1082px;width:350px">{ic('bolt',72,'#F2A3C0')}<span>Повече<br>енергия</span></div>
<div class="abs pill" style="top:1212px">ЗАЛЕПИ ПЪРВАТА</div>
""")
def zc(x,tab,img,t,b,l,pos='center',sz='cover'): return f'<div class="abs card" style="left:{x}px;top:500px"><div class="tab">{tab}</div><div class="ph" style="width:156px;height:156px;margin:22px auto 0;background-image:url(img/{img});background-size:{sz};background-position:{pos}"></div><h3>{t}</h3><p class="bb">{b}</p><p class="ll">{l}</p></div>'
page('zrenika-2-za-ochite',css2+"""body{font-family:Manrope;font-weight:500;color:#F3F8FF}.ad{background:linear-gradient(100deg,#1C4680 0%,#12294F 50%,#0A1833 100%)}
.h2{font-family:SSerif;font-weight:400;font-size:76px}.tab{height:78px;font-family:SSerif;font-style:italic;font-weight:600;font-size:36px;background:#FFB224;color:#12294F}
.card{width:316px;height:520px;background:rgba(169,203,234,.17)}.card h3{font-family:SSerif;font-weight:400;font-size:38px;margin-top:16px;white-space:nowrap;letter-spacing:-.8px}.bb{font-weight:800;font-size:29px;line-height:1.2;margin:10px 12px 0}.ll{font-size:25px;line-height:1.28;margin:12px 14px 0;color:#CFE0F3}
.pill{background:#fff;color:#12294F;font-size:31px;height:86px}""",f"""
<img class="abs" src="img/zrenika-logo-white.png" style="left:402px;top:38px;width:276px">
<div class="abs c h2" style="top:118px">Това заглавие е по-дълго<br>от всичко, което правиш<br>за очите си</div>
<div class="abs c s2" style="top:376px;font-size:33px">Екран от осем до пет. Телефон до полунощ. А за тях?<br><b style="font-weight:800;color:#FFB224">Една капсула на ден:</b></div>
{zc(48,'Зрение','zrenika-cink.jpg','Цинк','Поддържа нормалното зрение','За пътя и за книгата.')}
{zc(382,'Защита','zrenika-vitamin-e.jpg','Витамини C и E','Антиоксидантна защита','За всеки ден пред екрана.')}
{zc(716,'Енергия','zrenika-vitamin-c.jpg','Витамин C','По-малко умора и отпадналост','За вечерта след дългия ден.')}
<img class="abs" src="img/bottle.png" style="left:76px;top:1050px;width:190px;transform:rotate(-5deg);filter:drop-shadow(0 18px 28px rgba(0,0,0,.5))">
<div class="abs" style="left:330px;top:1050px;width:700px;font-size:32px;line-height:1.3;font-weight:700">Плюс лутеин, зеаксантин<br>и черна боровинка. <span style="color:#FFB224">6 активни<br>съставки в 1 капсула.</span></div>
<div class="abs pill" style="left:330px;width:560px;top:1208px">ВИЖ КАКВО Е ВЪТРЕ</div>
""")
css3="""
.wall{top:140px;height:690px;overflow:hidden;font-family:Sofia XC;font-weight:500;font-size:32px;line-height:1.2;color:#BDBDC2}
.h3{font-family:Sofia XC;font-weight:800;text-transform:uppercase;line-height:.88;letter-spacing:-1px;left:52px;color:#262629}
.k{left:52px;right:52px;font-family:Sofia XC;font-weight:500;font-size:45px;line-height:1.16;color:#1c1c1f}.k b{font-weight:800}
.g{display:flex;align-items:center;gap:20px;font-family:Sofia XC;font-weight:800;font-size:49px;line-height:1;width:480px}.g span small{display:block;font-weight:500;font-size:34px;margin-top:5px}
.o{flex:none;width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center}
"""
w1='Микрокристална целулоза (E460), магнезиев стеарат (E470b), силициев диоксид (E551), хидроксипропил-метилцелулоза (E464), кроскармелоза натрий (E468), стеаринова киселина (E570), талк (E553b), малтодекстрин, дикалциев фосфат (E341), поливинилпиролидон (E1201), полиетиленгликол (E1521), шеллак (E904), карнаубски восък (E903), желатин, глицерин (E422), сорбитол (E420), железни оксиди (E172), полисорбат 80 (E433), триацетин (E1518), калциев карбонат (E170). '
w2='Поливинилполипиролидон (E1202), хидроксипропил-целулоза (E463), магнезиев силикат (E553a), трикалциев фосфат (E341), нишесте, желатин, магнезиеви соли на мастните киселини (E470b), манитол (E421), изомалт (E953), микрокристална целулоза (E460), талк (E553b), силициев диоксид (E551), етилцелулоза (E462), пчелен восък (E901), полисорбат 80 (E433), стеаринова киселина (E570). '
def g(x,y,i,t,s,bg): return f'<div class="abs g" style="left:{x}px;top:{y}px"><div class="o" style="background:{bg}">{ic(i,56,"#fff")}</div><span>{t}<small>{s}</small></span></div>'
page('fitpatches-3-kakvo-se-krie',css3+".ad{background:linear-gradient(180deg,#fff 0%,#FBEFF3 100%)}.g{color:#262629}.g small{color:#5a5a60}",f"""
<div class="abs wall" style="left:52px;width:440px">{w1*2}</div><div class="abs" style="left:518px;top:140px;width:2px;height:690px;background:#D6D6DA"></div><div class="abs wall" style="left:544px;width:440px">{w2*3}</div>
<div class="abs" style="left:0;right:0;top:700px;height:140px;background:linear-gradient(180deg,rgba(253,246,248,0),#FDF6F8 90%)"></div>
<div class="abs h3" style="top:166px;font-size:184px">Какво се<br>крие в<br>твоя<br><span style="color:#D81B60">берберин?</span></div>
<img class="abs" src="img/pouch.png" style="left:880px;top:40px;width:310px;transform:rotate(7deg);filter:drop-shadow(0 22px 34px rgba(60,10,30,.28))">
<img class="abs" src="img/pouch.png" style="left:752px;top:262px;width:386px;transform:rotate(-4deg);filter:drop-shadow(0 26px 40px rgba(60,10,30,.34))">
<img class="abs" src="img/patch.png" style="left:896px;top:806px;width:150px;transform:rotate(-12deg);filter:drop-shadow(0 16px 20px rgba(60,10,30,.38))">
<img class="abs" src="img/fp-logo.png" style="left:52px;top:14px;width:116px">
<div class="abs k" style="top:872px">От берберина в капсулата <b>под 1% стига до кръвта</b>.<br><b style="color:#D81B60">FitPatches е лепенка, не капсула:</b></div>
{g(52,1006,'plate','Сваля апетита','една чиния стига','#D81B60')}{g(560,988,'candy','По-малко глад<br>за сладко','тортата остава за гостите','#D81B60')}
{g(52,1150,'bolt','Повече енергия','без клюмане в три следобед','#D81B60')}{g(560,1150,'patch','Нищо за гълтане','лепи се сутрин, на рамото','#D81B60')}
<div class="abs c" style="top:1284px;font-family:Sofia;font-size:21px;color:#85858c">На фона: помощни вещества, които се ползват в капсули и таблетки.</div>
""")
def wall(seed):
    import random;r=random.Random(seed);o='';k=r.randint(3,6)
    for i in range(200):
        if k==0: o+='<i></i>, ';k=r.randint(6,11)
        else: o+='лутеин, ';k-=1
    return o
page('zrenika-3-kakvo-lipsva',css3+".ad{background:linear-gradient(180deg,#fff 0%,#EAF1F8 100%)}.wall{color:#B5C5D6;font-size:34px}.wall i{display:inline-block;width:74px;height:24px;border-bottom:4px solid #FFB224}.h3,.k,.g{color:#12294F}.g small{color:#3B5378}",f"""
<div class="abs wall" style="left:52px;width:440px">{wall(3)}</div><div class="abs" style="left:518px;top:140px;width:2px;height:690px;background:#CFDBE7"></div><div class="abs wall" style="left:544px;width:440px">{wall(8)}</div>
<div class="abs" style="left:0;right:0;top:700px;height:140px;background:linear-gradient(180deg,rgba(245,249,252,0),#F6F9FC 90%)"></div>
<div class="abs h3" style="top:164px;font-size:190px">Какво<br>липсва<br>в твоя<br><span style="color:#1F5FAA">лутеин?</span></div>
<img class="abs" src="img/bottle.png" style="left:706px;top:96px;width:366px;filter:drop-shadow(0 26px 40px rgba(10,30,70,.32))">
<img class="abs" src="img/zrenika-logo.png" style="left:52px;top:42px;width:270px">
<div class="abs k" style="top:872px">Ако вътре е само лутеин, <b>липсва цинкът</b>.<br><b style="color:#1F5FAA">В Zrenika е вътре. С още пет:</b></div>
{g(52,986,'eye','Поддържа<br>нормалното зрение','цинк','#1F5FAA')}{g(560,986,'shield','Антиоксидантна<br>защита','витамини C и E','#1F5FAA')}
{g(52,1144,'bolt','По-малко умора<br>и отпадналост','витамин C','#1F5FAA')}{g(560,1144,'caps','Всичко<br>в 1 капсула','веднъж на ден, с вода','#1F5FAA')}
<div class="abs c" style="top:1302px;font-family:Manrope;font-weight:500;font-size:22px;color:#5B7391">Хранителна добавка с лутеин, зеаксантин, боровинка, цинк и витамини C и E.</div>
""")
