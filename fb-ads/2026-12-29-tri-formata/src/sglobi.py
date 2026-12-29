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
css1="""
body{font-family:InterD;color:#fff}.h{font-weight:800;text-transform:uppercase;line-height:1.02;letter-spacing:-.5px}
.fade{font-style:italic;font-weight:800;text-transform:uppercase;line-height:1}
.sub{font-weight:500;font-size:38px;opacity:.93}
.l{font-style:italic;font-weight:600;font-size:40px;line-height:1.2}
.big{font-weight:600;font-size:38px}
.btn{left:240px;width:600px;height:92px;border:2.5px solid rgba(255,255,255,.75);border-radius:50px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:33px;letter-spacing:.3px}
.body{font-weight:500;font-size:32px;line-height:1.3;opacity:.92}
"""
def page(n,css,body): open(D+n+'.html','w').write(f'<!doctype html><html lang="bg"><head><meta charset="utf-8"><style>{base}{css}</style></head><body><div class="ad">{body}</div></body></html>')

page('fitpatches-1-zabravyash',css1+".ad{background:#A51D54}",'''
<svg width="0" height="0" style="position:absolute"><filter id="er" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".075" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="13"/></filter></svg>
<img class="abs" src="img/fp-logo.png" style="left:474px;top:26px;width:132px;filter:brightness(0) invert(1)">
<div class="abs c h" style="top:178px;font-size:66px">Лепенката, с която</div>
<div class="abs c fade" style="top:248px;font-size:134px;color:#D0799B;filter:url(#er)">Забравяш</div>
<div class="abs c h" style="top:386px;font-size:66px">за хладилника</div>
<div class="abs c sub" style="top:472px">И точно така я замислихме…</div>
<div class="abs" style="left:262px;top:584px;width:290px;height:290px;border-radius:50%;background:#fff"></div>
<div class="abs" style="left:704px;top:690px;width:140px;height:140px;border-radius:50%;background:#fff"></div>
<div class="abs" style="left:300px;top:876px;width:160px;height:160px;border-radius:50%;background:#fff"></div>
<img class="abs" src="img/pouch-camo.png" style="left:366px;top:540px;width:350px;height:500px">
<div class="abs l" style="left:366px;width:350px;text-align:center;top:660px;font-size:37px">Лепиш я сутрин.</div>
<div class="abs l" style="left:366px;width:350px;text-align:center;top:756px;font-size:37px">Обличаш се.</div>
<div class="abs l" style="left:366px;width:350px;text-align:center;top:852px;font-size:37px">И в 21:00 хладилникът<br>си стои затворен.</div>
<div class="abs c big" style="top:1062px">Това е цялата работа.</div>
<div class="abs btn" style="top:1126px">ИСКАМ ДА ЗАБРАВЯ</div>
<div class="abs c body" style="top:1240px">Кой не е стоял прав пред отворения хладилник,<br>с лъжица в ръка и „само една хапка“?</div>
''')
page('zrenika-1-razmazana',css1+".ad{background:#142B50}",'''
<img class="abs" src="img/zrenika-logo-white.png" style="left:395px;top:52px;width:290px">
<div class="abs c h" style="top:160px;font-size:66px">Тази реклама е</div>
<div class="abs c fade" style="top:232px;font-size:134px;color:#B9CBE2;filter:blur(7px)">Размазана</div>
<div class="abs c h" style="top:372px;font-size:66px">нарочно</div>
<div class="abs c sub" style="top:460px">Така изглежда пътят срещу дълги светлини…</div>
<div class="abs" style="left:120px;top:570px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,#fff 0 48%,rgba(255,255,255,.55) 56%,rgba(190,214,245,.18) 70%,transparent 100%)"></div>
<div class="abs" style="left:540px;top:570px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,#fff 0 48%,rgba(255,255,255,.55) 56%,rgba(190,214,245,.18) 70%,transparent 100%)"></div>
<img class="abs" src="img/bottle-camo.png" style="left:382px;top:526px;width:316px;height:520px">
<div class="abs l" style="left:380px;width:320px;text-align:center;top:694px;font-size:37px">Блясва фар.</div>
<div class="abs l" style="left:380px;width:320px;text-align:center;top:780px;font-size:37px">Всичко е бяло.</div>
<div class="abs l" style="left:380px;width:320px;text-align:center;top:866px;font-size:37px">И се кара<br>по памет.</div>
<div class="abs c big" style="top:1062px">Zrenika. С цинк за нормално зрение.</div>
<div class="abs btn" style="top:1126px">ВИЖ ZRENIKA</div>
<div class="abs c body" style="top:1240px">Кой не е намалявал на 40, с цяла колона зад себе си,<br>само защото отсреща идва джип с дълги?</div>
''')
css2="""
.h2{font-size:78px;line-height:1.06;letter-spacing:-.5px}.s2{font-size:33px;line-height:1.32}
.pill{left:290px;width:500px;height:94px;border-radius:50px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:31px;letter-spacing:.4px}
.card{width:420px;border-radius:26px 26px 0 0;overflow:hidden;text-align:center}.tab{height:78px;display:flex;align-items:center;justify-content:center;font-size:33px}
.card h3{font-weight:500;font-size:46px;margin-top:20px;line-height:1.1}.card p{font-size:28px;line-height:1.3;margin:14px 24px 0}
.ph{position:absolute;left:102px;width:216px;height:216px;border-radius:50%;background-size:cover;background-position:center}
"""
page('fitpatches-2-po-dalgo',css2+"""body{font-family:Sofia;color:#FFF3EC}.ad{background:linear-gradient(100deg,#7A1741 0%,#4A0D28 55%,#2C0617 100%)}
.h2,.card h3{font-family:Playfair;font-weight:500}.tab{font-family:Playfair;font-style:italic;font-weight:600;background:#E98BAF;color:#3A0A20}.card{background:rgba(255,205,222,.15);height:560px}.pill{background:#FFF3EC;color:#3A0A20}""",'''
<img class="abs" src="img/pouch.png" style="left:-215px;top:-70px;width:330px;transform:rotate(24deg);filter:drop-shadow(0 24px 40px rgba(0,0,0,.45))">
<img class="abs" src="img/patch.png" style="left:36px;top:432px;width:120px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))">
<img class="abs" src="img/patch.png" style="left:-52px;top:536px;width:120px;transform:rotate(40deg);filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))">
<img class="abs" src="img/fp-logo.png" style="left:478px;top:22px;width:124px;filter:brightness(0) invert(1)">
<div class="abs c h2" style="top:166px">Това заглавие<br>е по-дълго от цялата<br>инструкция за FitPatches</div>
<div class="abs c s2" style="top:438px">Диетата не трябва да е втора работа.<br>Листът с режима на хладилника<br>може да не е съгласен…</div>
<div class="abs pill" style="top:592px">ОТЛЕПИ ПЪРВАТА</div>
<div class="abs card" style="left:104px;top:728px;height:640px"><div class="tab">Стъпка едно</div><h3>Отлепи</h3><p>Без кантар за храна.<br>Без кутии с пилешко<br>за цялата седмица.</p><p>Розово кръгче,<br>колкото монета.</p><div class="ph" style="top:386px;background-image:url(img/patch-closeup.jpg);background-size:112%;background-position:50% 45%"></div></div>
<div class="abs card" style="left:556px;top:728px;height:640px"><div class="tab">Стъпка две</div><h3>Залепи</h3><p>Сутрин, на рамото,<br>върху чиста и суха кожа.</p><p>Стъпка три няма.<br>Вече закъсняваш за работа.</p><div class="ph" style="top:386px;background-image:url(img/patch-arm.jpg);background-size:135%;background-position:62% 62%"></div></div>
''')
page('zrenika-2-po-dalgo',css2+"""body{font-family:Manrope;font-weight:500;color:#F3F8FF}.ad{background:linear-gradient(100deg,#1C4680 0%,#12294F 50%,#0A1833 100%)}
.h2,.card h3{font-family:SSerif;font-weight:400}.h2{font-size:74px}.s2{font-size:30px}.tab{font-family:SSerif;font-style:italic;font-weight:600;background:#FFB224;color:#12294F}.card{background:rgba(169,203,234,.16);height:560px}.card p{font-size:26px}.card h3{font-size:42px}.pill{background:#fff;color:#12294F;font-size:29px}
.list{left:0;right:0;bottom:0;height:84px;background:#0A1833;display:flex;align-items:center;justify-content:center;font-size:25px;letter-spacing:0;color:#DDEAF7}.list b{color:#FFB224;margin-right:10px;font-weight:700}""",'''
<img class="abs" src="img/neven.png" style="left:-170px;top:-60px;width:380px;transform:rotate(-18deg);filter:drop-shadow(0 20px 36px rgba(0,0,0,.4))">
<img class="abs" src="img/zrenika-logo-white.png" style="left:402px;top:46px;width:276px">
<div class="abs c h2" style="top:132px">Това заглавие е по-дълго<br>от списъка с активните<br>съставки в Zrenika</div>
<div class="abs c s2" style="top:388px">За да знаеш какво пиеш, не ти трябва<br>диплома по химия. Гърбът на кутията<br>в шкафа може да не е съгласен…</div>
<div class="abs pill" style="top:532px">ВИЖ КАКВО Е ВЪТРЕ</div>
<div class="abs card" style="left:104px;top:660px;height:700px"><div class="tab">Слънчевият</div><h3>Лутеин</h3><p>10 mg от цвят на невен. На<br>този жълт цвят е кръстено<br>жълтото петно в окото.</p><p>Тялото не може да си го направи само.</p><div class="ph" style="top:372px;background-image:url(img/zrenika-neven.jpg);background-size:135%"></div></div>
<div class="abs card" style="left:556px;top:660px;height:700px"><div class="tab">Тъмната</div><h3>Черна боровинка</h3><p>150 mg екстракт<br>с 25% антоцианини.</p><p>Същото мастилено синьо,<br>което не излиза<br>от бялата тениска.</p><div class="ph" style="top:372px;background-image:url(img/zrenika-cherna-borovinka.jpg);background-size:165%;background-position:50% 58%"></div></div>
<div class="abs list"><span><b>Ето го списъка:</b>лутеин, зеаксантин, боровинка, цинк, витамин C, витамин E</span></div>
''')
css3="""
.wall{top:150px;height:860px;overflow:hidden;font-family:Sofia XC;font-weight:500;font-size:32px;line-height:1.2;color:#B9B9BE}
.h3{font-family:Sofia XC;font-weight:800;text-transform:uppercase;font-size:184px;line-height:.88;letter-spacing:-1px;left:52px;top:236px;color:#262629}
.b3{left:80px;right:80px;text-align:center;font-family:Sofia XC;font-weight:500;font-size:46px;line-height:1.2;color:#1c1c1f}.b3 b{font-weight:800}
"""
w1='Микрокристална целулоза (E460), магнезиев стеарат (E470b), силициев диоксид (E551), хидроксипропил-метилцелулоза (E464), кроскармелоза натрий (E468), стеаринова киселина (E570), талк (E553b), малтодекстрин, дикалциев фосфат (E341), поливинилпиролидон (E1201), полиетиленгликол (E1521), шеллак (E904), карнаубски восък (E903), желатин, глицерин (E422), сорбитол (E420), железни оксиди (E172), полисорбат 80 (E433), триацетин (E1518), калциев карбонат (E170). '
w2='Поливинилполипиролидон (E1202), хидроксипропил-целулоза (E463), магнезиев силикат (E553a), трикалциев фосфат (E341), нишесте, желатин, магнезиеви соли на мастните киселини (E470b), манитол (E421), изомалт (E953), микрокристална целулоза (E460), талк (E553b), силициев диоксид (E551), етилцелулоза (E462), пчелен восък (E901), полисорбат 80 (E433), стеаринова киселина (E570). '
page('fitpatches-3-kakvo-se-krie',css3+".ad{background:linear-gradient(180deg,#fff 0%,#FBF1F4 100%)}",f'''
<div class="abs wall" style="left:52px;width:440px">{w1*2}</div><div class="abs" style="left:518px;top:150px;width:2px;height:860px;background:#D6D6DA"></div><div class="abs wall" style="left:544px;width:440px">{w2*3}</div>
<div class="abs" style="left:0;right:0;top:850px;height:170px;background:linear-gradient(180deg,rgba(253,246,248,0),#FDF6F8 90%)"></div>
<div class="abs h3">Какво се<br>крие в<br>твоя<br><span style="color:#D81B60">берберин?</span></div>
<img class="abs" src="img/pouch.png" style="left:872px;top:92px;width:330px;transform:rotate(7deg);filter:drop-shadow(0 22px 34px rgba(60,10,30,.28))">
<img class="abs" src="img/pouch.png" style="left:762px;top:424px;width:400px;transform:rotate(-4deg);filter:drop-shadow(0 26px 40px rgba(60,10,30,.34))">
<img class="abs" src="img/patch.png" style="left:672px;top:878px;width:170px;transform:rotate(-12deg);filter:drop-shadow(0 16px 20px rgba(60,10,30,.38))">
<img class="abs" src="img/fp-logo.png" style="left:52px;top:18px;width:124px">
<div class="abs b3" style="top:1056px">Обърни шишенцето. Отзад има <b>думи, които не се произнасят<br>от първия път</b>. А от самия берберин в капсулата <b>под 1% стига<br>до кръвта</b>. Другото минава транзит.<br><b style="color:#D81B60">FitPatches е лепенка. Нищо за гълтане.</b></div>
<div class="abs c" style="top:1302px;font-family:Sofia;font-size:21px;color:#85858c">На фона: помощни вещества, които се ползват в капсули и таблетки.</div>
''')
u='лутеин, '
def wall(seed):
    import random;r=random.Random(seed);o='';k=r.randint(3,6)
    for i in range(230):
        if k==0: o+='<i></i>, ';k=r.randint(6,11)
        else: o+=u;k-=1
    return o
