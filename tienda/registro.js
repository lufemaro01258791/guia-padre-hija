/* Registro propio de visitas de Esencia de Hoy. Alimenta tienda/admin/.
   No guarda nombres, correos, teléfonos ni nada que la persona escriba. */
(function(){
  'use strict';
  /* Si la página se abre sin estar a la vista (TikTok la carga por adelantado), no cuenta como visita hasta que alguien la vea. */
  if(document.visibilityState&&document.visibilityState!=='visible'){
    var espera=function(){if(document.visibilityState==='visible'){document.removeEventListener('visibilitychange',espera);iniciar();}};
    document.addEventListener('visibilitychange',espera);
  }else iniciar();
  function iniciar(){
  try{
    /* TikTok abre la página por adelantado en Android antes de que alguien toque el anuncio: eso no es una visita. */
    if(/crawler=tiktok_preloading/i.test(location.search))return;
    var URL_REG='https://fobmhmmhtdxdprnvyqoh.supabase.co/rest/v1/rpc/registro?apikey=sb_publishable_Nx2JT_WxAziWfsfBX1eZXA_PpjVjfmX';
    var ruta=location.pathname;
    var prod=/\/concilia-tu-banco\//.test(ruta)?'kit':/\/tienda\//.test(ruta)?'tienda':/\/postres\//.test(ruta)?'postres':/\/hablando\//.test(ruta)?'hablando':/\/calma-mental\//.test(ruta)?'calma':'guia';
    var pag=/(comprar|pagar)\.html/.test(ruta)?'comprar':/gracias\.html/.test(ruta)?'gracias':prod==='tienda'?'tienda':'venta';

    function uuid(){
      if(window.crypto&&crypto.randomUUID)return crypto.randomUUID();
      var b=crypto.getRandomValues(new Uint8Array(16));b[6]=b[6]&15|64;b[8]=b[8]&63|128;
      var h=[].map.call(b,function(x){return ('0'+x.toString(16)).slice(-2);}).join('');
      return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20);
    }
    function leer(a,k){try{return a.getItem(k)||'';}catch(e){return '';}}
    function poner(a,k,v){try{a.setItem(k,v);}catch(e){}}
    var L,S;try{L=window.localStorage;}catch(e){}try{S=window.sessionStorage;}catch(e){}
    var es=/^[0-9a-f-]{36}$/;
    var vid=leer(L,'eh_vid');if(!es.test(vid)){vid=uuid();poner(L,'eh_vid',vid);}
    /* Una visita termina tras 30 minutos sin actividad. */
    var ses={};try{ses=JSON.parse(leer(S,'eh_ses')||'{}');}catch(e){}
    if(!es.test(ses.id||'')||Date.now()-(ses.t||0)>18e5){
      var q=new URLSearchParams(location.search),lim=function(v,n){return (v||'').replace(/[<>"']/g,'').slice(0,n);};
      var ref='';try{var rh=new URL(document.referrer).hostname;if(rh&&rh!==location.hostname)ref=rh.replace(/^(www|l|lm|m)\./,'');}catch(e){}
      ses={id:uuid(),f:lim(q.get('utm_source')||q.get('o')||ref,60),m:lim(q.get('utm_medium'),60),c:lim(q.get('utm_campaign'),80),a:lim(q.get('utm_content')||q.get('a'),80)};
    }
    function guardar(){ses.t=Date.now();poner(S,'eh_ses',JSON.stringify(ses));}
    guardar();

    var ev=[],zonas={},act=0,sc=0,zonaAct='',ultimaAccion=Date.now()-22000,humano=false,actTotal=0,muertos=0,carga=null;
    function txt(el){return ((el&&el.textContent)||'').replace(/\s+/g,' ').trim();}

    /* Zonas de la página, en orden */
    var lista=[];
    [].forEach.call(document.querySelectorAll(pag==='comprar'?'header,main,footer':'header,section,article.prod,footer'),function(el){
      if(el.parentElement&&el.parentElement.closest('section,header'))return;
      var tag=el.tagName.toLowerCase(),h=el.querySelector('h1,h2,h3'),n;
      if(tag==='header')n='Inicio (lo primero que ve)';
      else if(tag==='footer')n='Pie de página';
      else if(tag==='main')n='Botón de pagar e instrucciones';
      else if(el.classList.contains('prod'))n='Producto: '+txt(h);
      else n=txt(h)||'Zona '+(lista.length+1);
      var o=lista.length;
      lista.push({el:el,z:el.id||(el.getAttribute('data-p')?'p-'+el.getAttribute('data-p'):tag+'-'+o),n:n.slice(0,90),o:o});
    });
    function zonaDe(el){for(var i=lista.length-1;i>=0;i--)if(lista[i].el.contains(el))return lista[i];return null;}
    function zonaVisible(){
      var c=window.innerHeight*0.45,mejor=null;
      for(var i=0;i<lista.length;i++){var r=lista[i].el.getBoundingClientRect();if(r.height&&r.top<=c&&r.bottom>c)mejor=lista[i];}
      return mejor;
    }

    function galleta(){try{return (document.cookie.match(/(?:^|; )_fbp=([^;]*)/)||[])[1]||'';}catch(e){return '';}}
    function enviar(vis){
      var z=Object.keys(zonas).map(function(k){return zonas[k];}).filter(function(x){return x.ms>0;}).map(function(x){return {z:x.z,n:x.n,o:x.o,ms:Math.min(Math.round(x.ms),60000)};});
      var d={sid:ses.id,vid:vid,prod:prod,pag:pag,fuente:ses.f,medio:ses.m,campana:ses.c,anuncio:ses.a,fbp:galleta(),
        vis:vis?'1':'0',act:Math.min(Math.round(act),60000),sc:(pag==='venta'||pag==='tienda')?sc:0,zona:zonaAct,ev:ev.slice(0,40),zonas:z};
      if(leer(L,'eh_interno')==='1')d.int='1';
      if(carga!==null)d.carga=carga;
      var t=JSON.stringify(d),ok=false;
      try{ok=navigator.sendBeacon&&navigator.sendBeacon(URL_REG,t);}catch(e){}
      if(!ok){try{fetch(URL_REG,{method:'POST',body:t,keepalive:true,headers:{'Content-Type':'text/plain'}}).catch(function(){});}catch(e){}}
      ev=[];zonas={};act=0;guardar();
    }
    function anotar(t,z,d){if(ev.length<40)ev.push({t:t,z:z||'',d:(d||'').slice(0,120)});}

    /* Tiempo de atención: solo cuenta con la página a la vista y con actividad en los últimos 30 s */
    var paso=500,antes=Date.now();
    setInterval(function(){
      var ya=Date.now(),dt=Math.min(ya-antes,1000);antes=ya;
      if(document.visibilityState!=='visible'||ya-ultimaAccion>30000)return;
      act+=dt;actTotal+=dt;
      var z=zonaVisible();
      if(z){zonaAct=z.n;var g=zonas[z.z]||(zonas[z.z]={z:z.z,n:z.n,o:z.o,ms:0});g.ms+=dt;}
      if(!ses.li&&pag==='venta'&&actTotal>=30000&&sc>=50){
        ses.li=1;anotar('interesado','',Math.round(actTotal/1000)+' s y '+sc+' % leído');
        /* Señal para Meta: gente que de verdad leyó. Sirve para volver a mostrarle anuncios. */
        try{if(window.fbq&&leer(L,'eh_interno')!=='1')fbq('trackCustom','LectorInteresado',{producto:prod,anuncio:ses.a});}catch(e){}
      }
    },paso);
    var hitos={};
    /* Persona real: la primera vez que toca o mueve la pantalla queda anotado. Sin eso, la visita solo suma 8 s de lectura. */
    function real(){ultimaAccion=Date.now();if(!humano){humano=true;if(!ses.h){ses.h=1;anotar('clic','','Tocó o movió la pantalla (persona real)');}}}
    /* Una animación guiada a la vista (ejercicio de respiración) cuenta como atención aunque la persona no toque la pantalla. */
    window.EH_vivo=function(){ultimaAccion=Date.now();};
    function mover(e){
      if(e)real();
      var alto=document.documentElement.scrollHeight,p=Math.min(100,Math.round((window.pageYOffset+window.innerHeight)/alto*100));
      if(p>sc)sc=p;
      if(pag==='venta')[10,25,50,75,100].forEach(function(h){if(sc>=h-(h===100?3:0)&&!hitos[h]){hitos[h]=1;anotar('scroll','',h+' %');}});
    }
    window.addEventListener('scroll',mover,{passive:true});
    ['pointerdown','keydown','touchstart'].forEach(function(n){window.addEventListener(n,real,{passive:true});});

    document.addEventListener('click',function(e){
      var el=e.target&&e.target.closest?e.target:null;if(!el)return;
      var z=zonaDe(el),zk=z?z.z:'',b=el.closest('a,button,summary');
      if(!b){
        if(el.closest('input,select,textarea,label'))return;
        if(muertos<10&&el.closest('img,figure,svg,h1,h2,h3,li,.price,.precio')){muertos++;anotar('muerto',zk,el.closest('img')?'Imagen: '+(el.closest('img').alt||''):txt(el).slice(0,80));}
        return;
      }
      var href=b.getAttribute('href')||'',t=txt(b.querySelector('b')||b).slice(0,80)||b.getAttribute('aria-label')||'';
      if(b.tagName==='SUMMARY'){if(!b.parentElement.open)anotar('pregunta',zk,t);return;}
      if(/wa\.me/.test(href)){anotar('whatsapp',zk,t);enviar(true);return;}
      var compra=pag!=='gracias'&&(/^btn(\d|Sticky)/.test(b.id)||b.id==='pagar'||/comprar\.html/.test(href)||b.getAttribute('data-ir')==='directo');
      if(compra){anotar('comprar',zk,(b.id==='btnSticky'?'Botón fijo de abajo':b.id==='pagar'?'Pagar con Wompi':(z?z.n:t)));enviar(true);return;}
      if(pag==='gracias'&&(b.id==='btnTodo'||b.id==='btnUno'||b.hasAttribute('download'))){anotar('descarga',zk,t);return;}
      anotar('clic',zk,t);
      if(b.tagName==='A')enviar(true);
    },true);

    document.addEventListener('visibilitychange',function(){ultimaAccion=Date.now();antes=Date.now();enviar(document.visibilityState==='visible');});
    window.addEventListener('pagehide',function(){enviar(false);});

    anotar('entrada','',txt(document.querySelector('h1')).slice(0,110));
    /* La visita se registra desde el primer segundo, sin esperar a que cargue todo. Antes solo contaban quienes aguantaban hasta el final de la carga (o 4 s), y quien se iba antes no quedaba anotado. */
    enviar(document.visibilityState==='visible');
    function arrancar(){
      try{var n=performance.getEntriesByType('navigation')[0];if(n&&n.loadEventStart>0)carga=Math.round(n.loadEventStart);}catch(e){}
      mover();var z=zonaVisible();if(z)zonaAct=z.n;
      enviar(document.visibilityState==='visible');carga=null;
      setTimeout(function(){if(document.visibilityState==='visible')enviar(true);},5000);
      setInterval(function(){if(document.visibilityState==='visible')enviar(true);},15000);
    }
    if(document.readyState==='complete')setTimeout(arrancar,300);else{var ya=false,ir=function(){if(!ya){ya=true;setTimeout(arrancar,300);}};window.addEventListener('load',ir);setTimeout(ir,4000);}
  }catch(e){}
  }
})();
