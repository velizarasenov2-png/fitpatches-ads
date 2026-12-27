(function(){
  var fresh=document.querySelectorAll('#zrDrawer'), root=fresh[fresh.length-1], data=document.getElementById('zrDrawerData');
  if(!root||!data){ return; }
  var D=JSON.parse(data.textContent), BY={}, TIERS=D.tiers.filter(function(t){ return t.packs>0; });
  TIERS.forEach(function(t){ BY[t.id]=t; });
  document.body.appendChild(root); // извън хедъра, за да покрива целия екран
  var $=function(s){ return root.querySelector(s); };
  var DESC=TIERS.slice().sort(function(a,b){ return b.packs-a.packs; });
  var GOALS=TIERS.filter(function(t){ return t.gift>0; }).sort(function(a,b){ return a.packs-b.packs; });
  var MAXP=GOALS.length?GOALS[GOALS.length-1].packs:0;
  var I=function(d){ return '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+d+'</svg>'; };
  var TRASH=I('<path d="M4 7h16M10 11v6M14 11v6M5 7l1 13h12l1-13M9 7V4h6v3"/>');
  var GIFT=I('<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v9H5v-9"/><path d="M7.5 8a2.5 2.5 0 1 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 1 1 0 5"/>');
  var H={'Content-Type':'application/json','Accept':'application/json'};
  function m(c){ return (c/100).toFixed(2).replace('.',',')+' €'; }
  function esc(s){ return String(s||'').replace(/[&<>"]/g,function(x){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[x]; }); }
  function sh(n){ return n+(n===1?' шише':' шишета'); }
  function compose(n){ var out=[], rest=n; DESC.forEach(function(t){ var k=Math.floor(rest/t.packs); if(k>0){ out.push({t:t,q:k}); rest-=k*t.packs; } }); return out; }
  function sum(parts,k){ return parts.reduce(function(s,p){ return s+p.t[k]*p.q; },0); }
  var STOPS=[{p:0,x:0}].concat(GOALS.map(function(g,i){ return {p:g.packs,x:(i+1)/GOALS.length*100}; }));
  function fillAt(n){ for(var i=1;i<STOPS.length;i++){ var a=STOPS[i-1], b=STOPS[i]; if(n<=b.p){ return a.x+(b.x-a.x)*(n-a.p)/(b.p-a.p); } } return 100; }
  var marks=$('[data-marks]'), items=$('[data-items]');
  marks.innerHTML=GOALS.map(function(g,i){ return '<span class="zr-dr__mark" data-p="'+g.packs+'" style="left:'+STOPS[i+1].x+'%">'+GIFT+'<i>'+(g.packs-g.gift)+'+'+g.gift+'</i></span>'; }).join('');

  function confetti(){
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){ return; }
    var panel=$('.zr-dr__panel'), cv=document.createElement('canvas'); cv.className='zr-dr__confetti'; panel.appendChild(cv);
    var w=cv.width=panel.clientWidth, h=cv.height=panel.clientHeight, c=cv.getContext('2d'), P=[], C=['#1F5FAA','#A9CBEA','#F5B82E','#163A6B','#7CC3B5'];
    for(var i=0;i<140;i++){ P.push({x:Math.random()*w,y:-10-Math.random()*h*.3,vx:(Math.random()-.5)*2,vy:2+Math.random()*3,s:7+Math.random()*7,r:Math.random()*6,vr:(Math.random()-.5)*.3,c:C[i%C.length]}); }
    var t0=performance.now(), last=t0;
    (function tick(now){ var t=now-t0, k=Math.min(3,(now-last)/16.7); last=now; c.clearRect(0,0,w,h); c.globalAlpha=t>2500?Math.max(0,1-(t-2500)/500):1;
      P.forEach(function(p){ p.vy=Math.min(p.vy+.14*k,5.5); p.x+=p.vx*k; p.y+=p.vy*k; p.r+=p.vr*k; c.save(); c.translate(p.x,p.y); c.rotate(p.r); c.fillStyle=p.c; c.fillRect(-p.s/2,-p.s/4,p.s,p.s/2); c.restore(); });
      if(t<3000){ requestAnimationFrame(tick); } else { cv.remove(); } })(t0);
  }

  var packs=0, others=[], lastPacks=0, lines=[], disc=0;
  function bar(){
    var el=$('[data-bar]'); el.hidden=!packs||!MAXP; if(el.hidden){ return; }
    var now=compose(packs), gifts=sum(now,'gift'), next=GOALS.filter(function(g){ return g.packs>packs; })[0], txt;
    if(next){
      var d=next.price-sum(now,'price');
      txt=(gifts?'Честито! Получаваш '+sh(gifts)+' подарък. ':'')+'Добави още '+sh(next.packs-packs)+(d<0?', плащаш по-малко':d===0?', плащаш същото':'')+' и вземи <b>'+sh(next.gift)+' подарък</b>';
    } else { txt='Честито! Получаваш <b>'+sh(gifts)+' подарък</b>'; }
    var p=$('[data-bar-txt]'); if(p.innerHTML!==txt){ p.innerHTML=txt; }
    $('[data-fill]').style.width=fillAt(packs)+'%';
    marks.querySelectorAll('.zr-dr__mark').forEach(function(x){ x.classList.toggle('on',packs>=Number(x.dataset.p)); });
    if(packs>=MAXP&&lastPacks<MAXP&&root.classList.contains('on')){ setTimeout(confetti,250); }
  }
  function bubble(n){
    var a=document.getElementById('cart-icon-bubble'); if(!a){ return; }
    var b=a.querySelector('.cart-count-bubble'); if(!n){ if(b){ b.remove(); } return; }
    if(!b){ b=document.createElement('div'); b.className='cart-count-bubble'; a.appendChild(b); }
    b.innerHTML='<span aria-hidden="true">'+n+'</span><span class="visually-hidden">'+n+(n===1?' брой':' броя')+' в количката</span>';
  }
  function qty(n,min){ return '<div class="zr-dr__qty"><button type="button" data-dec aria-label="Намали"'+(n<=min?' disabled':'')+'>−</button><span>'+n+'</span><button type="button" data-inc aria-label="Добави още едно">+</button></div>'; }
  function paint(v){
    packs=v.packs; var save=disc, count=others.reduce(function(s,i){ return s+i.quantity; },packs), html='';
    var focus=document.activeElement&&items.contains(document.activeElement)?['data-inc','data-dec'].filter(function(k){ return document.activeElement.hasAttribute(k); })[0]:null;
    $('[data-title]').textContent='Количка • '+count+(count===1?' брой':' броя');
    if(packs){
      var ls=Math.max(0,v.old-v.price); save+=ls;
      var img=(DESC.filter(function(t){ return t.packs<=packs&&t.img; })[0]||{}).img;
      html+='<div class="zr-dr__it" data-packs>'+(img?'<img src="'+esc(img)+'" width="86" height="86" alt="">':'')+'<div class="zr-dr__mid"><div class="zr-dr__top"><div><h3>'+esc(D.name)+'</h3><p class="zr-dr__meta">'+sh(packs)+' · '+packs*30+' капсули</p>'
        +(v.gifts?'<p class="zr-dr__gift">'+GIFT+sh(v.gifts)+' подарък</p>':'')+'</div><button type="button" class="zr-dr__rm" data-rm aria-label="Премахни">'+TRASH+'</button></div>'
        +'<div class="zr-dr__line">'+qty(packs,1)+'<p class="zr-dr__price">'+(ls?'<s>'+m(v.old)+'</s> ':'')+'<b>'+m(v.price)+'</b></p></div>'+(ls?'<p class="zr-dr__save">Спестяваш '+m(ls)+'</p>':'')+'</div></div>';
    }
    if(D.book&&D.book.title&&packs>=D.book.min){
      html+='<div class="zr-dr__book">'+(D.book.img?'<img src="'+esc(D.book.img)+'" width="44" height="66" alt="">':'')+'<div><h3>'+esc(D.book.title)+'</h3><p class="zr-dr__gift">'+GIFT+'Подарък</p></div></div>';
    }
    others.forEach(function(it){
      html+='<div class="zr-dr__it" data-key="'+esc(it.key)+'" data-q="'+it.quantity+'">'+(it.image?'<img src="'+esc(it.image)+'" width="86" height="86" alt="">':'')+'<div class="zr-dr__mid"><div class="zr-dr__top"><h3>'+esc(it.product_title)+'</h3><button type="button" class="zr-dr__rm" data-rm aria-label="Премахни">'+TRASH+'</button></div><div class="zr-dr__line">'+qty(it.quantity,1)+'<p class="zr-dr__price"><b>'+m(it.final_line_price)+'</b></p></div></div></div>';
    });
    items.innerHTML=html||'<p class="zr-dr__empty">Количката е празна.</p>';
    if(focus){ var f=items.querySelector('['+focus+']:not([disabled])')||items.querySelector('[data-inc]'); if(f){ f.focus(); } }
    $('[data-shiprow]').hidden=!(D.ship>0&&packs>=D.ship);
    $('[data-total]').textContent=m(v.total); $('[data-saverow]').hidden=!(save>0); $('[data-save]').textContent='−'+m(save);
    root.classList.toggle('empty',!count); bubble(count); bar(); lastPacks=packs;
  }
  function render(cart){
    lines=cart.items||[]; others=[]; var v={packs:0,price:0,old:0,gifts:0,total:cart.total_price};
    lines.forEach(function(it){ var t=BY[it.variant_id]; if(!t){ others.push(it); return; } v.packs+=t.packs*it.quantity; v.price+=it.final_line_price; v.old+=t.old*it.quantity; v.gifts+=t.gift*it.quantity; });
    disc=(cart.cart_level_discount_applications||[]).reduce(function(s,d){ return s+(d.total_allocated_amount||0); },0);
    paint(v);
  }
  function predict(n){
    var p=compose(n), v={packs:n,price:sum(p,'price'),old:sum(p,'old'),gifts:sum(p,'gift')};
    v.total=Math.max(0,v.price+others.reduce(function(s,i){ return s+i.final_line_price; },0)-disc); paint(v);
  }
  function json(r){ return r.json().then(function(d){ if(!r.ok){ throw new Error(d.description||d.message||''); } return d; }); }
  function post(u,b){ return fetch(u,{method:'POST',headers:H,body:JSON.stringify(b)}).then(json); }
  function get(){ return fetch('/cart.js',{headers:{'Accept':'application/json'}}).then(json); }
  var syncing=null, target=0, loading=null, waiting=null;
  function refresh(){ loading=get().then(function(c){ if(syncing){ lines=c.items||[]; } else { render(c); } }).catch(function(){}).then(function(){ loading=null; }); return loading; }
  function apply(goal){
    var want={}, upd={}, add=[], seen={}, p=Promise.resolve();
    compose(goal).forEach(function(x){ want[x.t.id]=x.q; });
    lines.forEach(function(it){ var id=it.variant_id; if(!BY[id]){ return; } var w=seen[id]?0:(want[id]||0); seen[id]=1; if(it.quantity!==w){ upd[it.key]=w; } });
    TIERS.forEach(function(t){ if(want[t.id]&&!seen[t.id]){ add.push({id:t.id,quantity:want[t.id]}); } });
    if(add.length){ p=p.then(function(){ return post('/cart/add.js',{items:add}); }); }
    return p.then(function(){ return Object.keys(upd).length?post('/cart/update.js',{updates:upd}):get(); }).then(function(c){ lines=c.items||[]; return c; });
  }
  // екранът се сменя веднага, а Shopify се обновява отзад; бързите натискания се събират в едно
  function set(n){
    target=Math.max(0,n); $('[data-err]').textContent=''; predict(target); if(syncing){ return syncing; }
    function loop(){ var g=target; return apply(g).then(function(c){ return target!==g?loop():c; }); }
    syncing=(loading||Promise.resolve()).then(loop).then(function(c){ syncing=null; render(c); var b=waiting; waiting=null; if(b){ b.click(); } },function(e){ syncing=null; waiting=null; return refresh().then(function(){ $('[data-err]').textContent=(e&&e.message)||'Нещо се обърка. Опитай пак.'; }); });
    return syncing;
  }
  // страницата „Благодаря“ показва е-книгата според броя шишета в поръчката
  window.addEventListener('click',function(e){
    if(!(e.target instanceof Element)||!e.target.closest('#zrDrawer .zr-dr__go, #zrDrawer .mw-btn-modal')){ return; }
    try{ localStorage.setItem('zrPacks',packs); }catch(x){}
  },true);
  // поръчката изчаква обновяването (middleware.bg чете количката точно при натискането), после и самата форма
  var pressing=false, busy=false;
  window.addEventListener('click',function(e){
    if(pressing||!(e.target instanceof Element)){ return; } var b=e.target.closest('#zrDrawer .zr-dr__go, #zrDrawer .mw-btn-modal'); if(!b){ return; }
    var mw=document.querySelector('script[src*="co.middleware.bg"]'); if(!syncing&&!mw){ return; }
    e.preventDefault(); e.stopImmediatePropagation();
    if(syncing){ waiting=b; return; }
    if(busy){ return; } busy=true; b.classList.add('zr-wait'); $('[data-err]').textContent='';
    // в отделна стъпка: браузърът пропуска a.click(), докато тече друго натискане на същия бутон
    new Promise(function(r){ setTimeout(r,0); }).then(function(){ return form(12000); }).then(function(ok){ busy=false; b.classList.remove('zr-wait'); if(!ok){ $('[data-err]').textContent='Формата не се зареди. Опитай пак.'; } });
  },true);
  items.addEventListener('click',function(e){
    var row=e.target.closest('.zr-dr__it'), b=e.target.closest('button'); if(!row||!b){ return; }
    var by=b.hasAttribute('data-inc')?1:b.hasAttribute('data-dec')?-1:0, own=row.hasAttribute('data-packs'), q=own?packs:Number(row.dataset.q), n=by?Math.max(1,q+by):0;
    if(own){ set(n); if(!n){ $('.zr-dr__x').focus(); } } else { post('/cart/change.js',{id:row.dataset.key,quantity:n}).then(render).catch(refresh); }
  });
  var back=null;
  function open(){ if(root.classList.contains('on')){ return; } back=document.activeElement; refresh(); root.classList.add('on'); root.setAttribute('aria-hidden','false'); document.documentElement.classList.add('zr-lock'); setTimeout(function(){ $('.zr-dr__x').focus(); },60); }
  function close(){ root.classList.remove('on'); root.setAttribute('aria-hidden','true'); document.documentElement.classList.remove('zr-lock'); if(back&&back.focus){ back.focus({preventScroll:true}); } }
  root.querySelectorAll('[data-close]').forEach(function(b){ b.addEventListener('click',close); });
  root.addEventListener('keydown',function(e){
    if(e.key==='Escape'){ close(); } if(e.key!=='Tab'){ return; }
    var f=[].filter.call(root.querySelectorAll('button:not([disabled]),a[href]'),function(x){ return x.offsetParent; }), a=f[0], z=f[f.length-1];
    if(e.shiftKey&&document.activeElement===a){ e.preventDefault(); z.focus(); } else if(!e.shiftKey&&document.activeElement===z){ e.preventDefault(); a.focus(); }
  });
  window.addEventListener('click',function(e){
    if(!(e.target instanceof Element)||!e.target.closest('#cart-icon-bubble')||e.metaKey||e.ctrlKey){ return; }
    e.preventDefault(); e.stopImmediatePropagation(); open();
  },true);
  paint({packs:0,price:0,old:0,gifts:0,total:0});
  if(Number(root.dataset.count)){ refresh(); }
  // „Преминаване към плащане“ отваря формата на middleware.bg
  function shown(){ var b=document.querySelector('#mw-modal .mw-complete-button'); return !!b&&b.getClientRects().length>0; }
  // middleware.bg тегли настройките си с две заявки (co.php); преди това праща към плащането на Shopify, затова чакаме и двете
  function ready(){ var n=performance.now(), r=performance.getEntriesByType('resource').filter(function(e){ return e.name.indexOf('/shopify/co/co.php')>0&&e.responseEnd>0; }).map(function(e){ return e.responseEnd; });
    return r.length>0&&n-Math.max.apply(null,r)>(r.length>1?400:2500); }
  // натиска скрития линк към плащането; ако middleware.bg още не слуша, спира линка и пробва пак
  function press(){ var a=$('.zr-dr__go'), missed=false, g=function(e){ e.preventDefault(); missed=true; }; a.addEventListener('click',g); pressing=true; a.click(); pressing=false; a.removeEventListener('click',g); return !missed; }
  function form(ms){ return new Promise(function(ok){ var t=Date.now(), last=0; (function w(){ if(shown()){ ok(true); return; } if(Date.now()-t>ms){ ok(false); return; } if(ready()&&Date.now()-last>3000&&press()){ last=Date.now(); } setTimeout(w,120); })(); }); }
  // „Поръчай сега“: количката става точно избраната оферта и се отваря
  function order(id){
    var t=BY[id]; open(); set(t.packs);
    if(window.zrPixel){ window.zrPixel('AddToCart',{content_type:'product_group',content_ids:[D.id],content_name:D.name,value:t.price/100,currency:'EUR',num_items:t.packs}); }
  }
  window.zrCart={open:open,order:order,close:close,has:function(id){ return !!BY[id]; }};
  if(/[?&#]kolichka/.test(location.href)){ open(); }
})();