page('zrenika-3-kakvo-lipsva',css3+".ad{background:linear-gradient(180deg,#fff 0%,#EEF3F7 100%)}.wall{color:#AFC0D3;font-size:34px}.wall i{display:inline-block;width:74px;height:24px;border-bottom:4px solid #FFB224}.h3{color:#12294F;font-size:208px}.b3{color:#12294F}",f'''
<div class="abs wall" style="left:52px;width:440px">{wall(3)}</div><div class="abs" style="left:518px;top:150px;width:2px;height:860px;background:#CFDBE7"></div><div class="abs wall" style="left:544px;width:440px">{wall(8)}</div>
<div class="abs" style="left:0;right:0;top:850px;height:170px;background:linear-gradient(180deg,rgba(243,247,250,0),#F3F7FA 90%)"></div>
<div class="abs h3">Какво<br>липсва<br>в твоя<br><span style="color:#1F5FAA">лутеин?</span></div>
<img class="abs" src="img/bottle.png" style="left:912px;top:120px;width:330px;filter:drop-shadow(0 22px 34px rgba(10,30,70,.25))">
<img class="abs" src="img/bottle.png" style="left:716px;top:232px;width:386px;filter:drop-shadow(0 26px 40px rgba(10,30,70,.32))">
<img class="abs" src="img/zrenika-logo.png" style="left:52px;top:46px;width:270px">
<div class="abs b3" style="top:1040px">Обърни кутията. Ако отзад пише <b>само лутеин</b>,<br>цинкът го няма. А точно той допринася за<br><b>поддържането на нормално зрение</b>.<br><b style="color:#1F5FAA">В Zrenika цинкът е вътре. Лутеинът също. И още 4.</b></div>
<div class="abs c" style="top:1284px;font-family:Manrope;font-weight:500;font-size:23px;color:#5B7391">Хранителна добавка. 1 капсула: лутеин, зеаксантин, боровинка, цинк, витамини C и E.</div>
''')
