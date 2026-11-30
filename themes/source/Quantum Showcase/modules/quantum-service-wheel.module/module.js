(function(){
  document.querySelectorAll('.imsx-wheel').forEach(function(w){
    var panel=w.querySelector('.imsx-wheel-panel'),num=panel.querySelector('.imsx-wheel-num'),nm=panel.querySelector('.imsx-wheel-name'),tx=panel.querySelector('.imsx-wheel-text'),go=panel.querySelector('.imsx-wheel-go');
    var links=w.querySelectorAll('.imsx-wheel-list a'),segs=w.querySelectorAll('.imsx-seg');
    function show(i){
      var l=links[i]; if(!l) return;
      num.textContent='0'+(i+1); nm.textContent=l.getAttribute('data-name'); tx.textContent=l.getAttribute('data-text'); go.setAttribute('href',l.getAttribute('href'));
      segs.forEach(function(s){s.classList.toggle('is-on',+s.getAttribute('data-i')===i)});
      links.forEach(function(a){a.classList.toggle('is-on',+a.getAttribute('data-i')===i)});
    }
    segs.forEach(function(s){['mouseenter','focus'].forEach(function(e){s.addEventListener(e,function(){show(+s.getAttribute('data-i'))})})});
    links.forEach(function(a){['mouseenter','focus'].forEach(function(e){a.addEventListener(e,function(){show(+a.getAttribute('data-i'))})})});
    show(0);
  });
})();
