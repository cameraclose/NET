const fs=require('fs');
const html=fs.readFileSync('NET.html','utf8');
const src=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const noop=()=>{};
const ctx=new Proxy({},{get:(t,k)=>{
  if(k==='createRadialGradient')return()=>({addColorStop:noop});
  if(k==='measureText')return()=>({width:10});
  return noop;},set:()=>true});
const el=()=>({getContext:()=>ctx,addEventListener:noop,style:{setProperty:noop},classList:{toggle:noop},
  complete:true,naturalWidth:1,naturalHeight:1,width:0,height:0,getBoundingClientRect:()=>({width:1080,height:1920})});
const document={querySelector:()=>el(),getElementById:()=>el(),createElement:()=>el(),addEventListener:noop,body:{classList:{toggle:noop}}};
const location={search:''};const requestAnimationFrame=noop;const addEventListener=noop;
const performance={now:()=>0};const innerWidth=1080,innerHeight=1920;
const api=new Function('document','location','requestAnimationFrame','addEventListener','performance','innerWidth','innerHeight',
  src+'\nreturn {get roots(){return roots},get nextDrop(){return nextDrop},genera:genera,rnd:rndDrop,get W(){return W},get G(){return G},get GAPMIN(){return GAPMIN},get GAPMAX(){return GAPMAX},get FALL(){return FALL}};')
 (document,location,requestAnimationFrame,addEventListener,performance,innerWidth,innerHeight);
let t=api.nextDrop;const times=[];
while(t<200){times.push(+t.toFixed(3));api.genera(api.W*(.06+api.rnd()*.88),t);t+=api.GAPMIN+api.rnd()*(api.GAPMAX-api.GAPMIN);}
console.log('impatti (s):',times.slice(0,14).join(', '));
console.log('W,G =',api.W,api.G);
console.log('finestre di caduta (0,55s prima):');
times.slice(0,6).forEach(v=>console.log('  caduta', (v-0.55).toFixed(2),'->',v.toFixed(2)));
console.log('impatto x:', api.roots.slice(0,8).map(r=>Math.round(r.x)).join(', '));
