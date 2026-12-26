// Cada estilo devolve UMA faixa contínua de 6480 x 1350, cortada depois em 6 lâminas de 1080.
// Texto de exemplo: revisar com a Luiza.
const W=1080,LIST=[['Maternidade','sem filtro'],['Trabalho em casal','eu e o Nick'],['Nossa casa','em obra'],['Plano de saúde','sem complicação']];
const BIO='Mãe de quatro, corretora de planos de saúde e <b>sócia da Kifer Saúde</b> com o Nick.';
const A=(n,x,y,w,h,c='',st='')=>`<div class="ab ${c}" style="left:${n*W+x}px;top:${y}px;${w?`width:${w}px;`:''}${st}">${h}</div>`;
const fit=(t,w,st='')=>`<span class="fit" data-w="${w}" style="${st}">${t}</span>`;
// Foto que nasce 135 px antes do corte e se dissolve sobre a anterior
const foto=(f,n,o={})=>`<div class="ft" style="left:${n*W-(n?170:135)}px;width:1420px;${n?'-webkit-mask-image:linear-gradient(90deg,transparent,#000 340px);':''}"><img src="${f}.jpg" style="width:1420px;top:${o.y||0}px;${o.st||''}"></div>`;
const MUL='left:-135px;top:-215px;width:1420px;height:auto';
const mulher=(f='mulher-casa-recorte')=>`<img class="ab rec" src="${f}.png" style="${MUL}">`;
const obj=(f,x,y,w,o={})=>`<div class="ab" style="left:${x}px;top:${y}px;width:${w}px">${o.s===0?'':`<i class="sb" style="bottom:${o.sb||-14}px"></i>`}<img class="ob" src="${f}.png" style="width:100%;transform:rotate(${o.r||0}deg) scaleX(${o.fx||1});${o.st||''}"></div>`;
const tom=()=>'<div class="tom"></div>';
const esc=(n,st)=>`<div class="ab" style="left:${n*W}px;top:0;width:1500px;height:1350px;-webkit-mask-image:linear-gradient(90deg,#000 720px,transparent);${st}"></div>`;
const baixo=(a=640)=>`<div class="ab" style="left:0;bottom:0;width:6480px;height:${a}px;background:linear-gradient(transparent,var(--bg))"></div>`;
const alto=(a=640,op=.8)=>`<div class="ab" style="left:780px;top:0;width:5700px;height:${a}px;opacity:${op};background:linear-gradient(var(--bg),transparent);-webkit-mask-image:linear-gradient(90deg,transparent,#000 700px)"></div>`;
const grao='<div class="grao"></div>';
const cenas=(m='')=>foto('mulher-casa'+m,0,{y:-215})+foto('mesa'+m,1,{y:-240})+foto('tenis'+m,2,{y:-300})+foto('sala'+m,3,{y:-240})+foto('tenis-esc',4,{y:-300})+foto('sala'+m,5,{y:-240,st:'transform:scaleX(-1);'});
const E={};

