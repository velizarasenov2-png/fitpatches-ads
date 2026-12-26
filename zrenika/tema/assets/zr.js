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
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var btn=form.querySelector('[type=submit]'); if(btn.getAttribute('aria-disabled')==='true'){ return; }
      var id=new FormData(form).get('id'), drawer=document.querySelector('cart-drawer');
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
  var map={gallery:gallery,buy:buy,tabs:tabs,stick:stick};
  function init(scope){ scope.querySelectorAll('[data-zr]').forEach(function(el){ if(!el.zr){ el.zr=1; map[el.dataset.zr](el); } }); }
  init(document);
  document.addEventListener('shopify:section:load',function(e){ init(e.target); });
})();
