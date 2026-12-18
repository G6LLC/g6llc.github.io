/* G6 LLC site scripts. No dependencies. All demos are exact or clearly labelled as illustrative. */
(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)};
function css(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()}
/* ---- residue graph: vertices Z/m, directed edges x->h x and x->h(3x+1), h = 2^-1 ---- */
function residueGraph(m){var h=(m+1)/2,E=[];for(var x=0;x<m;x++){E.push([x,(h*x)%m]);E.push([x,(h*(3*x+1))%m]);}return {m:m,h:h,E:E};}
function drawResidue(svg,m,opts){
  opts=opts||{};var g=residueGraph(m),S=500,c=S/2,R=212,ns="http://www.w3.org/2000/svg";
  svg.setAttribute("viewBox","0 0 "+S+" "+S);svg.innerHTML="";
  function P(i){var t=-Math.PI/2+2*Math.PI*i/m;return [c+R*Math.cos(t),c+R*Math.sin(t)]}
  function mk(n,a){var e=document.createElementNS(ns,n);for(var k in a)e.setAttribute(k,a[k]);svg.appendChild(e);return e}
  var seen={};
  g.E.forEach(function(e,i){var a=P(e[0]),b=P(e[1]);if(e[0]===e[1])return;var k=e[0]+"-"+e[1];if(seen[k])return;seen[k]=1;
    var bend=0.18,mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,qx=mx+(c-mx)*(1-bend*0)+0,qy=my+(c-my)*0;
    var dx=c-mx,dy=c-my;qx=mx+dx*0.55;qy=my+dy*0.55;
    var odd=(e[1]===(g.h*e[0])%m)?0:1;
    mk("path",{d:"M"+a[0]+","+a[1]+" Q"+qx+","+qy+" "+b[0]+","+b[1],fill:"none",stroke:odd?(opts.e2||"rgba(225,195,110,.30)"):(opts.e1||"rgba(159,176,207,.28)"),"stroke-width":opts.sw||0.8});});
  var cls=opts.hilite||function(){return null};
  for(var i=0;i<m;i++){var p=P(i),col=cls(i,g)||(i%3===0?(opts.mult||"#e1c36e"):(opts.node||"#9fb0cf"));
    var n=mk("circle",{cx:p[0],cy:p[1],r:m>=81?3.4:(m>=27?5:7.5),fill:col});
    if(opts.onNode){n.style.cursor="pointer";(function(i){n.addEventListener("click",function(){opts.onNode(i)})})(i);}
    if(m<=27){var t=mk("text",{x:c+(R+18)*Math.cos(-Math.PI/2+2*Math.PI*i/m),y:c+(R+18)*Math.sin(-Math.PI/2+2*Math.PI*i/m)+3,"text-anchor":"middle"});t.textContent=i;t.style.fill=opts.lab||"#9fb0cf";t.style.fontSize="9px";}
  }
  return g;
}
window.G6={drawResidue:drawResidue,residueGraph:residueGraph};
var hv=$("#heroVis");if(hv)drawResidue(hv,81,{});

