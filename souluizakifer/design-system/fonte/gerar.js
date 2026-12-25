// node gerar.js [estilo] : gera ../<n>-<estilo>/<paleta>/01..06.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const {E}=require('./estilos.js'),T=require('./tokens.json');
const fam=['Bagel+Fat+One','Patrick+Hand','Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400','Figtree:wght@400;600;700','Dela+Gothic+One','Rubik:wght@400;600','Gloock','Outfit:wght@400;600','Instrument+Serif:ital@0;1','Nothing+You+Could+Do'].map(f=>'family='+f).join('&');
(async()=>{
 const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});
 const p=await b.newPage({viewport:{width:1080,height:1350}});
 for(const [i,k] of Object.keys(T).entries()){
  if(process.argv[2]&&process.argv[2]!=k)continue;
  for(const [pk,c] of Object.entries(T[k].paletas)){
   const v=Object.entries(c).filter(x=>x[0]!='nome').map(x=>`--${x[0]}:${x[1]}`).join(';');
   await p.setContent(`<link rel="stylesheet" href="https://fonts.googleapis.com/css2?${fam}&display=block"><style>*{box-sizing:border-box;margin:0}body{${v}}.s{position:relative;width:1080px;height:1350px;overflow:hidden;color:var(--ink)}.foto{position:absolute;overflow:hidden}.foto svg{width:100%;height:100%;display:block}.foto i{position:absolute;right:16px;bottom:16px;font:400 24px Figtree;background:var(--paper);padding:6px 14px;border-radius:20px}${E[k].css}</style><svg width="0" height="0" style="position:absolute"><filter id="giz" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence baseFrequency=".035" numOctaves="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -7 4.6"/><feComposite in="d" operator="in"/></filter></svg>${E[k].s().map(h=>`<div class="s ${k}">${h}</div>`).join('')}`,{waitUntil:'load'});
   const falta=await p.evaluate(async fs=>{await Promise.all(fs.map(f=>document.fonts.load(`40px "${f}"`,'ãçé').catch(()=>0)));await document.fonts.ready;
    document.querySelectorAll('.fit').forEach(e=>{const s=e.firstChild;e.style.fontSize='100px';e.style.fontSize=Math.floor(100*920/s.offsetWidth*10)/10+'px'});
    return fs.filter(f=>![...document.fonts].some(x=>x.family.replace(/"/g,'')==f&&x.status=='loaded'))},Object.values(T[k].fontes));
   if(falta.length)throw Error('Fonte não carregou: '+falta);
   const dir=path.join(__dirname,'..',`${i+1}-${k}`,pk);fs.mkdirSync(dir,{recursive:true});
   const s=await p.$$('.s');for(let n=0;n<s.length;n++)await s[n].screenshot({path:path.join(dir,`0${n+1}.jpg`),type:'jpeg',quality:92});
   console.log(k,pk);
  }}
 await b.close();
})();
