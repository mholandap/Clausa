// Comportamento comum das páginas públicas: barra do topo, blocos que surgem, abas e estátua.
(function(){
  var q=function(s){return [].slice.call(document.querySelectorAll(s))},$=function(i){return document.getElementById(i)};
  var topo=document.querySelector(".topo"),papel=document.querySelector(".papel");
  function cor(){topo.classList.toggle("cheio",papel?papel.getBoundingClientRect().top<74:scrollY>30)}
  if(topo){addEventListener("scroll",cor,{passive:true});cor()}
  var ab=q(".aba");function abre(b,foco){ab.forEach(function(o){var s=o===b;o.setAttribute("aria-selected",s);o.tabIndex=s?0:-1;$(o.getAttribute("aria-controls")).hidden=!s});if(foco)b.focus()}
  ab.forEach(function(b,i){b.onclick=function(){abre(b)};b.onkeydown=function(e){var d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d)abre(ab[(i+d+ab.length)%ab.length],1)}});
  if(matchMedia("(prefers-reduced-motion: reduce)").matches||!("IntersectionObserver" in window))return;
  document.documentElement.classList.add("anima");
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("v");io.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px"});q(".sobe").forEach(function(e){io.observe(e)});
  var me=document.querySelector(".capa .mesa"),pd=0;
  if(me)addEventListener("scroll",function(){if(!pd&&scrollY<1100){pd=1;requestAnimationFrame(function(){pd=0;me.style.transform="translateY("+(scrollY*.12).toFixed(1)+"px) scale("+(1+scrollY*.00012).toFixed(4)+")"})}},{passive:true});
})();