/* ---- Euler 1747 numerical demo ---- */
var ed=$("#eulerDemo");
if(ed){
  var N=20000,spf=new Int32Array(N+1);
  for(var i=2;i<=N;i++)if(!spf[i])for(var j=i;j<=N;j+=i)if(!spf[j])spf[j]=i;
  function good(a){if(a<1)return false;while(a>1){var p=spf[a];if(p%4!==1)return false;while(a%p===0)a=a/p;}return true}
  function reps(n){var r=[];for(var a=1;a<=n/2;a++)if(good(a)&&good(n-a))r.push([a,n-a]);return r}
  var inp=$("#eN"),out=$("#ePairs"),msg=$("#eMsg");
  function run(){var n=parseInt(inp.value,10);
    if(!(n>=2&&n<=N)){msg.textContent="Enter an integer from 2 to "+N+".";out.innerHTML="";return}
    if(n%4!==2){msg.innerHTML="n = "+n+" is not 2 mod 4, so the statement does not apply. Try "+(n-(n%4)+2)+".";out.innerHTML="";return}
    var r=reps(n);msg.innerHTML="<b>"+r.length+"</b> decomposition"+(r.length===1?"":"s")+" n = a + b with a, b in the good set (every prime factor is 1 mod 4; 1 counts).";
    out.innerHTML=r.slice(0,60).map(function(p){return "<span>"+p[0]+" + "+p[1]+"</span>"}).join("")+(r.length>60?"<span>... "+(r.length-60)+" more</span>":"");}
  $("#eGo").addEventListener("click",run);inp.addEventListener("keydown",function(e){if(e.key==="Enter")run()});
  /* scan chart: number of decompositions for every n = 2 mod 4 up to M */
  var cv=$("#eChart"),ctx=cv.getContext("2d"),M=6000,pts=[],mn=1e9,mnN=0;
  for(var n=2;n<=M;n+=4){var c=0;for(var a=1;a<=n/2;a++)if(good(a)&&good(n-a))c++;pts.push([n,c]);if(c<mn){mn=c;mnN=n}}
  function chart(){var dpr=window.devicePixelRatio||1,w=cv.clientWidth,h=260;cv.width=w*dpr;cv.height=h*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
    ctx.clearRect(0,0,w,h);var mx=0;pts.forEach(function(p){if(p[1]>mx)mx=p[1]});
    ctx.strokeStyle="#dcd8cc";ctx.lineWidth=1;for(var k=0;k<=4;k++){var y=20+(h-50)*k/4;ctx.beginPath();ctx.moveTo(40,y);ctx.lineTo(w-8,y);ctx.stroke();}
    ctx.fillStyle="#586074";ctx.font="10px IBM Plex Mono,monospace";for(k=0;k<=4;k++){ctx.fillText(Math.round(mx*(1-k/4)),4,24+(h-50)*k/4)}
    ctx.fillText("n = 2 (mod 4), 2 to "+M,40,h-6);
    ctx.fillStyle="#1f7a78";pts.forEach(function(p){var x=40+(w-48)*p[0]/M,y=h-30-(h-50)*p[1]/mx;ctx.fillRect(x,y,2,2)});
    ctx.fillStyle="#b8923a";var x=40+(w-48)*mnN/M,y=h-30-(h-50)*mn/mx;ctx.beginPath();ctx.arc(x,y,4,0,7);ctx.fill();
    $("#eMin").innerHTML="Smallest count over this range: <b>"+mn+"</b> (first at n = "+mnN+"). Every n tested has at least one decomposition. This is a finite numerical scan, not a proof.";}
  chart();window.addEventListener("resize",chart);run();
}

/* ---- Residue graph explorer (Collatz / nodal page) ---- */
var rx=$("#resExplorer");
if(rx){
  var sel=$("#rxM"),svg=$("#rxSvg"),info=$("#rxInfo"),mode=$("#rxMode");
  function redraw(){var m=+sel.value,mo=mode.value;
    var g=drawResidue(svg,m,{mult:"#e1c36e",node:"#6f86ad",lab:"#3a4358",e1:"rgba(70,90,130,.28)",e2:"rgba(184,146,58,.35)",sw:.9,
      hilite:function(i,g){if(mo==="cls"&&i%9===5)return "#1f7a78";if(mo==="tgt"){var t=(g.h*(3*0+1))%m;return null}return null}});
    var mult=Math.ceil(m/3),cls=m>=9?m/9:1;
    info.innerHTML="Modulus <b>"+m+"</b>, h = 2<sup>-1</sup> = <b>"+g.h+"</b>. Gold: the "+mult+" multiples of 3, where the survival-bias field u vanishes. "+(m>=9?"Teal (mode on): the "+cls+" residues y = "+(g.h%9)+" mod 9, the class an eigenfunction would be forced to vanish on.":"")+" "+g.E.length+" directed edges.";}
  sel.addEventListener("change",redraw);mode.addEventListener("change",redraw);redraw();
}

