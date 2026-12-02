/* esτocasτic — efectos de home y linktree (solo estas dos páginas; ver CLAUDE.md, «Efectos visuales»).
   Mezcla  los faders del home (y los enlaces del linktree) escalan la amplitud de las ondas del fondo.
   Brillo  el símbolo cromado se inclina hacia el cursor o el dedo y le pasa un reflejo.
   Oleaje  faders y enlaces flotan con la onda más cercana y se quedan quietos al observarlos.
   Se apoyan en los ganchos de bg.js (EST_BG.gain / tick / at). Con prefers-reduced-motion no se mueve nada. */
(function(){
  var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FX=window.EST_BG=window.EST_BG||{};
  var chs=[].slice.call(document.querySelectorAll('.ch')),lks=[].slice.call(document.querySelectorAll('.lk'));
  var home=chs.length>0,items=home?chs:lks;
  var X=[],Y=[],sx=140,SY=260,lv=[],tg=[];   /* centros en coordenadas de página, anchura y nivel de cada elemento */

  function measure(){
    var sc=window.scrollX||0,sr=window.scrollY||0;
    items.forEach(function(el,n){
      el.style.translate='';
      var r=el.getBoundingClientRect();X[n]=r.left+sc+r.width/2;Y[n]=r.top+sr+r.height/2;
    });
    if(home&&items.length>1){
      var spread=Math.max.apply(null,Y)-Math.min.apply(null,Y);
      sx=spread<40?(Math.max.apply(null,X)-Math.min.apply(null,X))/(items.length-1)*.55:140;
    }
  }
  measure();addEventListener('resize',measure);addEventListener('load',measure);

  /* ---- Mezcla ---- */
  if(!(calm&&!home)){
    items.forEach(function(el,n){lv[n]=home?.5:0;tg[n]=0});
    if(home){
      FX.gain=function(i,x,y){
        var g=1,n,dx,dy,vy=y+(window.scrollY||0);
        for(n=0;n<lv.length;n++){
          dx=x-X[n];if(dx>sx*3.5||dx<-sx*3.5)continue;
          dy=vy-Y[n];
          g+=(lv[n]-.5)*2.4*Math.exp(-dx*dx/(2*sx*sx)-dy*dy/(2*SY*SY));
        }
        return g<.25?.25:g;
      };
    }else{
      FX.gain=function(i,x,y){
        var g=1,n,dy,vy=y+(window.scrollY||0);
        for(n=0;n<lv.length;n++){dy=vy-Y[n];if(dy>300||dy<-300)continue;g+=lv[n]*1.7*Math.exp(-dy*dy/(2*80*80))}
        return g;
      };
      items.forEach(function(el,n){
        var up=function(){tg[n]=1},dn=function(){tg[n]=0};
        el.addEventListener('pointerenter',up);el.addEventListener('pointerleave',dn);
        el.addEventListener('focus',function(){if(el.matches(':focus-visible'))up()});el.addEventListener('blur',dn);
      });
    }
  }

  /* un solo tick por fotograma (lo llama bg.js, que se pausa con la pestaña oculta) */
  FX.tick=function(){
    var n;
    if(home){for(n=0;n<chs.length;n++){var v=parseFloat(chs[n].style.getPropertyValue('--lvl'));lv[n]=isNaN(v)?.5:v}}
    else if(!calm){for(n=0;n<lks.length;n++)lv[n]+=(tg[n]-lv[n])*.14}
    /* ---- Oleaje ---- */
    if(!calm){
      var sr=window.scrollY||0;
      for(n=0;n<items.length;n++){
        var d=FX.at(X[n],Y[n]-sr);
        items[n].style.translate='0 '+Math.max(-5,Math.min(5,d*.15)).toFixed(1)+'px';
      }
    }
  };

  /* ---- Brillo ---- */
  var mark=document.querySelector('.hero .mark');
  if(mark){
    var mk=document.createElement('span');mk.className='mk';
    mark.parentNode.insertBefore(mk,mark);mk.appendChild(mark);
    var gl=document.createElement('i');gl.className='glint';gl.setAttribute('aria-hidden','true');mk.appendChild(gl);
    var REST={x:.5,y:.3,rx:0,ry:0},st={x:.5,y:.3,rx:0,ry:0},to={x:.5,y:.3,rx:0,ry:0};
    var raf=0,sw=0,down=false,done=false;
    var paint=function(){
      mk.style.transform='perspective(700px) rotateX('+st.rx.toFixed(2)+'deg) rotateY('+st.ry.toFixed(2)+'deg)';
      mk.style.setProperty('--gx',(st.x*100).toFixed(1)+'%');mk.style.setProperty('--gy',(st.y*100).toFixed(1)+'%');
    };
    paint();
    if(!calm){
      var ease=function(t){return t>=1?1:1-Math.pow(2,-10*t)};
      var loop=function(now){
        raf=0;if(document.hidden)return;
        var busy=false,k,d;
        if(sw){var u=(now-sw)/1500;if(u<1){st.x=-.45+1.7*ease(u);busy=true}else sw=0}
        for(k in st){
          if(k==='x'&&sw)continue;
          d=to[k]-st[k];
          if(Math.abs(d)>(k==='rx'||k==='ry'?.02:.002)){st[k]+=d*.14;busy=true}else st[k]=to[k];
        }
        paint();
        if(busy)raf=requestAnimationFrame(loop);
      };
      var kick=function(){if(!raf)raf=requestAnimationFrame(loop)};
      var aim=function(e){
        var r=mk.getBoundingClientRect(),cl=function(v,a,b){return Math.max(a,Math.min(b,v))};
        to.ry=cl((e.clientX-(r.left+r.width/2))/(innerWidth/2),-1,1)*14;
        to.rx=-cl((e.clientY-(r.top+r.height/2))/(innerHeight/2),-1,1)*10;
        to.x=cl((e.clientX-r.left)/r.width,.05,.95);to.y=cl((e.clientY-r.top)/r.height,.05,.95);
        sw=0;kick();
      };
      var rest=function(){down=false;for(var k in REST)to[k]=REST[k];kick()};
      addEventListener('pointermove',function(e){if(e.pointerType!=='touch'||down)aim(e)},{passive:true});
      document.documentElement.addEventListener('pointerleave',rest);
      mk.addEventListener('pointerdown',function(e){if(e.pointerType==='touch'){down=true;aim(e)}});
      addEventListener('pointerup',function(e){if(e.pointerType==='touch')rest()});
      addEventListener('pointercancel',rest);
      document.addEventListener('visibilitychange',function(){if(!document.hidden)kick()});
      if('IntersectionObserver' in window){
        new IntersectionObserver(function(es,io){
          if(es[0].isIntersecting&&!done){done=true;sw=performance.now();kick();io.disconnect()}
        },{threshold:.6}).observe(mk);
      }
    }
  }
})();
