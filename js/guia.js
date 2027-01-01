// Mascote do Clausa como guia: fica no canto e troca a fala conforme a parte da página.
// Clicar nele mostra ou esconde a fala; o × recolhe, e a escolha fica guardada só neste aparelho.
(function(){
  var PAG=(location.pathname.split("/").pop()||"index.html").replace(/\.html$/,"");
  var FALAS={
    index:[["capa","oi","Oi! Eu sou o Clausa. Rola a página que eu te mostro."],["folhas","achou","Olha quanta folha. É no meio disso que a multa se esconde."],["leitura","pensa","Eu marco o que pede atenção e explico o motivo."],["sigilo","pisca","No modo sigilo, o contrato não sai do seu aparelho."],["assina","feliz","Eu aponto. Quem decide é você."],
      ["#teste","oi","Cola um trecho aqui que eu leio."],["#na-pratica","pensa","Escolhe um tipo de contrato e veja o que eu aponto."],["#escritorios","oi","Aqui a equipe inteira segue o mesmo critério."],["#faq","pensa","Ficou com dúvida? A resposta pode estar aqui."],["#lista","feliz","Deixa seu contato e a gente marca uma conversa."]],
    advogados:[["main","oi","Oi! Você me diz o que o escritório confere, e eu procuro em cada contrato."],["#conta","pensa","Escolhe o tamanho da equipe e veja quanto fica."],["#regras","oi","Aqui entram as regras do seu escritório."],["#na-pratica","pensa","Escolhe um tipo de contrato e veja o que eu aponto."],["#planos","oi","São 30 dias grátis por escritório, sem fidelidade."],["#como-funciona","pensa","Te mostro o caminho, passo a passo."],["#perguntas","pensa","Ficou com dúvida? A resposta pode estar aqui."],["#inscricao","feliz","Deixa seu contato que o Pedro fala com você."]],
    entrar:[["body","pisca","Dá pra testar sem conta. Com ela, seus contratos ficam salvos."]],
    privacidade:[["main","oi","Aqui está o que acontece com os seus dados."]],
    seguranca:[["main","pisca","Contrato é coisa séria. Veja como eu cuido do seu."]],
    termos:[["main","pensa","Você já sabe: ler antes de aceitar. Vale para este aqui também."]]
  };
  var L=FALAS[PAG];if(!L)return;
  var calmo=matchMedia("(prefers-reduced-motion: reduce)").matches||!!(navigator.connection&&navigator.connection.saveData),estreito=matchMedia("(max-width:860px)"),atual="",relogio,livre=0;
  function guarda(v){try{localStorage.setItem("clausa-guia",v)}catch(e){}}
  function guardado(){try{return localStorage.getItem("clausa-guia")}catch(e){return null}}
  var g=document.createElement("aside");g.className="guia calado";g.setAttribute("aria-label","Guia do Clausa");
  g.innerHTML='<div class="guia-b"><p></p><button class="guia-x" type="button" aria-label="Recolher o guia">×</button></div><button class="guia-m" type="button"><img width="340" height="241" alt=""></button>';
  var fala=g.querySelector("p"),img=g.querySelector("img"),bt=g.querySelector(".guia-m");
  function rotulo(){bt.setAttribute("aria-label",g.classList.contains("calado")?"Mostrar a dica do Clausa":"Esconder a dica do Clausa");bt.setAttribute("aria-expanded",String(!g.classList.contains("calado")))}
  function mostra(sim){clearTimeout(relogio);g.classList.toggle("calado",!sim);rotulo();if(sim)relogio=setTimeout(function(){mostra(false)},estreito.matches?5500:10000)}
  function cara(c){var u="img/mascote/"+c+(calmo?"-parado":"")+".webp";if(img.getAttribute("src")!==u)img.src=u}
  function diz(c,t){cara(c);fala.textContent=t;if(!g.classList.contains("pequeno"))mostra(true)}
  function onde(){
    var filme=document.querySelector(".filme"),meio=innerHeight*.55,achou=L[0];
    if(filme&&filme.getBoundingClientRect().bottom>meio){var c=filme.dataset.ativa;if(!c)[].forEach.call(document.querySelectorAll(".cena"),function(s){if(s.getBoundingClientRect().top<meio)c=s.dataset.cena});return L.filter(function(x){return x[0]===c})[0]||achou}
    L.forEach(function(x){if(!/^[a-z-]+$/.test(x[0])||x[0]==="main"||x[0]==="body"){var e=document.querySelector(x[0]);if(e&&e.getBoundingClientRect().top<meio)achou=x}});return achou}
  function olha(){var x=onde();if(x[0]===atual)return;var primeira=!atual;atual=x[0];if(Date.now()<livre)return;if(estreito.matches&&(primeira||x===L[0])){mostra(false);cara(x[1]);fala.textContent=x[2];return}/* no celular o balão não abre em cima do botão principal */diz(x[1],x[2])}
  var pd=0;function pede(){if(!pd){pd=1;requestAnimationFrame(function(){pd=0;olha()})}}
  bt.onclick=function(){if(g.classList.contains("pequeno")){g.classList.remove("pequeno");guarda("aberto");mostra(true)}else mostra(g.classList.contains("calado"))};
  g.querySelector(".guia-x").onclick=function(){g.classList.add("pequeno");guarda("pequeno");mostra(false);bt.focus({preventScroll:true})};
  if(guardado()==="pequeno")g.classList.add("pequeno");
  window.guiaClausa={fala:function(c,t){livre=Date.now()+1200;diz(c,t)}};
  function liga(){document.body.appendChild(g);rotulo();olha();addEventListener("scroll",pede,{passive:true});addEventListener("cena",pede);addEventListener("resize",pede)}
  if(document.readyState==="complete")setTimeout(liga,500);else addEventListener("load",function(){setTimeout(liga,500)});
})();