/* ---- Heat flow on the symmetrised residue graph (illustrative; arbitrary initial field) ---- */
var hd=$("#heatDemo");
if(hd){
  var hm=$("#hM"),hc=$("#hCanvas"),hx=hc.getContext("2d"),hs=$("#hSvg"),hinfo=$("#hInfo"),hp=$("#hPlay"),hr=$("#hReset"),ht=$("#hT");
  var m,g,deg,W,u,u0,t,hist,run=false,flips;
  function build(){m=+hm.value;g=residueGraph(m);W=[];for(var i=0;i<m;i++)W.push(new Float64Array(m));
    g.E.forEach(function(e){W[e[0]][e[1]]+=.5;W[e[1]][e[0]]+=.5});deg=W.map(function(r){var s=0;for(var j=0;j<m;j++)s+=r[j];return s});
    seed(false)}
  function seed(keep){if(!keep){u=new Float64Array(m);var s=12345;for(var i=0;i<m;i++){s=(s*1103515245+12345)&0x7fffffff;u[i]=(s/0x7fffffff)-.5}
      var mean=0;for(i=0;i<m;i++)mean+=u[i];mean/=m;for(i=0;i<m;i++)u[i]-=mean}
    u0=Float64Array.from(u);t=0;hist=[];flips=new Int32Array(m);paint()}
  function step(dt){var v=new Float64Array(m);for(var i=0;i<m;i++){var s=-deg[i]*u[i];for(var j=0;j<m;j++)s+=W[i][j]*u[j];v[i]=u[i]+dt*s}
    for(i=0;i<m;i++){if((v[i]>0)!==(u[i]>0))flips[i]++}u=v;t+=dt;
    if(Math.round(t/dt)%4===0)hist.push(Float64Array.from(u))}
  function paint(){
    drawResidue(hs,m,{hilite:function(i){var a=u[i],mx=0;for(var k=0;k<m;k++)mx=Math.max(mx,Math.abs(u[k]));var s=mx?a/mx:0;return s>=0?"rgb("+Math.round(240-150*s)+","+Math.round(240-60*s)+","+Math.round(240-20*s)+")":"rgb("+Math.round(240+0*s)+","+Math.round(240+120*s)+","+Math.round(240+170*s)+")"},node:"#aaa",sw:.5,e1:"rgba(120,130,150,.18)",e2:"rgba(120,130,150,.18)"});
    var dpr=window.devicePixelRatio||1,w=hc.clientWidth,h=180;hc.width=w*dpr;hc.height=h*dpr;hx.setTransform(dpr,0,0,dpr,0,0);hx.clearRect(0,0,w,h);
    var mx=0;hist.forEach(function(r){r.forEach(function(v){mx=Math.max(mx,Math.abs(v))})});mx=Math.max(mx,.5);
    hx.strokeStyle="#dcd8cc";hx.beginPath();hx.moveTo(0,h/2);hx.lineTo(w,h/2);hx.stroke();
    for(var i=0;i<m;i++){hx.strokeStyle=i%3===0?"rgba(184,146,58,.9)":"rgba(31,122,120,.35)";hx.lineWidth=i%3===0?1.6:1;hx.beginPath();
      for(var k=0;k<hist.length;k++){var x=w*k/Math.max(hist.length-1,1)*Math.min(1,hist.length/400),y=h/2-(h/2-8)*hist[k][i]/mx;k?hx.lineTo(x,y):hx.moveTo(x,y)}hx.stroke()}
    var e=0,f=0,tot=0;for(i=0;i<m;i++){e+=u[i]*u[i];if(flips[i]>0)f++;tot+=flips[i]}
    var e0=0;for(i=0;i<m;i++)e0+=u0[i]*u0[i];
    hinfo.innerHTML="t = <b>"+t.toFixed(1)+"</b> &nbsp; energy ||u||&sup2; / initial = <b>"+(e/e0).toFixed(4)+"</b> &nbsp; vertices that changed sign: <b>"+f+"</b> of "+m+" (total sign changes "+tot+")";}
  function loop(){if(!run)return;for(var k=0;k<4;k++)step(.02);if(t>=60){run=false;hp.textContent="Play"}paint();if(run)requestAnimationFrame(loop)}
  hp.addEventListener("click",function(){run=!run;hp.textContent=run?"Pause":"Play";if(run)loop()});
  hr.addEventListener("click",function(){run=false;hp.textContent="Play";seed(false)});
  hm.addEventListener("change",function(){run=false;hp.textContent="Play";build()});build();
}

