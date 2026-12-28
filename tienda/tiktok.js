/* Píxel de TikTok (ID D1FJ0SBC77U9O7GC2750), compartido por todas las páginas de la guía.
   - Las visitas del dueño (localStorage eh_interno = 1) no se envían, igual que con el píxel de Meta.
   - window.tt('Evento', {parámetros extra}, 'id-de-evento') manda un evento con el producto y el valor ya puestos.
   - Si TikTok no carga (bloqueador de anuncios), tt() no hace nada y la compra sigue funcionando. */
(function(){
  var ID='D1FJ0SBC77U9O7GC2750';
  var interno=false;
  try{interno=localStorage.getItem('eh_interno')==='1';}catch(e){}
  /* Cada página puede definir window.TT_PRODUCT={id,name,price} antes de cargar este archivo. Sin eso, el producto es «Criar a mi hija». */
  var PR=window.TT_PRODUCT||{id:'guia-padre-hija',name:'Criar a mi hija siendo padre soltero',price:9000};
  window.tt=function(ev,extra,eventId){
    try{
      if(interno||!window.ttq)return;
      var p={
        contents:[{content_id:PR.id,content_type:'product',content_name:PR.name,quantity:1,price:PR.price}],
        content_type:'product',
        value:PR.price,
        currency:'COP'
      };
      if(extra){for(var k in extra){if(Object.prototype.hasOwnProperty.call(extra,k))p[k]=extra[k];}}
      if(eventId)window.ttq.track(ev,p,{event_id:String(eventId)});
      else window.ttq.track(ev,p);
    }catch(e){}
  };
  if(interno)return;
  !function(w,d,t){w.TiktokAnalyticsObject=t;var ttq=w[t]=w[t]||[];ttq.methods=["page","track","identify","instances","debug","on","off","once","ready","alias","group","enableCookie","disableCookie","holdConsent","revokeConsent","grantConsent"],ttq.setAndDefer=function(t,e){t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}};for(var i=0;i<ttq.methods.length;i++)ttq.setAndDefer(ttq,ttq.methods[i]);ttq.instance=function(t){for(var e=ttq._i[t]||[],n=0;n<ttq.methods.length;n++)ttq.setAndDefer(e,ttq.methods[n]);return e},ttq.load=function(e,n){var r="https://analytics.tiktok.com/i18n/pixel/events.js",o=n&&n.partner;ttq._i=ttq._i||{},ttq._i[e]=[],ttq._i[e]._u=r,ttq._t=ttq._t||{},ttq._t[e]=+new Date,ttq._o=ttq._o||{},ttq._o[e]=n||{};n=document.createElement("script");n.type="text/javascript",n.async=!0,n.src=r+"?sdkid="+e+"&lib="+t;var s0=document.getElementsByTagName("script")[0];(window.EH_tarde||function(f){f()})(function(){s0.parentNode.insertBefore(n,s0)})};
    ttq.load(ID);
    ttq.page();
  }(window,document,'ttq');
})();