/* 1. PALAVRA GIGANTE */
{
 const fita=(t,n,x,y,r=-5,s=54)=>A(n,x,y,0,`<span class="fita" style="font-size:${s}px">${t}</span>`,'',`transform:rotate(${r}deg)`);
 const selo=(n,x,y)=>`<svg class="ab" style="left:${n*W+x}px;top:${y}px" width="180" viewBox="0 0 180 180"><path id="ar${n}" d="M90 90m-66 0a66 66 0 1 1 132 0a66 66 0 1 1-132 0" fill="none"/><text font-family="Inter Tight" font-weight="700" font-size="21.5" letter-spacing="2.6" fill="var(--txt)"><textPath href="#ar${n}">LUIZA KIFER · MÃE DE QUATRO ·</textPath></text></svg>`;
 const faixa=(x,y,r,t)=>`<div class="ab faixa" style="left:${x}px;top:${y}px;transform:rotate(${r}deg)">${t}</div>`;
 E.palavra={css:`.palavra{font-family:'Inter Tight';font-weight:700;letter-spacing:-.045em;line-height:.9}.palavra .p{font-size:88px}.palavra .t{font-size:46px;font-weight:500;letter-spacing:-.02em;line-height:1.28}
 .fita{display:inline-block;background:var(--ac);color:var(--onAc);padding:14px 26px 18px;outline:2px solid color-mix(in srgb,var(--onAc) 65%,transparent);outline-offset:-1px;white-space:nowrap}
 .faixa{background:var(--ac);color:var(--onAc);font-size:46px;padding:16px 0 20px;white-space:nowrap;width:1240px;overflow:hidden;padding-left:44px;letter-spacing:-.03em}.palavra .ass{font-family:'Monsieur La Doulaise';font-weight:400;letter-spacing:0;line-height:1}`,
 h:()=>cenas()+tom()+baixo(520)+alto(700,.75)
  +mulher()+esc(0,'background:linear-gradient(transparent 50%,color-mix(in srgb,var(--bg) 85%,transparent)),linear-gradient(90deg,color-mix(in srgb,var(--bg) 78%,transparent),transparent 34%)')
  +A(0,84,636,0,'Eu<br>tenho<br>quatro','p','font-size:80px')+A(0,78,840,0,fit('filhos',880))+mulher('mulher-casa-maos')
  +A(0,96,1190,0,'Luiza Kifer','ass','font-size:104px')+fita('e nenhum veio',0,560,1130)+fita('com manual',0,640,1215)+selo(0,820,120)
  +A(1,90,120,0,'Prazer,','p')+A(1,80,200,0,fit('Luiza',800))+A(1,90,1010,700,BIO,'t')
  +obj('tenis-solto',1950,960,560,{r:-7})
  +A(2,330,130,0,'Quatro pares<br>de tênis','p')+A(2,322,290,0,fit('na porta',690))+fita('e a reunião já começou',2,350,560,-4)
  +obj('carrinho',2960,1010,540,{r:3})
  +A(3,330,130,0,'Eu não dou<br>conta','p')+A(3,322,290,0,fit('de tudo',690))+faixa(3560,610,-4,'eu escolho o que vem primeiro')
  +A(4,250,120,0,'Por aqui','p')+A(4,242,200,0,fit('você vê',640))+LIST.map((l,i)=>A(4,110,740+i*118,0,`${l[0]} <span style="font-weight:400;opacity:.8">${l[1]}</span>`,'',`font-size:50px;line-height:1.1`)).join('')
  +obj('urso',5180,800,470,{r:-4})
  +A(5,330,130,0,'E na sua casa,<br>quem','p')+A(5,322,290,0,fit('manda?',690))+fita('me conta nos comentários',5,330,600,-4,48)+A(5,420,1150,0,'@souluizakifer','t')+grao};
}
/* 2. ESTÚDIO (funciona sem nenhuma foto de fundo) */
{
 const et=(t,n,x,y,s=66,r=-1.5)=>A(n,x,y,0,`<span class="et" style="font-size:${s}px">${t}</span>`,'',`transform:rotate(${r}deg)`);
 const cab=n=>A(n,0,56,W,'<b>Luiza Kifer</b> | Família e Negócio','cab');
 E.estudio={css:`.estudio{font-family:'Instrument Sans';font-weight:400;letter-spacing:-.035em;line-height:1.02;background:var(--bg)}
 .estudio .fundo{position:absolute;inset:0;background:radial-gradient(1500px 900px at 900px 950px,var(--bg2),transparent 75%),radial-gradient(1500px 900px at 3000px 900px,var(--bg2),transparent 75%),radial-gradient(1700px 900px at 5300px 950px,var(--bg2),transparent 75%)}
 .estudio .lin{position:absolute;inset:0;background:repeating-linear-gradient(rgba(0,0,0,.05) 0 2px,transparent 2px 7px)}
 .estudio .i{font-family:'Playfair Display';font-style:italic;font-weight:700;letter-spacing:-.045em;line-height:.86}.estudio .g{position:absolute;font-family:'Playfair Display';font-style:italic;font-weight:700;white-space:nowrap;letter-spacing:-.05em;line-height:1;color:var(--ac2);opacity:.2}
 .estudio .p{font-size:70px}.estudio .t{font-size:46px;line-height:1.3;letter-spacing:-.02em}.cab{text-align:center;font-size:27px;font-style:italic;letter-spacing:-.01em}.et{display:inline-block;background:var(--ac);color:var(--onAc);font-style:italic;font-weight:700;padding:14px 26px 18px;outline:2px solid color-mix(in srgb,var(--onAc) 70%,transparent);white-space:nowrap}`,
 h:()=>`<div class="fundo"></div><div class="lin"></div><div class="g" style="left:700px;top:560px;font-size:800px">família, trabalho</div>`+[0,1,2,3,4,5].map(cab).join('')
  +`<img class="ab rec" src="mulher-casa-recorte.png" style="left:-215px;top:118px;width:1420px">`
  +A(0,150,136,0,'Eu tenho <i>quatro</i>','p')+A(0,140,196,0,fit('filhos',620),'i')
  +et('e nenhum veio com manual',0,150,424,58)
  +obj('caneca',800,880,600,{r:5})
  +A(1,150,150,0,'Prazer, eu sou a','p')+A(1,140,210,0,fit('Luiza',640),'i')+A(1,420,560,560,BIO,'t')
  +obj('tenis-solto',1760,870,800,{r:-6})
  +A(2,150,150,0,'Quatro pares de tênis','p')+A(2,140,215,0,fit('na porta',760),'i')+et('e a reunião já começou',2,170,500,62)
  +obj('carrinho',2850,840,780,{r:4})
  +A(3,150,150,0,'Eu <b>não</b> dou conta','p')+A(3,140,215,0,fit('de tudo',760),'i')+et('eu escolho o que vem primeiro',3,130,530,54)
  +obj('caneca',4110,1010,400,{r:-8,fx:-1})
  +A(4,150,150,0,'Por aqui você vai','p')+A(4,140,205,0,fit('ver',430),'i')+LIST.map((l,i)=>A(4,150,540+i*92,0,`<b>${l[0]}</b> <i>${l[1]}</i>`,'','font-size:45px')).join('')
  +obj('urso',5170,790,540,{r:-3})
  +A(5,150,150,0,'E na sua casa, quem','p')+A(5,140,205,0,fit('manda?',760),'i')+et('me conta nos comentários',5,240,560,54)+A(5,520,1180,0,'<b>@souluizakifer</b>','t')+grao};
}
/* 3. CAMADAS */
{
 const ic={casa:'M4 13L16 4l12 9v15H4zM12 28v-9h8v9',agenda:'M4 7h24v21H4zM4 13h24M10 3v6M22 3v6',escola:'M3 12l13-7 13 7-13 7zM8 15v8c5 4 11 4 16 0v-8',chat:'M4 5h24v17H14l-7 6v-6H4z',jantar:'M4 18h24c0 6-5 10-12 10S4 24 4 18zM11 13c-3-4 3-5 0-9M20 13c-3-4 3-5 0-9',lua:'M21 4a13 13 0 1 0 8 17A11 11 0 0 1 21 4z'};
 const menu=(n,x,y,l,g=92)=>l.map(([k,t],i)=>A(n,x,y+i*g,0,`<svg width="46" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="${ic[k]}"/></svg><span>${t}</span>`,'mn')).join('');
 const el=(x,y,w,h,r,o=.13)=>`<div class="ab" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:50%;transform:rotate(${r}deg);background:linear-gradient(100deg,color-mix(in srgb,var(--ac) 75%,transparent),color-mix(in srgb,var(--txt) 60%,transparent));opacity:${o}"></div>`;
 const cr=n=>A(n,0,70,W,'LUIZA KIFER | MÃE E EMPREENDEDORA','cr')+A(n,0,1262,W,'LUIZA KIFER | MÃE E EMPREENDEDORA','cr');
 const pil=(t,n,x,y)=>A(n,x,y,0,`<span class="pil">${t}</span>`);
 E.camadas={css:`.camadas{font-family:Figtree}.camadas .s{font-family:'Instrument Serif';letter-spacing:-.055em;line-height:.84}.camadas .t{font-size:44px;line-height:1.35}
 .cr{text-align:center;font-size:20px;letter-spacing:.3em;opacity:.75}.mn{display:flex;gap:26px;align-items:center;font-size:36px;opacity:.72;white-space:nowrap}.pil{display:inline-block;border:2px solid color-mix(in srgb,var(--txt) 75%,transparent);border-radius:20px;padding:14px 28px 17px;font-size:44px;white-space:nowrap}`,
 h:()=>cenas()+tom()+baixo(760)+alto(760,.7)+esc(0,'background:linear-gradient(90deg,color-mix(in srgb,var(--bg) 60%,transparent),transparent 60%)')
  +el(-260,180,2100,820,-14)+menu(0,110,300,[['casa','Casa arrumada'],['agenda','Agenda do dia'],['escola','Buscar na escola'],['chat','Responder cliente'],['jantar','Fazer o jantar']])
  +mulher()+esc(0,'background:linear-gradient(transparent 48%,var(--bg) 96%)')
  +el(1500,620,2000,760,12,.12)+el(3000,120,1900,800,-10,.11)+el(4600,560,2100,760,10,.13)
  +A(0,0,846,W,'quatro <i>filhos</i><br>uma empresa','s','font-size:176px;text-align:center')+A(0,0,1172,W,'<span class="pil">e nenhum veio <b>com manual</b></span>','','text-align:center')
  +A(1,110,190,860,'prazer,<br>eu sou a <i>Luiza</i>','s','font-size:180px')+A(1,110,1010,690,BIO,'t')
  +obj('tenis-solto',1960,930,540,{r:-6})
  +A(2,110,190,900,'quatro pares<br>de tênis <i>na porta</i>','s','font-size:166px')+pil('e a reunião <b>já começou</b>',2,110,520)
  +obj('carrinho',2970,1010,520,{r:3})
  +A(3,110,190,900,'eu não dou<br>conta de <i>tudo</i>','s','font-size:180px')+pil('eu escolho <b>o que vem primeiro</b>',3,110,550)
  +obj('caneca',4130,960,380,{r:-6,fx:-1})
  +A(4,110,190,900,'por aqui<br><i>você vai ver</i>','s','font-size:180px')+menu(4,250,590,[['casa','Maternidade <b>sem filtro</b>'],['chat','Trabalho em casal, <b>eu e o Nick</b>'],['agenda','Nossa casa <b>em obra</b>'],['lua','Plano de saúde <b>sem complicação</b>']],100).replace(/class="ab mn"/g,'class="ab mn fo"')
  +obj('urso',5210,850,410,{r:-4})
  +A(5,110,190,900,'e na sua casa,<br><i>quem manda?</i>','s','font-size:180px')+pil('me conta <b>nos comentários</b>',5,110,550)+A(5,560,1130,0,'@souluizakifer','t')+grao};
}
/* 4. ASSINATURA */
{
 const ca=n=>[[90,90,'<b>LUIZA</b><br>KIFER',''],[790,90,'MÃE DE<br><b>QUATRO</b>','text-align:right;width:200px'],[90,1196,'FAMÍLIA E<br><b>NEGÓCIO</b>',''],[690,1196,'<b>@SOULUIZA</b><br>KIFER','text-align:right;width:300px']].slice(0,n?2:4).map(c=>A(n,c[0],c[1],0,c[2],'cn',c[3])).join('');
 const pl=(t,n,x,y,st='')=>A(n,x,y,0,`<span class="pl" style="${st}">${t}</span>`);
 E.assinatura={css:`.assinatura{font-family:Montserrat}.assinatura .s{font-family:'Playfair Display';font-style:italic;font-weight:400;letter-spacing:-.045em;line-height:.95;color:var(--txt)}
 .cn{font-size:25px;line-height:1.3;opacity:.92}.ct{font-size:34px;letter-spacing:.12em;line-height:1.3}.assinatura .t{font-size:42px;line-height:1.42}.pl{display:inline-block;background:var(--ac);color:var(--onAc);font-size:40px;line-height:1.35;padding:20px 34px}
 .sw{position:absolute;font-family:'Pinyon Script';white-space:nowrap;line-height:1;background:linear-gradient(100deg,var(--ac2),color-mix(in srgb,var(--ac2) 45%,var(--txt)) 40%,var(--ac2) 75%);-webkit-background-clip:text;color:transparent}`,
 h:()=>cenas()+tom()+baixo(640)+alto(820,.65)
  +`<div class="sw" style="left:-130px;top:-230px;font-size:1250px;padding:120px 900px 300px 300px;opacity:.75">L</div><div class="sw" style="left:900px;top:-30px;font-size:1150px;padding:60px 900px 300px 300px;opacity:.3">uiza</div><div class="sw" style="left:3060px;top:-120px;font-size:1150px;padding:60px 900px 300px 300px;opacity:.3">Kifer</div><div class="sw" style="left:4700px;top:-60px;font-size:1050px;padding:60px 900px 300px 300px;opacity:.3">Luiza</div>`
  +mulher()+esc(0,'background:linear-gradient(transparent 45%,var(--bg) 100%)')+[0,1,2,3,4,5].map(ca).join('')
  +A(0,0,770,W,'EU TENHO <b>QUATRO</b>','ct','text-align:center')+A(0,0,800,W,'filhos','s','font-size:270px;text-align:center')+A(0,0,1090,W,'<span class="pl">e nenhum veio com manual</span>','','text-align:center')
  +A(1,90,300,0,'PRAZER, EU SOU A','ct')+A(1,80,330,0,'Luiza','s','font-size:280px')+A(1,90,900,760,BIO,'t')
  +obj('tenis-solto',1970,960,500,{r:-6})
  +A(2,150,290,0,'QUATRO PARES DE TÊNIS','ct')+A(2,140,320,0,'na porta','s','font-size:220px')+pl('e a reunião já começou',2,150,600)
  +obj('carrinho',2990,990,480,{r:3})
  +A(3,150,290,0,'EU NÃO DOU CONTA','ct')+A(3,140,320,0,'de tudo','s','font-size:230px')+pl('eu escolho o que vem primeiro',3,150,610)
  +obj('caneca',4140,830,360,{r:-6,fx:-1})
  +A(4,150,290,0,'POR AQUI VOCÊ VAI','ct')+A(4,140,300,0,'ver','s','font-size:230px')+LIST.map((l,i)=>A(4,300,610+i*126,560,`<span class="s" style="font-size:68px">${l[0]}</span><span style="font-size:32px;display:block;margin-top:8px">${l[1]}</span>`,'','line-height:1')).join('')
  +obj('urso',5220,850,390,{r:-4})
  +A(5,150,290,0,'E NA SUA CASA, QUEM','ct')+A(5,140,320,0,'manda?','s','font-size:240px')+pl('me conta nos comentários',5,150,620)+grao};
}
/* 5. MOVIMENTO */
{
 const bl=(t,w,st)=>`<span class="bl">${fit(t,w,'filter:blur(13px);position:absolute;left:0;top:0;opacity:.9')}${fit(t,w,'-webkit-mask-image:linear-gradient(90deg,transparent 6%,#000 30%,#000 70%,transparent 96%)')}</span>`;
 const cx=(t,n,x,y,w,r=-2)=>A(n,x,y,w,`<div class="cx">${[[0,0],[50,0],[100,0],[0,100],[50,100],[100,100]].map(p=>`<i style="left:${p[0]}%;top:${p[1]}%"></i>`).join('')}${t}</div>`,'',`transform:rotate(${r}deg)`);
 const pe=n=>A(n,96,62,0,'SOULUIZAKIFER','pe')+A(n,690,62,294,'FAMÍLIA E NEGÓCIO','pe','text-align:right');
 E.movimento={css:`.movimento{font-family:'Inter Tight';letter-spacing:-.045em;line-height:1}.movimento .p{font-size:62px}.movimento .bl{position:relative;display:inline-block;font-weight:700;line-height:.95}
 .movimento .sc{font-family:'Mr Dafoe';letter-spacing:0;color:var(--ac2);line-height:1;white-space:nowrap}.cx{position:relative;border:2.5px solid var(--ac);padding:24px 30px 28px;font-size:47px;line-height:1.1;text-align:center;letter-spacing:-.04em}.cx i{position:absolute;width:15px;height:15px;border-radius:50%;background:var(--ac);margin:-8px 0 0 -8px}.pe{font-size:21px;letter-spacing:.06em;opacity:.85}.movimento .t{font-size:48px;line-height:1.25;letter-spacing:-.03em}`,
 h:()=>cenas('-mov')+tom()+`<div class="ab" style="left:0;top:0;width:6480px;height:1350px;background:repeating-linear-gradient(0deg,transparent 0 90px,color-mix(in srgb,var(--ac2) 9%,transparent) 96px 99px,transparent 104px 170px);filter:blur(3px);opacity:.6"></div>`+baixo(900)+alto(500,.45)
  +mulher()+esc(0,'background:linear-gradient(transparent 50%,var(--bg) 92%)')
  +A(0,0,806,W,'<b>Eu tenho</b> só <u>quatro</u>','p','text-align:center')+A(0,75,850,0,bl('filhos',930))+A(0,250,1070,0,'e zero manual','sc','font-size:150px;transform:rotate(-4deg)')
  +A(1,96,130,0,'<b>Prazer,</b> eu sou a','p')+A(1,80,180,0,bl('Luiza',900))+A(1,170,500,0,'mãe e corretora','sc','font-size:150px;transform:rotate(-4deg)')+cx(BIO,1,96,860,640)
  +obj('tenis-solto',1900,860,700,{r:-9,st:'filter:drop-shadow(-60px 0 26px rgba(0,0,0,.45)) brightness(.95);'})
  +A(2,96,130,0,'<b>Quatro pares</b> de tênis <u>na</u>','p')+A(2,80,180,0,bl('porta',900))+A(2,260,520,0,'e a reunião?','sc','font-size:160px;transform:rotate(-4deg)')+cx('Já começou. <b>E eu também.</b>',2,300,800,620)
  +obj('carrinho',2860,970,740,{r:-3,st:'filter:drop-shadow(-60px 0 26px rgba(0,0,0,.45)) brightness(.95);'})
  +A(3,96,130,0,'<b>Eu não dou</b> conta <u>de</u>','p')+A(3,80,180,0,bl('tudo',900))+A(3,300,580,0,'e tudo bem','sc','font-size:170px;transform:rotate(-4deg)')+cx('Eu escolho <b>o que vem primeiro.</b>',3,340,830,600)
  +obj('caneca',4140,1060,350,{r:-10,fx:-1})
  +A(4,96,130,0,'<b>Por aqui</b> você <u>vai</u>','p')+A(4,80,175,0,bl('ver',620))+LIST.map((l,i)=>A(4,96,600+i*112,0,`<b>${l[0]}</b> ${l[1]}`,'t')).join('')
  +obj('urso',5170,820,470,{r:-7})
  +A(5,96,130,0,'<b>E na sua casa,</b> <u>quem</u>','p')+A(5,80,190,0,bl('manda?',900))+A(5,250,500,0,'me conta aqui','sc','font-size:140px;transform:rotate(-4deg)')+cx('Nos comentários, <b>sem julgamento.</b>',5,390,810,560)+[0,1,2,3,4,5].map(pe).join('')+grao};
}
module.exports={E};