/* ---- Euler dependency map (families of the 88-module build order plus final theorem) ---- */
var dm=$("#depMap");
if(dm){
  var order="HurwitzSplit Lattice4 Theta1 HurwitzTheta HurwitzScale HurwitzShift HurwitzDisc HurwitzCosets HurwitzCard HurwitzVecS HurwitzVecS2 HurwitzL7b EulerP2G EulerP2H StageA4o EulerP2 EulerP2Ext EulerP2F HurwitzPrimary HurwitzTwo HurwitzIso HurwitzIso2 HurwitzIso3 HurwitzL5a HurwitzL5b EulerP2I EulerP2J HurwitzL5c HurwitzDual HurwitzT HurwitzVecT HurwitzL5d Cocycle HurwitzL5e HurwitzL5f HurwitzHolo EDd1 EDd8 EDd9 EulerP2K HurwitzL6a HurwitzL6b HurwitzL7e HurwitzL7c HurwitzL7d HurwitzL7f HurwitzL8a HurwitzL8b HurwitzL8d HurwitzL8e HurwitzL8g Stage83cut EDc0 EDcDefs EDc4 EDa1 EDa6 EDa7 EDa8 EDa9 EDb1 EDb2 EDb3 EDb4 EDb5 EDb6 EDb7 EDb8 EDcertDefs EDcertCore EDcertC1 EDcertD0 EDcertD1 EDcertD2 EDcertD3 EDcertD4 EDcertD5 EDcertD6 EDcertD7 EDcertD8 EDcertD9 EDcertD10 EDcertD11 EDcertD12 EDcertD13 EDcert EDb9k EDd6".split(" ");
  var fam=[["Hurwitz lattice and quaternion algebra",/^(Hurwitz|Lattice4|Theta1|Cocycle)/,"#6f86ad"],["Euler P2 stages",/^(EulerP2|StageA4o|Stage83cut)/,"#1f7a78"],["Spectral and transport (EDa, EDb, EDc, EDd)",/^ED[abcd]\d|^EDcDefs|^EDb9k/,"#b8923a"],["Finite-range certificate chain (EDcert)",/^EDcert|^EDcert$/,"#8b2f2f"]];
  var cnt=fam.map(function(f){return order.filter(function(n){return f[1].test(n)}).length});
  var rest=order.length-cnt.reduce(function(a,b){return a+b},0);
  var W=560,H=400,s='<svg class="fig" viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Module families in the Euler Lean build order">';
  var x0=20,cols=[];var tot=order.length,y=20;
  fam.forEach(function(f,i){var h=Math.max(30,230*cnt[i]/tot*1.3);cols.push([f,cnt[i],y,h]);y+=h+10});
  cols.forEach(function(c,i){s+='<rect x="'+x0+'" y="'+c[2]+'" width="150" height="'+c[3]+'" rx="6" fill="'+c[0][2]+'" opacity=".9"/><text x="'+(x0+10)+'" y="'+(c[2]+c[3]/2+4)+'" style="fill:#fff;font-size:12px">'+c[1]+' modules</text>';
    s+='<text x="'+(x0+170)+'" y="'+(c[2]+c[3]/2+4)+'" style="font-size:12px;fill:#2a3246;font-family:Inter,sans-serif">'+c[0][0]+'</text>';
    if(i<cols.length-1){var yy=c[2]+c[3];s+='<path d="M'+(x0+75)+','+yy+' v10" stroke="#586074" marker-end="url(#ar)"/>'}});
  s+='<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#586074"/></marker></defs>';
  s+='<text x="20" y="'+(H-8)+'" style="font-size:11px">'+order.length+' listed in build-order.txt, plus the final F8Final module (CI run record: 89). Families by module-name prefix.</text></svg>';
  dm.innerHTML=s;var fn=$("#depCounts");if(fn)fn.textContent=order.length;
}
})();
