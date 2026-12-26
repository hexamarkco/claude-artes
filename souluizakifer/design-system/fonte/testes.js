// node testes.js [tema] -> ../testes-assinatura/<tema>/01.jpg...
// Estilo aprovado: Assinatura, paleta Ouro e verde. Cada post tem conceito visual próprio.
// Textos de exemplo, a revisar com a Luiza.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const {fam,base}=require('./base.js'),{E}=require('./estilos.js'),T=require('./tokens.json').assinatura;
const cor=T.paletas['a-ouro-e-verde'],W=1080;
const A=(n,x,y,w,h,c='',st='')=>`<div class="ab ${c}" style="left:${n*W+x}px;top:${y}px;${w?`width:${w}px;`:''}${st}">${h}</div>`;
const obj=(f,x,y,w,r=0)=>`<div class="ab" style="left:${x}px;top:${y}px;width:${w}px"><i class="sb" style="bottom:-26px"></i><img class="ob" src="${f}.png" style="width:100%;transform:rotate(${r}deg)"></div>`;
// Cena com escala, posição e entrada (de x1 a x2, em px da faixa) livres
const cena=(f,x,y,w,x1=0,x2=0,br=1)=>`<img class="ab" src="${f}.jpg" style="left:${x}px;top:${y}px;width:${w}px;filter:brightness(${br});${x2?`-webkit-mask-image:linear-gradient(90deg,transparent ${x1-x}px,#000 ${x2-x}px)`:''}">`;
const g=(n,x,y,t,s,st='')=>A(n,x,y,0,t,'gg s',`font-size:${s}px;${st}`);
const ass=(n,x,y,c='var(--ac2)')=>A(n,x,y,0,'Luiza Kifer','',`font:88px/1 'Pinyon Script';color:${c};white-space:nowrap`);
// Cada post tem a SUA ideia. Em comum, só cores, fontes e a assinatura.
const P={
 // Toalha vista de cima: começa escritório, termina jantar. Um bordado dourado costura tudo.
 'trabalho-em-casal':{n:5,h:()=>cena('pan-toalha-trabalho',0,0,3150,0,0,1.15)+`<div class="ab" style="left:1500px;top:-350px;width:1800px;height:1600px;background:radial-gradient(closest-side,rgba(190,140,30,.5),rgba(150,120,20,.22) 45%,transparent)"></div>`+cena('pan-toalha-jantar',2250,0,3150,2250,2400,1.1)
  +`<svg class="ab" style="left:0;top:0" width="5400" height="1350" fill="none" stroke="var(--ac2)" stroke-width="7" stroke-linecap="round" stroke-dasharray="26 18"><path d="M-20 880C300 900 640 900 860 870S1080 340 1400 340S2000 380 2140 620S2350 880 2700 880S3150 860 3230 640S3400 390 3700 390S4240 420 4330 640S4460 900 4800 900S5300 880 5420 800"/></svg>`
  +A(0,96,440,0,'DAS 9 ÀS 18H','ct')+g(0,84,480,'sócios',330)
  +A(1,330,455,640,'Pauta, planilha e uma ou outra <b>discordância educada</b>.','t')
  +obj('agenda',2090,960,330,9)
  +A(2,500,440,0,'18H01','ct')+g(2,490,490,'alguém<br>fecha o<br>notebook',112)
  +A(3,96,470,0,'DAÍ EM DIANTE','ct')+g(3,84,505,'casados',285)
  +A(4,220,395,0,'E A LOUÇA?','ct')+g(4,210,440,'ainda está em',112)+g(4,210,550,'negociação',150)+ass(4,570,1190)+A(4,220,740,0,'<span class="pl cl">quem lava na sua casa?</span>')},
 // Varal: as roupinhas somem e os números encolhem conforme o prazo acaba.
 'bebe-no-plano':{n:5,h:()=>cena('pan-varal-sol',0,0,3150)+cena('pan-varal-noite',2040,-100,3400,2600,2860)
  +`<div class="ab" style="left:0;bottom:0;width:5400px;height:800px;background:linear-gradient(transparent,rgba(16,20,10,.82))"></div>`
  +[['30',620,'dias para o bebê entrar no plano <b>sem carência</b>.'],['15',470,'Certidão e CPF na mão? Peça a inclusão e <b>guarde o protocolo</b>.'],['1',330,'Último dia. Depois dele, o bebê <b>pode ter que cumprir carência</b>.'],['0',210,'O varal esvaziou. O prazo também.']].map(([n,z,t],i)=>g(i,90,1090-z*.86,n,z,'line-height:1;letter-spacing:-.05em;font-variant-numeric:lining-nums')+A(i,100,1150,790,t,'t')).join('')
  +g(4,96,480,'Tem bebê',140)+g(4,96,620,'a caminho?',140)+A(4,100,810,600,'A regra vale para plano que cobre parto, com a carência do titular já cumprida. Confira no seu contrato ou me chama.','t','font-size:36px')+A(4,100,1050,0,'<span class="pl">salva para o dia 1</span>')+ass(4,100,1190)},
 // A culpa é um contato que manda mensagem de madrugada.
 'culpa':{n:5,h:()=>{
  const bal=(n,x,y,t,s=84,w=0)=>A(n,x,y,w,`<div class="bal s" style="font-size:${s}px">${t}</div>`),h=(n,x,y,t)=>A(n,x,y,0,t,'hr');
  return cena('pan-cama-noite',0,0,3150,0,0,1.5)+cena('pan-cama-manha',2250,0,3150,2250,2760,1.15)+'<div class="ab" style="left:4000px;top:0;width:1400px;height:1350px;background:linear-gradient(90deg,transparent,rgba(240,186,84,.88) 45%);-webkit-mask-image:linear-gradient(#000 55%,transparent 82%)"></div>'
  +`<div class="ab av">C</div>`+A(0,250,110,0,'Culpa','s','font-size:84px')+A(0,254,205,0,'online desde que você virou mãe','','font-size:32px;color:var(--ac2)')
  +h(0,96,360,'03:07')+bal(0,96,410,'tá acordada?',150)
  +h(1,150,150,'03:09')+bal(1,150,200,'vi que você<br>trabalhou até tarde',88)+h(1,150,520,'03:10')+bal(1,150,570,'e a lancheira?',88)
  +h(2,96,240,'03:26')+bal(2,96,290,'todo mundo foi<br>na apresentação',88)+bal(2,96,560,'todo mundo.',120)
  +`<div class="ab bal dig" style="left:3010px;top:800px"><i></i><i></i><i></i></div>`
  +h(3,420,250,'06:15')+A(3,250,300,760,'<div class="bal eu">Hoje eu fiz o que dava.<br><b>E deu.</b></div>')
  +A(4,140,300,800,'<span class="sis">Você bloqueou este contato</span>','','text-align:center')+g(4,150,420,'bom dia,',200,'color:#17301F')+g(4,150,590,'mãe',200,'color:#17301F')+ass(4,560,1190)+A(4,160,850,0,'<span class="pl">manda para quem tá acordada</span>')}},
 // Plaquinha na maçaneta.
 'post-descanso':{n:1,h:()=>cena('porta',-145,-60,1350,0,0,1.1)+`<div class="ab tag" style="left:328px;top:450px;width:388px"><p style="font-size:25px;letter-spacing:.2em">NÃO PERTURBE</p><p class="s" style="font-size:196px;margin:0 0 0 -12px">mãe</p><p class="s" style="font-size:55px;margin-top:10px;white-space:nowrap">em manutenção</p><hr><p style="font-size:29px;line-height:1.4">Volto assim que<br>o episódio acabar.</p><p class="as">Luiza</p><p style="font-size:21px;margin-top:70px;letter-spacing:.06em">@SOULUIZAKIFER</p></div>`},
 // Xícara gigante, texto rodando na borda.
 'story-cafe':{n:1,alt:1920,h:()=>cena('xicara',0,0,1080,0,0,1.12)
  +`<svg class="ab" style="left:0;top:0" width="1080" height="1920"><path id="b" fill="none" d="M519 543m-300 0a300 300 0 1 1 600 0a300 300 0 1 1 -600 0"/><text font-family="Montserrat" font-weight="700" font-size="32" fill="var(--ac2)" textLength="1878" lengthAdjust="spacing"><textPath href="#b">ESQUENTEI · ESQUECI · ESQUENTEI DE NOVO · ESQUECI DE NOVO · </textPath></text></svg>`
  +A(0,219,400,600,'de novo?','s','font-size:142px;text-align:center')+A(0,219,585,600,'o café, no caso','','font-size:36px;text-align:center')
  +A(0,90,1090,900,'Em qual esquentada<br>você está hoje?','s','font-size:84px;text-align:center;line-height:1.05')+A(0,0,1500,1080,'@SOULUIZAKIFER','cn','text-align:center')}
};
const css=E.assinatura.css+`.gg{white-space:nowrap}.ct{line-height:1.35}.assinatura .t{font-size:44px;line-height:1.35}.pl{white-space:nowrap}
.bal{display:inline-block;background:#F3E3C0;color:#17110B!important;padding:.32em .5em .42em;border-radius:52px 52px 52px 10px;line-height:1.02!important;white-space:nowrap;box-shadow:0 18px 50px rgba(0,0,0,.45)}.eu{background:var(--ac);color:var(--onAc)!important;border-radius:52px 52px 10px 52px;font-size:56px;line-height:1.35!important;padding:38px 46px}
.hr{font-size:28px;letter-spacing:.08em;color:var(--ac2)}.av{left:96px;top:108px;width:124px;height:124px;border-radius:50%;background:var(--ac2);color:#17110B;font:120px/118px 'Pinyon Script';text-align:center}
.dig{display:flex!important;gap:26px;padding:48px 62px}.dig i{width:42px;height:42px;border-radius:50%;background:#A9905F}.dig i:nth-child(2){opacity:.7}.dig i:nth-child(3){opacity:.4}.sis{display:inline-block;background:rgba(23,17,11,.72);border-radius:40px;padding:14px 32px;font-size:32px}
.cl{background:#F3E3C0;color:#17301F;font-weight:700}.tag{text-align:center;color:#1D3B2E}.tag p{margin:0}.tag .s{color:#1D3B2E}.tag hr{border:0;border-top:2px solid #C9A25C;width:120px;margin:44px auto}.as{font:84px/1 'Pinyon Script';color:#A67F38;margin-top:26px!important}`;
(async()=>{
 const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});
 await Promise.all(Object.entries(P).filter(([k])=>!process.argv[2]||k==process.argv[2]).map(async([k,a])=>{
  const H=a.alt||1350,p=await b.newPage({viewport:{width:a.n*W,height:H}}),tmp=path.join(__dirname,'fotos',`_${k}.html`);
  const v=Object.entries(cor).filter(x=>x[0]!='nome').map(x=>`--${x[0]}:${x[1]}`).join(';');
  fs.writeFileSync(tmp,`<meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?${fam}&display=block"><style>${base}body{${v}}${css}.fx{width:${a.n*W}px;height:${H}px}</style><div class="fx assinatura">${a.h()}<div class="grao"></div></div>`);
  try{await p.goto('file://'+tmp,{waitUntil:'load'});
  const erros=await p.evaluate(async([fs,n])=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));await document.fonts.ready;
   const er=[...fs.filter(f=>![...document.fonts].some(x=>x.family.replace(/"/g,'')==f&&x.status=='loaded')),...[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)];
   // texto de leitura não pode cruzar corte nem encostar em objeto
   const ob=[...document.querySelectorAll('.ob')].map(o=>[o.src.split('/').pop(),o.getBoundingClientRect()]);
   document.querySelectorAll('.t,.ct,.gg,.pl,.bal:not(.dig)').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect(),i=Math.floor(q.left/1080);
    if(q.left<i*1080+60||q.right>(i+1)*1080-50)er.push('margem: '+e.textContent);
    ob.forEach(([f,o])=>{if(q.left<o.right&&q.right>o.left&&q.top<o.bottom&&q.bottom>o.top)er.push(`${f} sobre "${e.textContent}"`)})});
   return er},[T.fontes,a.n]);
  if(erros.length)console.log(k,'ATENÇÃO',erros);
  const dir=path.join(__dirname,'..','testes-assinatura',k);fs.mkdirSync(dir,{recursive:true});
  for(let n=0;n<a.n;n++)await p.screenshot({path:path.join(dir,`0${n+1}.jpg`),type:'jpeg',quality:92,clip:{x:n*W,y:0,width:W,height:H}});
  console.log(k,'ok')}finally{fs.unlinkSync(tmp);await p.close()}}));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
