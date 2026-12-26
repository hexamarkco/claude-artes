// node gerar.js [estilo] -> ../<n>-<estilo>/<paleta>/01..06.jpg (faixa contínua cortada em 6)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const {E}=require('./estilos.js'),T=require('./tokens.json');
const fam=['Inter+Tight:wght@400;500;700','Monsieur+La+Doulaise','Instrument+Sans:ital,wght@0,400;0,700;1,400;1,700','Playfair+Display:ital,wght@1,400;1,700','Instrument+Serif:ital@0;1','Figtree:wght@400;700','Pinyon+Script','Montserrat:wght@400;700','Mr+Dafoe'].map(f=>'family='+f).join('&');
const base=`*{box-sizing:border-box;margin:0}.fx{position:relative;width:6480px;height:1350px;overflow:hidden;color:var(--txt);background:var(--bg)}.ab{position:absolute}.fit{display:inline-block;white-space:nowrap}
.ft{position:absolute;top:0;height:1350px;overflow:hidden}.ft img{position:absolute;left:0}.tom{position:absolute;inset:0;background:var(--tom);mix-blend-mode:color;opacity:var(--f)}.rec{filter:brightness(.93) contrast(1.04) saturate(.9)}.ob{display:block;position:relative;filter:brightness(.88) saturate(.92)}
.sb{position:absolute;left:4%;right:4%;height:60px;background:radial-gradient(closest-side,rgba(0,0,0,.65),transparent)}.grao{position:absolute;inset:0;background:url(grao.png);opacity:.42;mix-blend-mode:overlay}`;
(async()=>{
 const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});
 const jobs=Object.keys(T).flatMap((k,i)=>process.argv[2]&&process.argv[2]!=k?[]:Object.entries(T[k].paletas).map(([pk,c])=>[i,k,pk,c]));
 const um=async([i,k,pk,c])=>{
  const p=await b.newPage({viewport:{width:6480,height:1350}});
  const v=Object.entries(c).filter(x=>x[0]!='nome').map(x=>`--${x[0]}:${x[1]}`).join(';');
  const tmp=path.join(__dirname,'fotos',`_${k}-${pk}.html`);
  const h=E[k].h().replace(/<img src="tenis-esc\.jpg" style="/g,'<img src="tenis.jpg" style="filter:blur(26px) brightness(.55);');
  fs.writeFileSync(tmp,`<meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?${fam}&display=block"><style>${base}body{${v}}${E[k].css}</style><div class="fx ${k}">${h}</div>`);
  try{await p.goto('file://'+tmp,{waitUntil:'load'});
  const falta=await p.evaluate(async fs=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));await document.fonts.ready;
   document.querySelectorAll('.fit').forEach(e=>{e.style.fontSize='100px';e.style.fontSize=(100*e.dataset.w/e.offsetWidth).toFixed(1)+'px'});
   return [...fs.filter(f=>![...document.fonts].some(x=>x.family.replace(/"/g,'')==f&&x.status=='loaded')),...[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)]},T[k].fontes);
  if(falta.length)throw Error('Não carregou: '+falta);
  const dir=path.join(__dirname,'..',`${i+1}-${k}`,pk);fs.mkdirSync(dir,{recursive:true});
  for(let n=0;n<6;n++)await p.screenshot({path:path.join(dir,`0${n+1}.jpg`),type:'jpeg',quality:90,clip:{x:n*1080,y:0,width:1080,height:1350}});
  console.log(k,pk)}finally{fs.unlinkSync(tmp);await p.close()}};
 await Promise.all([0,1,2].map(async()=>{while(jobs.length)await um(jobs.shift())}));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
