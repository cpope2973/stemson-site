(function(){
    var header=document.querySelector('header');
    var onScroll=function(){header.classList.toggle('scrolled', window.scrollY>30)};
    window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

    var btn=document.getElementById('menuBtn'), menu=document.getElementById('menu');
    btn.addEventListener('click',function(){var o=menu.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
    menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){menu.classList.remove('open');btn.setAttribute('aria-expanded','false')})});

    var els=document.querySelectorAll('.reveal');
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(entries){entries.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
      els.forEach(function(el){io.observe(el)});
    } else { els.forEach(function(el){el.classList.add('in')}); }
  })();
