// node testes.js [tema] -> ../testes-assinatura/<tema>/01.jpg...
// Estilo aprovado: Assinatura, paleta Ouro e verde. Textos de exemplo, a revisar com a Luiza.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const {fam,base}=require('./base.js'),{E}=require('./estilos.js'),T=require('./tokens.json').assinatura;
const cor=T.paletas['a-ouro-e-verde'],W=1080;
const A=(n,x,y,w,h,c='',st='')=>`<div class="ab ${c}" style="left:${n*W+x}px;top:${y}px;${w?`width:${w}px;`:''}${st}">${h}</div>`;
// Cena panorâmica: 3150 px de largura, atravessa quase três slides
const pan=(f,x,fade=0,st='')=>`<div class="ab" style="left:${x}px;top:0;width:3150px;height:1350px;${fade?`-webkit-mask-image:linear-gradient(90deg,transparent,#000 ${fade}px);`:''}"><img src="${f}.jpg" style="width:3150px;height:1350px;display:block;filter:brightness(1.35) contrast(1.03);${st}"></div>`;
const obj=(f,x,y,w,r=0)=>`<div class="ab" style="left:${x}px;top:${y}px;width:${w}px"><i class="sb" style="bottom:-26px"></i><img class="ob" src="${f}.png" style="width:100%;transform:rotate(${r}deg)"></div>`;
const sw=(t,x,y,s,o)=>`<div class="sw" style="left:${x-300}px;top:${y}px;font-size:${s}px;padding:120px 900px 300px 300px;opacity:${o}">${t}</div>`;
const cantos=n=>A(n,90,90,0,'<b>LUIZA</b><br>KIFER','cn')+A(n,690,90,300,'MÃE E<br><b>EMPRESÁRIA</b>','cn','text-align:right');
// Título: linha em caixa alta, palavra gigante em itálico (w = largura em px) e placa
const tit=(n,a,p,w,placa,y=230)=>A(n,96,y,890,a,'ct')+A(n,84,y+(a.includes('<br>')?98:52),0,`<span class="fit" data-w="${w}">${p}</span>`,'s gg')+(placa?`<div class="ab pw" data-n="${n}" style="left:${n*W+96}px;top:0"><span class="pl">${placa}</span></div>`:'');
const txt=(n,t,y=960,w=760,x=96)=>A(n,x,y,w,t,'t');
const lista=(n,l,y)=>l.map((t,i)=>A(n,96,y+i*104,860,`<b class="s" style="font-size:62px;color:var(--ac2);display:inline-block;width:62px">${i+1}</b><span class="s" style="font-size:62px">${t}</span>`)).join('');
const luz=w=>`<div class="tom"></div><div class="ab" style="left:0;top:0;width:${w}px;height:760px;background:linear-gradient(var(--bg),transparent);opacity:.55"></div><div class="ab" style="left:0;bottom:0;width:${w}px;height:620px;background:linear-gradient(transparent,var(--bg))"></div>`;
const L=(n,o=.55)=>sw('L',n*W-60,-270,1250,o);
const carrossel=(p1,p2,x2,meio,fim)=>pan(p1,0)+pan(p2,x2,5850-x2>3000?450:450)+luz(5400)+L(0)+meio+fim+[0,1,2,3,4].map(cantos).join('');
const P={
 'trabalho-em-casal':{n:5,h:()=>carrossel('pan-casal','pan-jantar',2700,sw('Kifer',2560,-140,1050,.2),'')
  +tit(0,'TRABALHAR COM O','marido',860,'dá certo?')+obj('aliancas',800,960,540,-6)
  +tit(1,'SÃO DUAS','relações',850,'a do casal e a da empresa')
  +tit(2,'O COMBINADO NÃO SAI','caro',620)+lista(2,['quem decide o quê','hora de encerrar o assunto','elogio também na reunião'],960)+obj('agenda',3060,930,350,8)
  +tit(3,'NA MESA DO JANTAR,','reunião não',880,'o assunto espera até amanhã')+obj('sino',4170,1010,300,4)
  +tit(4,'VOCÊ TRABALHARIA COM','o seu?',800,'me conta nos comentários')},
 'bebe-no-plano':{n:5,h:()=>carrossel('pan-berco','pan-enxoval',2700,sw('Kifer',2560,-140,1050,.2),'')
  +tit(0,'O BEBÊ NASCEU. E O','plano?',800,'o prazo começa no nascimento')+obj('sapatinhos',850,1010,440,-4)
  +tit(1,'VOCÊ TEM','30 dias',860)+txt(1,'para incluir o bebê como dependente <b>sem carência</b>, se o seu plano cobre parto e você já cumpriu a sua.',620)
  +tit(2,'DEIXE SEPARADO','o básico',850)+lista(2,['certidão de nascimento','CPF do bebê','dados do titular do plano'],640)+obj('agenda',3070,950,330,8)
  +tit(3,'PERDEU','o prazo?',860)+txt(3,'Ainda dá para pedir a inclusão, mas o bebê <b>pode ter que cumprir carência</b>.',960,680,230)+obj('chocalho',4170,980,330,10)
  +tit(4,'TEM BEBÊ','a caminho?',880,'salva para não esquecer')+txt(4,'Cada contrato tem detalhes. Confirme com a operadora ou me chama que eu te ajudo a conferir.',980,700,260)},
 'culpa':{n:5,h:()=>carrossel('pan-entrada','pan-sofa',2550,sw('Kifer',2560,-140,1050,.2),'')
  +tit(0,'A CULPA DE MÃE','trabalha',870,'e nunca tira folga')
  +tit(1,'NA PORTA DA ESCOLA,<br>ELA DIZ','já vai?',780,'e você vai assim mesmo')+obj('agenda',1990,960,340,-8)
  +tit(2,'NO MEIO DA REUNIÃO,<br>ELA DIZ','esqueceu?',880,'o lanche, o bilhete, a foto da turma')+obj('carrinho',2990,1040,480,2)
  +tit(3,'NA HORA DE DORMIR,<br>ELA DIZ','só isso?',820,'mas a história foi lida até o fim')+obj('urso',4140,930,350,-4)
  +tit(4,'HOJE, RESPONDA QUE O<br>QUE VOCÊ FEZ','bastou',830,'manda para uma mãe que precisa ler')},
 'post-descanso':{n:1,h:()=>`<img class="ab" src="sala.jpg" style="left:0;top:0;width:1080px;height:1350px;filter:brightness(1.25)">`+luz(1080)+L(0,.5)+cantos(0)+tit(0,'DESCANSAR TAMBÉM É','tarefa',820,'e hoje ela vem primeiro')},
 'story-cafe':{n:1,alt:1920,h:()=>`<img class="ab" src="cafe-vertical.jpg" style="left:0;top:0;width:1080px;height:1920px">`+luz(1080)+sw('L',-60,0,1250,.5)+tit(0,'O CAFÉ DE HOJE','esfriou?',860,'vota aqui',330)+A(0,90,1590,0,'@SOULUIZAKIFER','cn')}
};
const css=E.assinatura.css+`.gg{white-space:nowrap}.gg .fit{line-height:.98}.ct{line-height:1.35}.assinatura .t{font-size:44px}.pl{white-space:nowrap}`;
(async()=>{
 const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});
 await Promise.all(Object.entries(P).filter(([k])=>!process.argv[2]||k==process.argv[2]).map(async([k,a])=>{
  const H=a.alt||1350,p=await b.newPage({viewport:{width:a.n*W,height:H}}),tmp=path.join(__dirname,'fotos',`_${k}.html`);
  const v=Object.entries(cor).filter(x=>x[0]!='nome').map(x=>`--${x[0]}:${x[1]}`).join(';');
  fs.writeFileSync(tmp,`<meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?${fam}&display=block"><style>${base}body{${v}}${css}.fx{width:${a.n*W}px;height:${H}px}</style><div class="fx assinatura">${a.h()}<div class="grao"></div></div>`);
  try{await p.goto('file://'+tmp,{waitUntil:'load'});
  const erros=await p.evaluate(async([fs,n])=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));await document.fonts.ready;
   document.querySelectorAll('.fit').forEach(e=>{e.style.fontSize='100px';e.style.fontSize=Math.min(330,100*e.dataset.w/e.offsetWidth).toFixed(1)+'px'});
   // placa logo abaixo da palavra gigante do mesmo slide
   document.querySelectorAll('.pw').forEach(e=>{const g=[...document.querySelectorAll('.gg')].find(x=>Math.floor(x.getBoundingClientRect().left/1080)==e.dataset.n).getBoundingClientRect();e.style.top=g.bottom+56+'px'});
   const er=[...fs.filter(f=>![...document.fonts].some(x=>x.family.replace(/"/g,'')==f&&x.status=='loaded')),...[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)];
   // texto de leitura não pode cruzar corte nem encostar em objeto
   const ob=[...document.querySelectorAll('.ob')].map(o=>[o.src.split('/').pop(),o.getBoundingClientRect()]);
   document.querySelectorAll('.t,.ct,.gg,.pl,.cn,.s:not(b)').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect(),i=Math.floor(q.left/1080);
    if(q.left<i*1080+60||q.right>(i+1)*1080-50)er.push('margem: '+e.textContent);
    ob.forEach(([f,o])=>{if(q.left<o.right&&q.right>o.left&&q.top<o.bottom&&q.bottom>o.top)er.push(`${f} sobre "${e.textContent}"`)})});
   return er},[T.fontes,a.n]);
  if(erros.length)console.log(k,'ATENÇÃO',erros);
  const dir=path.join(__dirname,'..','testes-assinatura',k);fs.mkdirSync(dir,{recursive:true});
  for(let n=0;n<a.n;n++)await p.screenshot({path:path.join(dir,`0${n+1}.jpg`),type:'jpeg',quality:92,clip:{x:n*W,y:0,width:W,height:H}});
  console.log(k,'ok')}finally{fs.unlinkSync(tmp);await p.close()}}));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
