// Shared 2D cat: same pose maths for every flat style. drawCat(g,t,cut,M)
const q=new URLSearchParams(location.search),W=+q.get('w')||634,H=+q.get('h')||380,D=2,T=Math.PI*2,U=Math.min(H/3.95,W/3.5);let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
const sm=x=>(x=Math.max(0,Math.min(1,x)),x*x*(3-2*x)),rnd=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const REV=t=>t<2?2:t<2.55?1.1*(1-sm((t-2)/.5)):t<3.95?1.1*sm((t-2.55)/1.3):2;
const TOP=-(H>W?H*.62:H*.9)/U,HW=W/U/2;
function place(g,s=D){g.setTransform(s,0,0,s,0,0);g.translate(W/2,-TOP*U);g.scale(U,U)}
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
function blob(pts){const p=new Path2D(),n=pts.length,m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];let s=m(pts[n-1],pts[0]);p.moveTo(...s);for(let i=0;i<n;i++)p.quadraticCurveTo(...pts[i],...m(pts[i],pts[(i+1)%n]));p.closePath();return p}
const poly=a=>{const p=new Path2D();a.forEach((v,i)=>i?p.lineTo(...v):p.moveTo(...v));p.closePath();return p};
function circ(x,y,r,ry=r,n=26,j=.012){const a=[];const s0=sd;sd=Math.abs(Math.round((x*91+y*57+r*131)*1000))%99991+3;for(let i=0;i<n;i++){const t=i/n*T,k=1+(R()-.5)*j*2;a.push([x+Math.cos(t)*r*k,y+Math.sin(t)*ry*k])}sd=s0;return poly(a)}
function star(x,y,r,rot){const a=[];for(let i=0;i<10;i++){const t=rot-T/4+i/10*T,k=i%2?r*.45:r;a.push([x+Math.cos(t)*k,y+Math.sin(t)*k])}return poly(a)}
function tail(sw,sw2){const p0=[.5,-.28],p1=[1.45,-.05],p2=[1.0+.25*sw,-1.05],p3=[1.62+.36*sw2,-1.72+.1*Math.abs(sw2)],L=[],Rr=[];for(let i=0;i<=30;i++){const t=i/30,b=(a,b,c,d)=>(1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d,d=(a,b,c,d)=>3*(1-t)**2*(b-a)+6*(1-t)*t*(c-b)+3*t*t*(d-c);const x=b(p0[0],p1[0],p2[0],p3[0]),y=b(p0[1],p1[1],p2[1],p3[1]),dx=d(p0[0],p1[0],p2[0],p3[0]),dy=d(p0[1],p1[1],p2[1],p3[1]),l=Math.hypot(dx,dy),r=.19-.05*t;L.push([x-dy/l*r,y+dx/l*r]);Rr.push([x+dy/l*r,y-dx/l*r])}
 const e=L[30],f=Rr[30],mx=(e[0]+f[0])/2,my=(e[1]+f[1])/2;return{all:poly([...L,[mx+(mx-(L[27][0]+Rr[27][0])/2)*.8,my+(my-(L[27][1]+Rr[27][1])/2)*.8],...Rr.reverse()]),L,Rr}}
function drawCat(g,t,cut,M=()=>1){const a=t/4*T,sw=Math.sin(a),sw2=Math.sin(a-1);
 const O='#f07b2a',O2='#d95a14',C='#fff0d6';g.save();g.translate(.5,-.1);g.scale(M(.5),M(.5));g.translate(-.5,.1);const tl=tail(sw,sw2);cut(tl.all,O,1.1);[[7,10],[13,16],[19,22]].forEach(([i,j])=>{const Rr=tl.Rr.slice().reverse();cut(poly([tl.L[i],tl.L[j],Rr[j],Rr[i]]),O2,.3)});
 {const Rr=tl.Rr.slice().reverse(),p=new Path2D();const e=tl.L[30],f=Rr[30];p.addPath(circ((e[0]+f[0])/2,(e[1]+f[1])/2,.18));cut(p,C,.5)}g.restore();
 const br=1+.012*Math.sin(2*a);g.save();g.scale(1,br*M(.1));
 cut(blob([[-.55,-1.75],[.55,-1.75],[.82,-.95],[1.02,-.35],[.8,.1],[-.8,.1],[-1.02,-.35],[-.82,-.95]]),O,1.3);
 for(const s of[-1,1])for(const y of[-1.15,-.85,-.55])cut(poly([[s*(.98-(-y)*.2),y-.07],[s*.5,y+.02],[s*(1-(-y)*.2),y+.07]]),O2,.3);
 cut(blob([[-.34,-1.5],[.34,-1.5],[.5,-.8],[.36,-.05],[-.36,-.05],[-.5,-.8]]),C,.6);
 g.save();g.scale(1,Math.min(1.1,M(.3)));for(const s of[-1,1]){cut(blob([[s*.1,-.95],[s*.44,-.95],[s*.46,-.1],[s*.42,.1],[s*.1,.1],[s*.08,-.1]]),O,.7);cut(circ(s*.29,-.02,.25,.15),C,.6);cut(circ(s*.76,-.0,.25,.14),C,.6)}g.restore();g.restore();
 // head
 g.save();g.translate(0,-1.78*br*Math.min(1.05,M(.1)));g.rotate(.09*sw);g.scale(1,M(.45));const tw=.16*Math.max(0,Math.sin(3*a))*(t>1&&t<2?1:0);
 for(const s of[-1,1]){g.save();g.translate(s*.6,-.72);g.rotate(s*(.12+(s>0?tw:0)));g.scale(1,M(.75));cut(poly([[-.36,.22],[s*.16,-.6],[.36,.22]]),O,1.1);cut(poly([[-.2,.16],[s*.12,-.36],[.2,.16]]),'#ff9fa0',.5);g.restore()}
 cut(blob([[-.55,-1.02],[.55,-1.02],[1.05,-.6],[1.0,-.02],[.5,.32],[-.5,.32],[-1.0,-.02],[-1.05,-.6]]),O,1.4);
 [[-.24,.3],[0,.42],[.24,.3]].forEach(([x,l])=>cut(poly([[x-.075,-1.02+Math.abs(x)*.12],[x*.8,-.98+l],[x+.075,-1.02+Math.abs(x)*.12]]),O2,.35));
 for(const s of[-1,1])for(const y of[-.32,-.12])cut(poly([[s*.99,y-.06],[s*.68,y],[s*.98,y+.07]]),O2,.3);
 cut(blob([[-.3,-.3],[0,-.2],[.3,-.3],[.5,0],[.28,.26],[0,.2],[-.28,.26],[-.5,0]]),C,.6);
 const bl=Math.max(0,1-Math.abs(t-.5)/.17,1-Math.abs(t-1.7)/.17),lk=.06*Math.sin(a+.5);
 for(const s of[-1,1]){const h=.235*(1-.88*bl)*Math.min(1,M(.95));cut(circ(s*.42,-.42,.2,h),'#fffaf0',.5);cut(circ(s*.42+lk,-.42,.135,h*.78),'#1b1440',.3);if(bl<.5)cut(circ(s*.42+lk-.045,-.5,.045),'#ffffff',.1)}
 cut(poly([[-.12,-.2],[.12,-.2],[0,-.06]]),'#ff6f79',.6);g.strokeStyle='#8a3a1a';g.lineWidth=.028;g.lineCap='round';g.beginPath();g.moveTo(0,-.06);g.lineTo(0,.02);g.quadraticCurveTo(-.08,.12,-.18,.05);g.moveTo(0,.02);g.quadraticCurveTo(.08,.12,.18,.05);g.stroke();
 for(const s of[-1,1])for(const k of[-1,0,1])cut(poly([[s*.44,-.04+k*.07],[s*1.28,-.1+k*.19+.02*Math.sin(a+k)],[s*.44,-.015+k*.07]]),'#ffffff',.35);g.restore();
}
