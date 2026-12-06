/* Swing Trade Setup Explorer · Method / Quality / Approach (schematic model, no market data) */
(function(){
const D=window.SETUPS, NS="http://www.w3.org/2000/svg", $=s=>document.querySelector(s);
const MN={elliott:"Elliott Wave",wyckoff:"Wyckoff",volume:"Volume",structure:"Price Structure",fusion:"Fusion · Ideal Case"};
const QN={vh:"Very High",h:"High",m:"Medium",l:"Low"}, QORD=["vh","h","m","l"];
const st={s:window.DEFAULT_SETUP||0,m:"elliott",q:null,a:"aggr",k:null,playing:false};
const W=1000,H=560,PL=16,PR=215,PT=22,VOLH=62,PB=20;
const SU=()=>D[st.s], ME=()=>SU().methods[st.m];
const curQ=()=>st.q||"vh";

function noise(i,a){return a*(Math.sin(i*12.9898)*0.5+Math.sin(i*4.1+1.3)*0.35+Math.sin(i*1.7)*0.15)}
function series(path){const out=[];for(let s=1;s<path.length;s++){const[x0,y0]=path[s-1],[x1,y1,v]=path[s];
  for(let x=x0+(s===1?0:1);x<=x1;x++){const t=(x-x0)/(x1-x0||1),an=(x===x0||x===x1);out.push({x,c:y0+(y1-y0)*t+(an?0:noise(x,.32)),v:(v||1)*(0.85+0.3*Math.abs(Math.sin(x*2.3)))})}}
  if(path[0][0]===0&&out[0].x!==0)out.unshift({x:0,c:path[0][1],v:path[0][2]});return out}
function pathP(path,x){const p=path.find(q=>q[0]===x);return p?p[1]:null}
function R(spec,path){if(spec==null)return null;if(typeof spec==="number")return spec;const b=pathP(path,spec.at);
  if(spec.ext){return b+spec.ext[1]*(spec.ext[0]-b)}return b+(spec.off||0)}
function lineAt(l,x){return l[1]+(l[3]-l[1])*(x-l[0])/(l[2]-l[0])}
function findEntry(spec,S,path){
  if(spec.mode==="at"){const s=S.find(q=>q.x===spec.x);return s?{x:s.x,p:s.c,i:S.indexOf(s)}:null}
  for(let i=0;i<S.length;i++){const s=S[i];if(s.x<spec.after)continue;
    if(spec.mode==="limit"){const p=R(spec.p,path);if(s.c<=p)return{x:s.x,p,i}}
    else{const lv=spec.line?lineAt(spec.line,s.x):R(spec.p,path);if(s.c>lv)return{x:s.x,p:s.c,i,lv}}}
  return null}
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function tx(p,x,y,s,o){o=o||{};const e=el("text",{x,y,"text-anchor":o.a||"start",class:o.c||"m",fill:o.f||"#8A8D93"},p);if(o.fs)e.setAttribute("font-size",o.fs);if(o.w)e.setAttribute("font-weight",o.w);e.textContent=s;return e}
const esc=s=>String(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));

function draw(){
  const su=SU(),me=ME(),q=curQ(),path=su.paths[q],S=series(path),N=S.length,K=st.k===null?N-1:Math.min(st.k,N-1);
  const ap=me[st.a],rng=su.range,svg=$("#chart");svg.innerHTML="";
  el("defs",{},svg).innerHTML='<radialGradient id="g"><stop offset="0" stop-color="#F28C38" stop-opacity=".5"/><stop offset="1" stop-color="#F28C38" stop-opacity="0"/></radialGradient><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#8A8D93" stroke-opacity=".2" stroke-width="2"/></pattern><linearGradient id="tg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#F2F2F2" stop-opacity=".02"/><stop offset="1" stop-color="#F2F2F2" stop-opacity=".09"/></linearGradient>';
  const x0=S[0].x,x1=S[N-1].x+3,cb=H-PB-VOLH-40;
  const X=x=>PL+(x-x0)/(x1-x0)*(W-PL-PR),Y=p=>PT+(rng[1]-p)/(rng[1]-rng[0])*(cb-PT),RX=W-PR;
  const gut=[];const G=(p,t,f,o)=>gut.push(Object.assign({y:Y(p),t,f},o||{}));
  for(let i=0;i<=5;i++){const y=PT+i*(cb-PT)/5;el("line",{x1:PL,x2:RX,y1:y,y2:y,stroke:"#2E3034"},svg)}
  const en=findEntry(ap.spec,S,path),enOK=en&&en.i<=K;
  const lowAggr=q==="l"&&st.a==="aggr";
  // invalidation hatch
  const ip=R(me.inval.p,path),iy=Y(ip);el("rect",{x:PL,y:iy,width:RX-PL,height:Math.max(0,cb-iy),fill:"url(#hatch)"},svg);
  el("line",{x1:PL,x2:RX,y1:iy,y2:iy,stroke:"#8A8D93","stroke-dasharray":"2 5","stroke-width":1.2},svg);G(ip,me.inval.l,"#8A8D93");
  // zone
  const zy1=Y(me.zone[1]),zy0=Y(me.zone[0]);
  el("rect",{x:PL,y:zy1,width:RX-PL,height:Math.max(2,zy0-zy1),fill:"#F28C38","fill-opacity":st.a==="aggr"?.17:.07,stroke:"#F28C38","stroke-opacity":st.a==="aggr"?.55:.25,"stroke-dasharray":"4 4",rx:4},svg);
  gut.push({y:(zy0+zy1)/2,t:me.zoneLabel,f:"#F28C38",pill:st.a==="aggr"});
  // fib
  (me.fib||[]).forEach(f=>{const y=Y(f[0]);el("line",{x1:X(me.fibX||x0),x2:RX,y1:y,y2:y,stroke:"#7FB2D0","stroke-opacity":.35},svg);tx(svg,RX-4,y-4,f[1],{a:"end",f:"#7FB2D0",fs:10.5})});
  // hlines
  (me.hlines||[]).forEach(h=>{const p=R(h[0],path),y=Y(p);el("line",{x1:X(h[1]),x2:X(Math.min(h[2],x1)),y1:y,y2:y,stroke:"#7FB2D0","stroke-opacity":.6,"stroke-dasharray":"7 4"},svg);(h[4]==="end"?tx(svg,X(Math.min(h[2],x1))-4,y-6,h[3],{a:"end",f:"#7FB2D0",fs:10}):tx(svg,X(h[1])+4,y-6,h[3],{f:"#7FB2D0",fs:10}))});
  (me.lines||[]).forEach(l=>{el("line",{x1:X(l[0]),y1:Y(l[1]),x2:X(l[2]),y2:Y(l[3]),stroke:"#7FB2D0","stroke-opacity":.7},svg)});
  // phases
  (me.phases||[]).forEach(p=>{const a=X(p[0]),b=X(Math.min(p[1],x1));el("line",{x1:a,x2:b,y1:cb+8,y2:cb+8,stroke:"#7FB2D0","stroke-opacity":.5},svg);el("line",{x1:a,x2:a,y1:cb+4,y2:cb+12,stroke:"#7FB2D0","stroke-opacity":.5},svg);tx(svg,(a+b)/2,cb+20,"PHASE "+p[2],{a:"middle",f:"#7FB2D0",fs:10})});
  // targets + stop
  const tps=me.targets.map(t=>({p:R(t.p,path),l:t.l}));
  tps.forEach(t=>{const y=Y(t.p);el("line",{x1:PL,x2:RX,y1:y,y2:y,stroke:"#E6E6E6","stroke-opacity":.45},svg);G(t.p,t.l,"#E6E6E6")});
  const sp=R(ap.stop.p,path);
  if(Math.abs(sp-ip)>.3){const sy=Y(sp);el("line",{x1:PL,x2:RX,y1:sy,y2:sy,stroke:"#8A8D93","stroke-opacity":.7,"stroke-dasharray":"6 4"},svg);G(sp,ap.stop.l,"#8A8D93")}
  // trigger / limit line
  if(st.a==="cons"){const sp2=ap.spec;if(sp2.line){const l=sp2.line;const xe=Math.min(x1,l[2]+8);el("line",{x1:X(l[0]),y1:Y(l[1]),x2:X(xe),y2:Y(lineAt(l,xe)),stroke:"#F28C38","stroke-opacity":.85,"stroke-dasharray":"5 5","stroke-width":1.4},svg);tx(svg,X(l[0])+4,Y(l[1])-8,"TRIGGER LINE",{f:"#F28C38",fs:10})}
    else{const p=R(sp2.p,path),y=Y(p);el("line",{x1:X(sp2.after-6),x2:RX,y1:y,y2:y,stroke:"#F28C38","stroke-opacity":.85,"stroke-dasharray":"5 5","stroke-width":1.4},svg);G(p,"TRIGGER · DAILY CLOSE","#F28C38")}}
  else if(ap.spec.mode==="limit"){const p=R(ap.spec.p,path),y=Y(p);el("line",{x1:X(ap.spec.after-4),x2:RX,y1:y,y2:y,stroke:"#F28C38","stroke-opacity":.85,"stroke-dasharray":"2 3","stroke-width":1.4},svg)}
  // long box
  if(enOK){const ex=X(en.x),ey=Y(en.p),ty=Y(tps[0].p),sy=Y(sp);
    el("rect",{x:ex,y:Math.min(ty,ey),width:RX-ex,height:Math.abs(ey-ty),fill:"url(#tg)",stroke:"#F2F2F2","stroke-opacity":.12},svg);
    el("rect",{x:ex,y:ey,width:RX-ex,height:Math.max(0,sy-ey),fill:"url(#hatch)",stroke:"#8A8D93","stroke-opacity":.25},svg)}
  // volume
  const vb=H-PB,vmax=Math.max(...S.map(s=>s.v)),bw=Math.max(2,(RX-PL)/(x1-x0)*.62),volX=new Set((me.vol||[]).map(v=>v[0]));
  S.forEach((s,i)=>{if(i>K)return;const h=s.v/vmax*VOLH,isE=enOK&&i===en.i,isV=volX.has(s.x);
    el("rect",{x:X(s.x)-bw/2,y:vb-h,width:bw,height:h,fill:isE?"#F28C38":isV?"#7FB2D0":"#FFFFFF","fill-opacity":isE?.85:isV?.8:.15,rx:1},svg)});
  tx(svg,PL,vb-VOLH-6,"VOLUME",{fs:10});
  let lastVX=-999,lift=0;(me.vol||[]).forEach(v=>{const s=S.find(q=>q.x===v[0]);if(!s||S.indexOf(s)>K)return;const h=s.v/vmax*VOLH,xx=X(s.x);lift=(xx-lastVX<90&&!lift)?13:0;lastVX=xx;tx(svg,xx,vb-h-6-lift,v[1],{a:"middle",f:"#7FB2D0",fs:10})});
  // price
  let d="";S.forEach((s,i)=>{if(i>K)return;d+=(i?"L":"M")+X(s.x).toFixed(1)+" "+Y(s.c).toFixed(1)});
  el("path",{d,fill:"none",stroke:"#E6E6E6","stroke-width":2,"stroke-linejoin":"round","stroke-linecap":"round"},svg);
  // labels
  (me.labels||[]).forEach(w=>{const s=S.find(q=>q.x===w[0]);if(!s||S.indexOf(s)>K)return;const up=w[2]==="u",big=/^([0-5a-cA-C]|i{1,3}|iv|v)( ·|$)|^\d/.test(w[1]);
    tx(svg,X(s.x),Y(s.c)+(up?-12:21),w[1],{a:"middle",c:big?"s":"m",f:big?"#F2F2F2":"#7FB2D0",fs:big?14:10.5})});
  // entry marker
  if(enOK){const cx=X(en.x),cy=Y(en.p);el("circle",{cx,cy,r:30,fill:"url(#g)"},svg);
    const ring=el("circle",{cx,cy,r:6,fill:"none",stroke:"#F28C38","stroke-width":1.5},svg);ring.style.animation="pulse 2.4s ease-out infinite";
    el("circle",{cx,cy,r:6,fill:lowAggr?"none":"#F28C38",stroke:"#F28C38","stroke-width":1.5},svg);
    el("line",{x1:cx,x2:RX,y1:cy,y2:cy,stroke:"#F28C38","stroke-opacity":.9,"stroke-dasharray":"3 4"},svg);G(en.p,st.a==="aggr"?"BUY LIMIT":"ENTRY · CONFIRMED","#F28C38",{pill:true,solid:!lowAggr})}
  // gutter layout
  gut.sort((a,b)=>a.y-b.y);for(let i=1;i<gut.length;i++){if(gut[i].y-gut[i-1].y<17)gut[i].y=gut[i-1].y+17}
  gut.forEach(g=>{const y=g.y;if(g.pill){const w=g.t.length*7+20;el("rect",{x:RX+8,y:y-10,width:w,height:20,rx:10,fill:g.solid?g.f:"rgba(242,140,56,.12)",stroke:g.f,"stroke-opacity":.6},svg);tx(svg,RX+18,y+4,g.t,{f:g.solid?"#222326":g.f,w:700,fs:10.5})}
    else tx(svg,RX+10,y+4,g.t,{f:g.f,fs:10.5})});
  if(lowAggr)tx(svg,PL+8,PT+16,"LOW QUALITY · AGGRESSIVE NOT RECOMMENDED",{f:"#F28C38",fs:11});
  if(!en)tx(svg,PL+8,PT+16,st.a==="aggr"?"LIMIT NOT FILLED":"NO CONFIRMATION YET",{f:"#8A8D93",fs:11});
  panel(en,q,path);
}
function grade(arr){const n=arr.reduce((a,b)=>a+b,0);return n>=4?"vh":n===3?"h":n===2?"m":"l"}
function panel(en,q,path){
  const su=SU(),me=ME(),ap=me[st.a];
  $("#rank").textContent="Setup "+su.no+" · "+su.short;$("#title").textContent=su.title;$("#sit").textContent=su.situation;
  $("#config").innerHTML='<span class="dot"></span>'+esc(MN[st.m])+' · '+QN[q]+' · '+(st.a==="aggr"?"Aggressive":"Conservative");
  $("#weekly").textContent="Weekly Filter · "+su.weekly;
  $("#ideal").textContent=me.ideal;
  const states=me.q[q],miss=me.factors.filter((f,i)=>!states[i]);
  const why=q==="vh"?"Alle Kriterien erfüllt.":q==="h"?"Fehlt: "+miss.join(", ")+".":q==="m"?"Fehlt: "+miss.join(", ")+".":"Nur "+(4-miss.length)+" von 4 Kriterien. Aggressive nicht empfohlen, nur Conservative.";
  $("#qhead").innerHTML='<span class="qb q-'+q+'">'+QN[q]+'</span><span class="qn">'+(4-miss.length)+' / 4 Kriterien</span>'+(su.rating[st.m]===q?'<span class="mp">= Method Rating</span>':'');
  $("#qwhy").textContent=why;
  $("#qlist").innerHTML=me.factors.map((f,i)=>'<div class="cond '+(states[i]?"on":"")+'"><span class="box"></span><span>'+esc(f)+'</span></div>').join("");
  const A=st.a==="aggr";
  $("#aphead").textContent=A?"Aggressive Approach · Limit in Buy Zone":"Conservative Approach · Entry nach Confirmation";
  $("#apbody").innerHTML=A?row("Buy Zone",me.zoneLabel.replace("BUY ZONE · ",""))+row("Limit",ap.entry)+row("Bereits erfüllt",ap.ready)+row("Nicht abgewartet",ap.skip)+row("Stop Loss",ap.stop.l.replace("STOP · ",""))
     :row("Level",ap.level)+row("Daily Close",ap.close)+row("Entry",ap.entry)+row("Stop Loss",ap.stop.l.replace("STOP · ",""));
  $("#inv").innerHTML='<b>'+esc(me.inval.text)+'</b> '+esc(me.inval.rule);
  $("#tgt").textContent=me.target;
  $("#rev").innerHTML=me.reversal.map((r,i)=>'<li><span class="n">'+(i+1)+'</span>'+esc(r)+'</li>').join("");
  $("#alt").style.display=me.alt?"block":"none";if(me.alt)$("#alt").textContent=me.alt;
  $("#fusionnote").style.display=st.m==="fusion"?"block":"none";
  // matrix
  $("#matrix").innerHTML=["elliott","wyckoff","volume","structure"].map(m=>{const g=su.rating[m];return '<button class="mrow'+(st.m===m?" act":"")+'" data-m="'+m+'"><span class="mt"><span>'+MN[m]+'</span><span class="qb q-'+g+'">'+QN[g]+'</span></span><span class="mw">'+esc(su.ratingWhy[m])+'</span></button>'}).join("");
  // pressed states
  document.querySelectorAll("[data-g]").forEach(b=>{const g=b.dataset.g,v=b.dataset.v;b.setAttribute("aria-pressed",String((g==="m"&&v===st.m)||(g==="q"&&v===q)||(g==="a"&&v===st.a)||(g==="s"&&+v===st.s)))});
  document.querySelectorAll('[data-g="q"]').forEach(b=>b.classList.toggle("mp",su.rating[st.m]===b.dataset.v));
}
const row=(k,v)=>'<div class="kv"><div class="k">'+esc(k)+'</div><div class="v">'+esc(v)+'</div></div>';
function play(){if(st.playing)return;st.playing=true;const S=series(SU().paths[curQ()]);let k=Math.floor(S.length*.3);const step=()=>{st.k=k;draw();k++;if(k<S.length&&st.playing)setTimeout(()=>requestAnimationFrame(step),45);else{st.playing=false;st.k=null;draw()}};step()}
document.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;st.playing=false;st.k=null;
  if(b.dataset.g==="s"){st.s=+b.dataset.v;st.q=null}
  else if(b.dataset.g==="m"||b.dataset.m){st.m=b.dataset.v||b.dataset.m;st.q=null}
  else if(b.dataset.g==="q"){st.q=b.dataset.v}
  else if(b.dataset.g==="a"){st.a=b.dataset.v}
  else if(b.id==="play"){play();return}
  draw()});
window.__st=st;window.__draw=draw;
draw();
})();
