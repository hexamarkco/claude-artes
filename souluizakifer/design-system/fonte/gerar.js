// node gerar.js [estilo] -> ../<n>-<estilo>/<paleta>/01..06.jpg (faixa contínua cortada em 6)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const {E}=require('./estilos.js'),T=require('./tokens.json');
const {fam,base}=require('./base.js');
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
