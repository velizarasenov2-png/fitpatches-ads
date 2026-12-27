(function(){
  function gallery(root){
    var track=root.querySelector('[data-track]'), thumbs=[].slice.call(root.querySelectorAll('[data-thumb]'));
    if(!track){ return; }
    var cur=0, n=track.children.length;
    function mark(i){ cur=i; thumbs.forEach(function(t,k){ t.setAttribute('aria-current', k===i ? 'true' : 'false'); });
      var t=thumbs[i]; if(t){ var list=t.closest('ul'); var li=t.parentNode; list.scrollLeft=li.offsetLeft-list.offsetLeft-(list.clientWidth-li.clientWidth)/2; } }
    function go(i){ i=(i+n)%n; track.scrollTo({left:i*track.clientWidth}); mark(i); }
    thumbs.forEach(function(t,i){ t.addEventListener('click',function(){ go(i); }); });
    root.querySelectorAll('[data-dir]').forEach(function(b){ b.addEventListener('click',function(){ go(cur+Number(b.dataset.dir)); }); });
    track.addEventListener('scroll',function(){ var i=Math.round(track.scrollLeft/track.clientWidth); if(i!==cur){ mark(i); } },{passive:true});
  }
  function buy(root){
    var form=root.querySelector('form'), price=root.querySelector('[data-price]'), msg=root.querySelector('[data-msg]');
    if(!form){ return; }
    form.addEventListener('change',function(e){ if(e.target.name==='id' && price){ price.innerHTML=e.target.closest('[data-opt]').querySelector('template').innerHTML; } });
    var quick=form.querySelector('[data-quick]');
    if(quick){ quick.addEventListener('click',function(){
      if(quick.getAttribute('aria-disabled')==='true'){ return; }
      var id=new FormData(form).get('id'), H={'Content-Type':'application/json','Accept':'application/json'};
      quick.setAttribute('aria-disabled','true'); msg.textContent='';
      fetch('/cart/clear.js',{method:'POST',headers:H})
      .then(function(){ return fetch(form.dataset.add,{method:'POST',headers:H,body:JSON.stringify({items:[{id:Number(id),quantity:1}],sections:'cart-drawer,cart-icon-bubble',sections_url:location.pathname})}); })
      .then(function(r){ return r.json().then(function(d){ if(!r.ok){ throw new Error(d.description||d.message||''); } return d; }); })
      .then(function(d){
        quick.removeAttribute('aria-disabled');
        if(!window.mw_key){ location.href=form.dataset.cart; return; }
        refresh(d.sections||{});
        // middleware.bg отваря формата си при клик върху бутон с name="checkout"
        var go=document.createElement('button'); go.type='button'; go.name='checkout'; go.hidden=true; document.body.appendChild(go); go.click(); go.remove();
      })
      .catch(function(err){ quick.removeAttribute('aria-disabled'); msg.textContent=(err&&err.message)||form.dataset.err; });
    }); }
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var btn=form.querySelector('[type=submit]'); if(btn.getAttribute('aria-disabled')==='true'){ return; }
      var id=new FormData(form).get('id'), drawer=document.querySelector('cart-drawer');
      if(window.zrCart&&window.zrCart.has(id)){ msg.textContent=''; btn.setAttribute('aria-disabled','true'); btn.classList.add('zr-wait'); window.zrCart.order(id).then(function(){ btn.removeAttribute('aria-disabled'); btn.classList.remove('zr-wait'); }); return; }
      btn.setAttribute('aria-disabled','true'); msg.textContent='';
      fetch(form.dataset.add,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({items:[{id:Number(id),quantity:1}],sections:drawer?'cart-drawer,cart-icon-bubble':undefined,sections_url:location.pathname})})
      .then(function(r){ return r.json().then(function(d){ if(!r.ok){ throw new Error(d.description||d.message||''); } return d; }); })
      .then(function(d){
        btn.removeAttribute('aria-disabled'); msg.textContent=form.dataset.ok;
        try{ if(!drawer||!drawer.renderContents||!d.sections){ throw 0; } drawer.classList.remove('is-empty'); drawer.renderContents(d); }
        catch(err){ location.href=form.dataset.cart; }
      })
      .catch(function(err){ btn.removeAttribute('aria-disabled'); msg.textContent=(err&&err.message)||form.dataset.err; });
    });
  }
  function refresh(s){
    [['cart-drawer','#CartDrawer'],['cart-icon-bubble','#cart-icon-bubble']].forEach(function(x){
      var to=document.querySelector(x[1]); if(!to||!s[x[0]]){ return; }
      var doc=new DOMParser().parseFromString(s[x[0]],'text/html'), from=doc.querySelector(x[1])||doc.querySelector('.shopify-section'); if(from){ to.innerHTML=from.innerHTML; }
    });
    var d=document.querySelector('cart-drawer'); if(d){ d.classList.remove('is-empty'); }
  }
  function tabs(root){
    var bs=[].slice.call(root.querySelectorAll('[role=tab]'));
    function sel(i,f){ bs.forEach(function(b,k){ var on=k===i; b.setAttribute('aria-selected',on?'true':'false'); b.tabIndex=on?0:-1; document.getElementById(b.getAttribute('aria-controls')).hidden=!on; }); if(f){ bs[i].focus(); } }
    bs.forEach(function(b,i){
      b.addEventListener('click',function(){ sel(i); });
      b.addEventListener('keydown',function(e){ var k={ArrowRight:i+1,ArrowLeft:i-1,Home:0,End:bs.length-1}[e.key]; if(k!==undefined){ e.preventDefault(); sel((k+bs.length)%bs.length,true); } });
    });
  }
  function stick(el){
    var target=document.getElementById('offers'); if(!target||!('IntersectionObserver' in window)){ return; }
    new IntersectionObserver(function(es){ var e=es[0]; el.classList.toggle('on',!e.isIntersecting&&e.boundingClientRect.top<0); }).observe(target);
  }
  function cards(root){
    var row=root.querySelector('[data-row]'), nav=root.querySelector('.zr-revs__nav'); if(!row||!nav){ return; }
    function fit(){ nav.hidden=row.scrollWidth<=row.clientWidth+2; }
    fit(); window.addEventListener('resize',fit);
    nav.querySelectorAll('button').forEach(function(b){ b.addEventListener('click',function(){
      var step=row.firstElementChild.offsetWidth+16, max=row.scrollWidth-row.clientWidth, x=row.scrollLeft+Number(b.dataset.dir)*step;
      if(Number(b.dataset.dir)>0&&row.scrollLeft>=max-2){ x=0; } if(Number(b.dataset.dir)<0&&row.scrollLeft<=2){ x=max; }
      row.scrollTo({left:x}); }); });
  }
  var map={cards:cards,gallery:gallery,buy:buy,tabs:tabs,stick:stick};
  function init(scope){ scope.querySelectorAll('[data-zr]').forEach(function(el){ if(!el.zr){ el.zr=1; map[el.dataset.zr](el); } }); }
  // „Завърши поръчката“ във формата на middleware.bg светва, щом всичко задължително е попълнено
  function paint(){
    var m=document.getElementById('mw-modal'), go=m&&m.querySelector('.mw-complete-button'); if(!go){ return; }
    var req=[].slice.call(m.querySelectorAll('input[required],select[required],textarea[required]')), ph=m.querySelector('#mw-phone');
    var ok=req.length>0&&req.every(function(f){ return (f.value||'').trim(); })&&(!ph||ph.value.replace(/\D/g,'').length>=9);
    go.classList.toggle('zr-ready',ok);
  }
  if(document.querySelector('script[src*="co.middleware.bg"]')){ setInterval(paint,500); }
  init(document);
  document.addEventListener('shopify:section:load',function(e){ init(e.target); });
})();
