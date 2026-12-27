# Сглобява е-книгата „7 дни грижа за очите“: python3 kniga.py <папка с илюстрации> -> kniga.html
import sys,os
G=os.path.abspath(sys.argv[1]); 
F='https://fonts.googleapis.com/css2?family=Manrope:wght@400..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..700&display=block'
CSS='''@page{size:540px 810px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:500 19.5px/1.5 Manrope;color:#12294F;-webkit-print-color-adjust:exact}
.p{position:relative;width:540px;height:810px;padding:48px 44px 60px;background:#fff;overflow:hidden;break-after:page}
h1,h2{font-family:"Source Serif 4";font-weight:500;letter-spacing:-.015em;line-height:1.1}h2{font-size:38px;margin-bottom:16px}em{color:#1F5FAA}
.p p+p{margin-top:12px}.e{font-size:14px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#1F5FAA;margin-bottom:10px}
.n{position:absolute;left:44px;right:44px;bottom:24px;display:flex;justify-content:space-between;font-size:13px;font-weight:600;color:#5B7192}
.im{position:absolute;top:0;left:0;width:540px;height:236px;object-fit:cover}.d{padding-top:258px}.d h2{font-size:34px;margin-bottom:10px}.d p{font-size:18px;line-height:1.46}
ol{list-style:none;counter-reset:a;margin-top:14px;padding:16px 18px;border-radius:16px;background:#EEF3F7}
ol li{counter-increment:a;position:relative;padding-left:36px;font-size:17.5px;line-height:1.4}ol li+li{margin-top:9px}
ol li:before{content:counter(a);position:absolute;left:0;top:0;width:24px;height:24px;border-radius:50%;background:#1F5FAA;color:#fff;font-size:14px;font-weight:800;line-height:24px;text-align:center}
.t{margin-top:13px!important;padding-left:14px;border-left:3px solid #E0A63A;font-weight:600}
.c{padding:0;background:#12294F;color:#fff}.c img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.c div{position:absolute;left:36px;right:36px;top:64px;text-align:center}
.c b{display:block;font:500 128px/.9 "Source Serif 4";color:#F0C46A}.c h1{font-size:50px;color:#fff;margin-top:4px}.c p{margin-top:16px;font-size:19px;color:#D5E4F4}
ul{list-style:none}ul li{position:relative;padding-left:30px}ul li+li{margin-top:12px}ul li:before{content:"";position:absolute;left:2px;top:9px;width:11px;height:11px;border-radius:50%;background:#1F5FAA}
.r li:before{background:#C0392B}table{width:100%;border-collapse:collapse;font-size:17px;line-height:1.3}td{padding:12px 0;border-bottom:1px solid #C9D9EA}td:first-child{width:62px;font-weight:800;color:#1F5FAA}td:last-child{width:30px}
i.q{display:block;width:24px;height:24px;border:2px solid #1F5FAA;border-radius:6px}'''
DAYS=[
('d1','Мигай','Загледаш ли се в екрана, почваш да мигаш много по-рядко. Окото остава отворено, влагата се изпарява и до обяд вече щипе.',
 ['Затвори очи бавно, без да стискаш.','Задръж две секунди.','Отвори ги спокойно и повтори 10 пъти.'],'Прави го веднъж на час. Вържи го с нещо, което и без това правиш: всеки път, щом отпиеш вода или кафе.'),
('d2','Погледни надалеч','Когато гледаш отблизо, мускулчето в окото стои стегнато. Погледнеш ли надалеч, то се отпуска.',
 ['На всеки 20 минути вдигни поглед от екрана.','Намери нещо на поне 6 метра: дърво, балкон, табела.','Гледай го 20 секунди и мигай спокойно.'],'Нагласи си тих звънец на телефона. До края на седмицата ще го правиш и без него.'),
('d3','Подреди си бюрото','Често е виновна не работата, а стаята: екранът е твърде близо, буквите са дребни, а лампата свети право в него.',
 ['Дръж екрана на една ръка разстояние, около 50–70 см.','Горният му ръб да е на нивото на очите или малко под него.','Уголеми буквите, докато спреш да се навеждаш напред.','Намали яркостта, докато екранът спре да свети повече от стаята.'],'Прозорецът да ти е отстрани, не зад гърба и не зад екрана.'),
('d4','Близо и далеч','Това упражнение кара очите да сменят фокуса, вместо да стоят заковани на едно разстояние. Диоптри не сваля, но разнообразява дългия ден пред екрана.',
 ['Вдигни палец на 25–30 см от лицето си.','Гледай го 5 секунди.','Премести поглед на нещо далечно за 5 секунди.','Повтори 10 пъти.'],'Ако ти се завие свят или те заболи глава, спри и си почини.'),
('d5','Излез навън','Навън очите сменят разстоянията сами: пътека, дърво, покрив, облак. Стига им половин час без екран.',
 ['Излез поне за 30 минути, докато е светло.','При силно слънце сложи очила с UV400 и шапка с периферия.','Остави телефона в джоба.'],'В колата и в офиса насочи духалото настрани от лицето. Струята въздух суши очите.'),
('d6','Сложи цвят в чинията','Лутеинът и зеаксантинът са в тъмнозелените листа и в яйчния жълтък. Тялото не ги произвежда само, набавя си ги от храната.',
 ['Веднъж днес яж спанак, лапад, копър или къдраво зеле.','Добави яйце или лъжица олио. С мазнина се усвояват по-добре.','За десерт вземи шепа боровинки или друг плод.'],'Идея за вечеря: спанак с ориз и варено яйце отгоре. Ако пиеш лекарство за съсирването, първо питай лекаря си за зелените листа.'),
('d7','Затвори деня','Последният час преди сън е за почивка. И за очите.',
 ['Остави телефона един час преди лягане.','Намокри чиста кърпа с топла, не гореща вода.','Сложи я върху затворените очи за 5–10 минути.','Угаси голямата лампа и остави малката.'],'Ако носиш лещи, свали ги преди компреса. С лещи не се спи, освен ако очният лекар не е казал друго.')]
SUM=['10 бавни мигания на всеки час','20 секунди поглед надалеч','Екран на 50–70 см, по-едри букви','Близо и далеч, 10 пъти','30 минути навън','Зелени листа и яйце','Топъл компрес, без телефон']
n=[1]
def pg(b,k=''):
    n[0]+=1; return f'<section class="p {k}">{b}<div class="n"><span>7 дни грижа за очите</span><span>{n[0]}</span></div></section>'
H=f'<section class="p c"><img src="file://{G}/eb0-bk.png"><div><b>7</b><h1>дни грижа за очите</h1><p>Съвети и упражнения за всеки ден</p></div></section>'
H+=pg('''<p class="e">Преди да започнеш</p><h2>Цял ден гледаш. <em>Кога си почиват очите?</em></h2>
<p>Сутрин телефонът, после екранът, вечер телевизорът. Сещаш се за тях чак когато почнат да парят.</p><p>Тази книжка е за малките неща, които се правят между другото. Нямаш нужда от уреди, нито от свободен час.</p>
<p><b>Всеки ден добавяш по един навик.</b> Вчерашният остава. На седмия ден вече имаш седем и нито един не отнема повече от няколко минути. Само разходката е по-дълга.</p>
<p class="t">Ако пропуснеш ден, продължи оттам, докъдето си стигнал. Не започвай отначало.</p>''')
for i,(im,h,t,s,tip) in enumerate(DAYS,1):
    H+=pg(f'<img class="im" src="file://{G}/{im}-c.jpg"><p class="e">Ден {i}</p><h2>{h}</h2><p>{t}</p><ol>{"".join(f"<li>{x}</li>" for x in s)}</ol><p class="t">{tip}</p>','d')
H+=pg('<p class="e">За хладилника</p><h2>Седмицата <em>на една страница</em></h2><table>'+''.join(f'<tr><td>Ден {i}</td><td>{x}</td><td><i class="q"></i></td></tr>' for i,x in enumerate(SUM,1))+'</table><p style="margin-top:22px">Разпечатай я или я снимай с телефона. Отмятай всеки ден.</p>')
H+=pg('''<p class="e" style="color:#C0392B">Важно</p><h2>Кога не чакаш, <em>а отиваш на лекар</em></h2><p style="margin-bottom:16px">Упражненията са за уморени очи. Потърси очен лекар или спешна помощ още същия ден, ако имаш:</p>
<ul class="r"><li>внезапно влошено или изгубено зрение</li><li>светкавици, много нови точици или „перде“ пред окото</li><li>силна болка или силно зачервяване</li><li>двойно виждане, което се появява изведнъж</li><li>удар или препарат в окото (препарата първо изплакни с много вода)</li></ul>
<p style="margin-top:20px">И без оплаквания ходи на преглед редовно. Питай очния си лекар на колко време. При диабет прегледът обикновено е всяка година.</p>''')
H+=pg('''<p class="e">А след седмия ден?</p><h2>Остави си <em>трите най‑лесни</em></h2><p>Не е нужно да пазиш и седемте. Избери трите, които ти се получиха без усилие, и ги дръж още един месец.</p>
<p>Ако пиеш Zrenika, сложи шишето до чашата си за сутрешната вода. Една капсула на ден, по едно и също време. Така капсулата и навикът вървят заедно.</p>
<p class="t">Благодарим ти, че избра Zrenika.</p>
<p style="position:absolute;left:44px;right:44px;bottom:62px;font-size:13.5px;line-height:1.5;color:#5B7192">Книжката дава общи съвети и не замества преглед или лечение. Zrenika е хранителна добавка, не лекарство, и не е заместител на разнообразното хранене. Не превишавай препоръчителната дневна доза.</p>''')
open('kniga.html','w').write(f'<!doctype html><html lang="bg"><meta charset="utf-8"><title>7 дни грижа за очите</title><link rel="stylesheet" href="{F}"><style>{CSS}</style>{H}</html>')
