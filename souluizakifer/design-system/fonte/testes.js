// node testes.js [tema] -> ../testes-assinatura/<tema>/01.jpg... ou ../../<mes>/<tema>/ quando o post tem `mes`
// Estilo Assinatura, Ouro e verde. Estrutura igual à da Kifer Saúde: margem de 96, rótulo e
// numeração na mesma altura, título + explicação + componente em cada lâmina, chamada no fim.
// O texto fica em fluxo (nunca solto por coordenada) e mora em papel, cartão ou balão.
// Textos de exemplo, a revisar com a Luiza.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const {base}=require('./base.js'),W=1080,FONTES=['Playfair Display','Poppins'];
const fam='family=Playfair+Display:ital,wght@0,900;1,400;1,900&family=Poppins:wght@400;600;700;800';
// Título em Playfair itálico. Ênfase é exceção: <strong> (itálico black) só na palavra que carrega o post; <b> reto black só em número
const img=(f,x,y,w,st='')=>`<img class="ab" src="${f}" style="left:${x}px;top:${y}px;width:${w}px;${st}">`;
const obj=(f,x,y,w,r=0)=>`<img class="ab ob" src="${f}.png" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg)">`;
const cena=(f,x,w,x1=0,x2=0,br=1)=>img(f+'.jpg',x,0,w,`filter:brightness(${br});${x2?`-webkit-mask-image:linear-gradient(90deg,transparent ${x1-x}px,#000 ${x2-x}px)`:''}`);
const lam=(n,tot,rot,corpo,c='')=>`<section class="sl ${c}" style="left:${n*W}px"><div class="top">${n?AT:`<span>${rot}</span>`}${n?`<span>0${n+1} / 0${tot}</span>`:AT}</div>${corpo}</section>`;
const cta=(a,b)=>`<div class="cta"><div><b>${a}</b><span>${b}</span></div></div>`;
const AT='<span class="at">@souluizakifer</span>'; // marca d'água: a Luiza não tem logo
const arraste='<div class="arr">arraste →</div>';
const papel=(rot,h,b,comp,pe='')=>`<div class="papel"><div class="rot">${rot}</div><div class="h">${h}</div><p class="b">${b}</p>${comp}${pe?`<p class="pe">${pe}</p>`:''}</div>`;
const P={
 // Mesa vista de cima: os combinados são papéis em cima da toalha; o escritório vira jantar.
 'trabalho-em-casal':{n:5,h:()=>'<div class="ouro">'+img('pan-toalha-ouro.jpg',0,0,3150)+img('pan-toalha-ouro.jpg',3150,0,3150,'transform:scaleX(-1)')
  +'<div class="ab costura"></div>'
  +'<div class="ab clareia"></div>'+obj('cima-relogio',250,490,930)+obj('cima-garfo',672,578,86)+obj('cima-faca',691,945,48,180)+'<div class="ab pino"></div>'+obj('cima-cafe',1995,1070,330)+obj('cima-vela',3080,1030,320)+obj('cima-prato',4060,1050,520)
  +lam(0,5,'TRABALHO EM CASAL',`<div class="h" style="font-size:148px;line-height:.96;margin-top:-26px">Sócios<br>até as <strong>18h.</strong></div>`)
  +lam(1,5,'',papel('COMBINADO 1','Cada um<br>decide uma parte','Decidam antes de quem é a palavra final em cada assunto.',`<table class="tb"><tr><th></th><th>EU</th><th>VOCÊ</th></tr>${['Dinheiro','Clientes','Equipe','Casa'].map(t=>`<tr><td>${t}</td><td><i></i></td><td><i></i></td></tr>`).join('')}</table>`))
  +lam(2,5,'',papel('COMBINADO 2','Reunião tem<br>hora para acabar','Passou do horário, o assunto vai para a lista de amanhã.',`<ul class="ck">${['Aquela planilha','O cliente que não respondeu','A ideia que surgiu no banho'].map(t=>`<li><i></i>${t}</li>`).join('')}</ul>`))
  +lam(3,5,'',papel('COMBINADO 3','Na mesa,<br>só a família','Celular virado e notebook fechado até o fim do jantar.',`<dl class="mn2">${[['Entrada','como foi o seu dia'],['Prato','conversa sem planilha'],['Sobremesa','ninguém fala de meta']].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`))
  +lam(4,5,'',`<div class="h g">Qual desses<br>falta aí na<br>sua casa?</div><p class="b m">Me conta nos comentários. E se vocês têm um quarto combinado, eu quero saber.</p>${cta('Manda para o seu sócio','ou para quem divide a casa e o CNPJ')}`)+'</div>'},
 // Varal: cada informação é um cartão preso por pregador, entre as roupinhas do bebê.
 'bebe-no-plano':{n:6,h:()=>{
  const cartao=(n,rot,h,b,comp,pe)=>lam(n,6,'',papel(rot,h,b,comp,pe),'varal')+[210,800].map(x=>img('pregador.png',n*W+x,146,37)).join('');
  return img('pan-jardim.jpg',0,-700,6480,'')+'<div class="ab" style="left:0;top:0;width:6480px;height:1350px;background:linear-gradient(rgba(20,24,12,.72),rgba(20,24,12,.3) 26%,rgba(16,20,10,.78))"></div>'
  +'<svg class="ab" style="left:0;top:0" width="6480" height="1350" fill="none"><path d="M0 206 Q540 226 1080 206T2160 206T3240 206T4320 206T5400 206T6480 206" stroke="#7d5a34" stroke-width="10"/><path d="M0 204 Q540 224 1080 204T2160 204T3240 204T4320 204T5400 204T6480 204" stroke="#d9b98a" stroke-width="5" stroke-dasharray="9 5"/></svg>'
  +obj('varal-body-liso',-100,150,1270)+obj('varal-meias',2068,176,184)+obj('varal-gorro',3140,176,200)+obj('varal-calca',4175,172,290)+obj('varal-casaco',5330,172,440)+obj('varal-body',5960,172,320)
  +lam(0,6,'PLANO DE SAÚDE',`<div class="ab peito"><div class="h">O bebê<br>nasceu.<br><strong>O prazo<br>também.</strong></div><p>${arraste.replace('arraste','30 dias para o plano')}</p></div>`)
  +cartao(1,'O PRAZO','<b class="num">30</b> dias','É o tempo para incluir o bebê como dependente <b>sem cumprir carência</b>.',`<div class="dias">${Array.from({length:30},(_,i)=>`<i class="${i==29?'u':''}">${i+1}</i>`).join('')}</div>`,'O prazo conta a partir do nascimento.')
  +cartao(2,'O QUE SEPARAR','Três documentos','Com eles na mão, o pedido anda mais rápido.',`<ol class="ls">${[['Certidão de nascimento','do bebê'],['CPF','do bebê'],['Carteirinha','do titular do plano']].map(([a,b],i)=>`<li><i>${i+1}</i><div><b>${a}</b><span>${b}</span></div></li>`).join('')}</ol>`,'A operadora pode pedir outros.')
  +cartao(3,'DEPOIS DO DIA 30','Perdeu o prazo?','Ainda dá para pedir a inclusão, mas muda a regra.','<div class="dois"><div><small>ATÉ 30 DIAS</small><b>Sem carência</b><span>usa o plano desde a inclusão</span></div><div class="v"><small>DEPOIS</small><b>Com carência</b><span>o bebê pode ter que esperar</span></div></div>','Guarde sempre o protocolo do pedido.')
  +cartao(4,'ANTES DE CONTAR COM ISSO','Confira<br>o contrato','A isenção depende destes pontos.',`<ol class="ls">${[['Cobertura de parto','o plano precisa ter obstetrícia'],['Carência do titular','já cumprida por quem é o titular'],['Adoção','o prazo conta a partir dela']].map(([a,b])=>`<li><i>✓</i><div><b>${a}</b><span>${b}</span></div></li>`).join('')}</ol>`,'Conforme a Lei 9.656/98, art. 12.')
  +lam(5,6,'',`<div class="fim"><div class="h g">Tem bebê<br>a caminho?</div><p class="b m"><b>Salva este post agora.</b> No dia do parto, ninguém lembra de prazo.</p>${cta('Me chama no direct','eu confiro o seu contrato com você')}</div>`)}},
 // A culpa é um contato: tela bloqueada, conversa e bloqueio.
 'culpa':{n:5,h:()=>{
  const av='<i class="av">C</i>',cab=n=>`<div class="ab cab" style="left:${n*W}px">${av}<div><b>Culpa</b><span>online desde que você virou mãe</span></div><em>0${n+1} / 05</em></div>`;
  const conv=(n,l)=>cab(n)+`<div class="sl conv" style="left:${n*W}px">${l.map(([q,t,h])=>q=='s'?`<div class="sis">${t}</div>`:`<div class="bal ${q}">${t}<small>${h}</small></div>`).join('')}</div>`;
  const not=(t,h)=>`<div class="not">${av}<div><b>Culpa</b><span>${t}</span></div><em>${h}</em></div>`;
  return cena('pan-cama-noite',0,3150,0,0,1.5)+cena('pan-cama-manha',2250,3150,2250,2760,1.15)+'<div class="ab sol"></div>'+[1,2,3].map(n=>`<div class="ab pe-at" style="left:${n*W}px">${AT}</div>`).join('')
  +`<div class="ab luz"></div><div class="ab fone"><div class="lock"><p>quarta-feira, de madrugada</p><div class="hora">03:07</div>${not('Trabalhou até tarde hoje.','agora')}${not('Tá acordada?','agora')}<div class="h">Ela só escreve<br>de madrugada.</div>${AT}</div></div>`
  +conv(1,[['c','tá acordada?','03:07'],['c','vi que você trabalhou até tarde','03:07'],['e','Trabalhei.','03:08'],['c','e a lancheira, foi com o quê?','03:09'],['e','Com o que tinha em casa.','03:10']])
  +conv(2,[['c','todo mundo foi<br>na apresentação','03:26'],['e','Eu estava em reunião.<br>Vi o vídeo depois.','03:28'],['c','não é a mesma coisa','03:28'],['c','todo mundo foi','03:29']])
  +conv(3,[['c','você podia ter feito mais','05:52'],['e','Hoje eu fiz o que dava.','06:14'],['e','<b>E deu.</b>','06:15'],['s','Você bloqueou este contato']])
  +lam(4,5,'',`<div class="h xg">Bom dia,<br>mãe.</div><p class="b m">Se ela também te escreveu essa noite, você não foi a única acordada.</p>${cta('Manda para outra mãe','ela deve ter recebido também')}`,'dia')}},
 'post-descanso':{n:1,h:()=>img('porta.jpg',-145,-60,1350,'filter:brightness(1.1)')+`<div class="ab tag"><p style="font-size:27px;letter-spacing:.16em;font-weight:800">NÃO PERTURBE</p><p class="pf" style="font-size:164px;font-weight:900;margin:14px 0 0 -10px">mãe</p><p style="font-size:37px;letter-spacing:-.01em;margin-top:18px;white-space:nowrap">em manutenção</p><hr><p style="font-size:31px;line-height:1.4">Volto assim que<br>o episódio acabar.</p><hr><p class="at" style="color:#8A5F1C;font-size:32px">@souluizakifer</p></div>`},
 'story-cafe':{n:1,alt:1920,h:()=>img('xicara.jpg',0,0,1080,'filter:brightness(1.12)')
  +`<svg class="ab" style="left:0;top:0" width="1080" height="1920"><path id="b" fill="none" d="M519 543m-300 0a300 300 0 1 1 600 0a300 300 0 1 1 -600 0"/><text font-family="Poppins" font-weight="700" font-size="32" fill="#C9A25C" textLength="1878" lengthAdjust="spacing"><textPath href="#b">ESQUENTEI · ESQUECI · ESQUENTEI DE NOVO · ESQUECI DE NOVO · </textPath></text></svg>`
  +`<div class="ab" style="left:219px;top:425px;width:600px;text-align:center"><div class="pf" style="font-size:116px;font-weight:900">de novo?</div><p style="font-size:36px;margin:22px 0 0">o café, no caso</p></div><div class="ab" style="left:96px;top:1100px;width:888px;text-align:center"><div class="pf" style="font-size:92px;line-height:1.06">Em qual esquentada<br>você está hoje?</div></div><div class="ab" style="left:0;top:1590px;width:1080px;text-align:center;font-size:34px">${AT}</div>`},
 // Janeiro de 2027. Cada chave do molho abre um papel da Luiza; as etiquetas pendem do teto.
 'prazer-luiza':{mes:'2027-01',n:6,h:()=>{
  const et=(n,...a)=>lam(n,6,'',`<i class="cordao"></i>${papel(...a)}`);
  const li=l=>`<ul class="ck">${l.map(([t,x])=>`<li><i>${x?'✓':''}</i>${t}</li>`).join('')}</ul>`;
  return '<div class="ouro chv">'+img('pan-parede.jpg',0,0,3240)+img('pan-parede.jpg',3240,0,3240,'transform:scaleX(-1)')
  +obj('chaves-argola',-128,166,1400)+obj('chave-casa',2045,905,225,-78)+obj('chave-aco',3135,930,205,-104)+obj('chave-carro',4215,900,212,-72)+obj('chave-antiga',5300,915,205,-100)
  +lam(0,6,'MUITO PRAZER','')+`<div class="ab aro"><div class="h">Prazer,<br><strong>Luiza.</strong></div><p>Estas são as<br>minhas chaves.</p></div>`
  +et(1,'A DE CASA','Aqui eu<br>sou mãe','É o cargo com mais reunião e menos pauta.',li([['Quem viu o meu tênis?'],['O que tem para jantar?'],['Só mais cinco minutos']]))
  +et(2,'A DO ESCRITÓRIO','Aqui eu<br>sou sócia','Na Kifer Saúde, ajudo famílias a escolher o plano.',li([['Ouvir a família',1],['Comparar as opções',1],['Explicar sem enrolar',1]]))
  +et(3,'A DO CARRO','Aqui é o meu<br>meio do caminho','Entre a escola e o escritório, eu troco de turno.',`<div class="dois"><div class="v"><small>NA FRENTE</small><b>A bolsa</b><span>e o notebook</span></div><div class="v"><small>ATRÁS</small><b>Migalhas</b><span>e um pé de meia</span></div></div>`)
  +et(4,'A OUTRA','Esta ninguém<br>sabe de onde é','Toda casa tem uma. A minha também.',li([['Portão antigo'],['Cadeado que sumiu'],['Melhor guardar',1]]))
  +lam(5,6,'',`<div class="h" style="font-size:166px">Pode entrar,<br>a casa é sua</div><p class="b m">Por aqui tem trabalho, filhos e a parte que não sai bonita na foto.</p>${cta('Me segue por aqui','e me conta qual chave pesa mais')}`)+'</div>'}},
 // Post único: o almoço mora em cima do teclado.
 'almocar-sentada':{mes:'2027-01',n:1,h:()=>img('sanduiche.jpg',0,-1130,1080,'transform:scaleY(-1)')+img('sanduiche.jpg',0,220,1080)+'<div class="ab topo"></div>'
  +lam(0,1,'META DE 2027',`<div class="h" style="font-size:158px;line-height:.96;margin-top:-20px">Almoçar<br><strong>sentada.</strong></div><p class="b" style="margin-top:24px">Se der, com a comida quente.</p>`)},
 // Praia vista de cima, e o mar chega no último slide. Um objeto de piscina ou praia por lâmina, com o texto dentro.
 'ferias-escolares':{mes:'2027-01',n:5,h:()=>{
  const t=(n,c,h)=>lam(n,5,'','')+`<div class="ab den ${c}" style="left:${n*W}px">${h}</div>`;
  return '<svg width="0" height="0" style="position:absolute"><filter id="riscado" x="-5%" y="-10%" width="110%" height="125%" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius=".7" result="g"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="g" in2="n" scale="3.5" result="f"/><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .16  0 0 0 0 .05  .7 .7 0 0 -.3"/><feComposite in2="f" operator="in" result="grao"/><feFlood flood-color="#7E4D1B" flood-opacity=".86"/><feComposite in2="f" operator="in" result="fundo"/><feOffset in="f" dx="3" dy="4"/><feGaussianBlur stdDeviation="2.5" result="o"/><feFlood flood-color="#3A1F08" flood-opacity=".8"/><feComposite in2="o" operator="out"/><feComposite in2="f" operator="in" result="dentro"/><feOffset in="f" dx="2" dy="3"/><feGaussianBlur stdDeviation="1.6" result="p"/><feFlood flood-color="#FFF3D2" flood-opacity=".85"/><feComposite in2="p" operator="in" result="borda"/><feMerge><feMergeNode in="borda"/><feMergeNode in="fundo"/><feMergeNode in="grao"/><feMergeNode in="dentro"/></feMerge></filter></svg><div class="ferias">'+img('praia.jpg',0,0,5400)
  +obj('g-boia',-50,185,1240)
  +obj('g-lancheira',1255,175,810)+obj('pc-bola',1985,1000,360)
  +obj('g-vermelha',2235,205,1060)+obj('g-verde',2235,745,1060)
  +obj('g-toalha',3400,175,800)+obj('g-boia',4165,985,900,20)
  +lam(0,5,'JANEIRO','')+`<div class="ab furo"><div class="h">As férias<br>são só<br><strong>deles</strong></div><p>Três combinados para trabalhar<br>com criança em casa</p></div>`
  +t(1,'lan',`<div class="rot">COMBINADO 1</div><div class="h">Lanche<br>antes da<br>reunião</div><p>Deixe ao alcance deles. A fome sempre chega quando você abre o microfone.</p>`)
  +t(2,'ban',`<div class="v"><div class="rot">COMBINADO 2, BANDEIRA NA PORTA</div><div class="h">Vermelha,<br>agora não</div></div><div class="v"><div class="h">Verde,<br>pode entrar</div><p>Até quem ainda não lê entende.</p></div>`)
  +t(3,'toa',`<div class="rot">COMBINADO 3</div><div class="h">Uma hora<br>só deles</div><p>Marcada na agenda e com o celular longe. Fica mais fácil esperar quando eles sabem que a vez deles vem.</p>`)
  +lam(4,5,'',`<div class="h xg">E na sua casa?</div><p class="b m">Qual combinado salva o seu dia de trabalho nas férias?</p>${cta('Conta nos comentários','outra mãe vai usar amanhã')}`,'cr')+'</div>'}}
};
const css=`.fx{font-family:Poppins;color:#F6EBD2}.pf,.h{font-family:'Playfair Display';font-style:italic;font-weight:400;letter-spacing:-.03em;line-height:1.02;font-variant-numeric:lining-nums}p{margin:0}.h b{font-weight:900;font-style:normal}.h strong{font-weight:900}.num{font-size:1.7em;line-height:.8;letter-spacing:-.05em}
.fx .ob{position:absolute;filter:drop-shadow(0 16px 20px rgba(0,0,0,.45)) brightness(.95)}
.sl{position:absolute;top:0;width:1080px;height:1350px;padding:96px;display:flex;flex-direction:column;align-items:flex-start}
.top{display:flex;justify-content:space-between;width:100%;font-size:24px;font-weight:700;letter-spacing:.14em;line-height:30px;color:#E2C182;margin-bottom:64px}
.h{font-size:104px;text-wrap:balance}.h.g{font-size:136px}.h.xg{font-size:178px;letter-spacing:-.045em;line-height:.98}
.b{font-size:38px;line-height:1.42;margin-top:28px;text-wrap:pretty}.b.m{max-width:800px;margin-top:36px}
.arr{font-size:28px;font-weight:700;margin-top:44px;color:#E2C182}
.papel{background:linear-gradient(160deg,#FBF1DC,#EFDFC0);color:#17301F;width:888px;padding:60px 64px 56px;box-shadow:0 30px 60px rgba(0,0,0,.42);border-radius:6px}.papel .h{font-size:100px;margin-top:22px}.papel .b{color:#3A3A28}
.rot{font-size:24px;font-weight:700;letter-spacing:.14em;color:#8A5F1C}.pe{font-size:27px;line-height:1.4;margin-top:32px;color:#6B5A36}
.costura{left:0;top:1150px;width:5400px;border-top:6px dashed #C9A25C;opacity:.75}
.tb{color:inherit;line-height:1.2;width:100%;border-collapse:collapse;margin-top:36px;font-size:38px;font-weight:700}.tb th{font-size:24px;letter-spacing:.14em;color:#8A5F1C;padding-bottom:12px;width:150px}.tb th:first-child{width:auto}.tb td{border-top:2px solid #D9C49A;padding:15px 0;text-align:center}.tb td:first-child{text-align:left}.tb i,.ck i{display:inline-block;width:44px;height:44px;border:4px solid #1D3B2E;border-radius:8px;vertical-align:middle}
.ck{list-style:none;margin:36px 0 0;padding:0;font-size:38px;font-weight:700}.ck li{display:flex;gap:28px;align-items:center;border-top:2px solid #D9C49A;padding:24px 0}.ck i{flex:none}
.mn2{margin:36px 0 0}.mn2 div{display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid #D9C49A;padding:20px 0}.mn2 dt{font-family:'Playfair Display';font-style:italic;font-size:52px}.mn2 dd{margin:0;font-size:33px}
.cta{display:flex;align-items:center;gap:30px;background:#1D3B2E;color:#F6EBD2;width:888px;padding:36px 48px;border-radius:14px;margin-top:52px;box-shadow:0 20px 46px rgba(0,0,0,.35);border:2px solid rgba(201,162,92,.55)}.cta b{display:block;font-size:40px;line-height:1.25}.cta span{font-size:30px;line-height:1.35}
.varal .papel{margin-top:44px;padding-top:96px}.varal .papel .h{font-size:108px}.fim{margin-top:auto;width:100%}.fim .arr{margin-bottom:0}
.dias{display:grid;grid-template-columns:repeat(10,1fr);gap:12px;margin-top:40px}.dias i{aspect-ratio:1;border-radius:50%;background:#1D3B2E;color:#F6EBD2;font:700 24px/64px Poppins;text-align:center}.dias .u{background:#C9A25C;color:#17301F}
.ls{list-style:none;margin:36px 0 0;padding:0}.ls li{display:flex;gap:28px;align-items:center;border-top:2px solid #D9C49A;padding:20px 0}.ls i{flex:none;width:64px;height:64px;border-radius:50%;background:#1D3B2E;color:#F6EBD2;font:700 30px/64px Poppins;text-align:center}.ls b{display:block;font-size:38px;line-height:1.25}.ls span{font-size:30px;line-height:1.35;color:#4A4630}
.dois{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px}.dois>div{background:#1D3B2E;color:#F6EBD2;padding:34px 32px;border-radius:12px;border:3px solid #1D3B2E}.dois small{display:block;font-size:22px;font-weight:700;letter-spacing:.12em;color:#E2C182}.dois b{display:block;white-space:nowrap;font-size:38px;line-height:1.15;margin:16px 0 12px}.dois span{font-size:29px;line-height:1.35;display:block}.dois .v{background:none;color:#17301F}.dois .v small{color:#8A5F1C}
.av{flex:none;width:92px;height:92px;border-radius:50%;background:#C9A25C;color:#17301F;font:italic 900 52px/86px 'Playfair Display';text-align:center;padding-right:4px}
.cab{top:0;width:1080px;height:216px;padding:72px 96px 0;display:flex;gap:26px;align-items:center;background:rgba(6,18,12,.9);padding-bottom:24px;border-bottom:2px solid rgba(201,162,92,.4)}.cab b{display:block;font-size:42px;line-height:1.2}.cab span{font-size:27px;color:#E2C182}.cab em{margin-left:auto;align-self:flex-start;font:700 24px/30px Poppins;letter-spacing:.14em;color:#E2C182;margin-top:8px}
.conv{padding-top:268px;gap:24px}.bal{white-space:nowrap;padding:28px 38px 22px;border-radius:36px;font-size:44px;line-height:1.28;box-shadow:0 12px 30px rgba(0,0,0,.35)}.bal small{display:block;font-size:22px;text-align:right;margin-top:6px;opacity:.75}.bal.c{background:#F6EBD2;color:#17201A;border-bottom-left-radius:8px;font-family:'Playfair Display';font-style:italic;font-size:58px;line-height:1.08;letter-spacing:-.03em}.bal.c small{font-family:Poppins;font-style:normal;letter-spacing:0}.bal.e{align-self:flex-end;background:#2B6B4C;color:#fff;border-bottom-right-radius:8px}
.sis{align-self:center;background:rgba(6,18,12,.82);border-radius:40px;padding:20px 44px;font-size:32px;margin-top:20px}
.lock{align-items:center;text-align:center}.lock>p{font-size:34px}.hora{font:italic 400 290px/1 'Playfair Display';letter-spacing:-.045em;margin:4px 0 44px;font-variant-numeric:lining-nums}.not{display:flex;gap:28px;align-items:center;width:888px;background:rgba(246,235,210,.94);color:#17201A;border-radius:32px;padding:26px 34px;margin-bottom:20px;text-align:left}.not b{display:block;font-size:32px}.not span{font-size:34px;line-height:1.3}.not em{margin-left:auto;align-self:flex-start;font-style:normal;font-size:24px;white-space:nowrap;color:#5d5a48}.lock .h{font-size:108px;margin-top:64px}
.sol{left:4000px;top:0;width:1400px;height:1350px;background:linear-gradient(90deg,transparent,rgba(243,196,104,.86) 24%);-webkit-mask-image:linear-gradient(#000 62%,rgba(0,0,0,.35))}.dia .top{color:#5A3C0C}.dia .h,.dia .b{color:#17301F}
.ouro .top,.ouro .at{color:#3B2A06}.ouro .sl{color:#17301F}.ouro .costura{border-color:#1D3B2E}
.clareia{left:1500px;top:0;width:3300px;height:1350px;background:linear-gradient(90deg,transparent,rgba(175,112,8,.62) 50%,transparent);mix-blend-mode:screen}
.pino{left:680px;top:920px;width:70px;height:70px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f0d79c,#b98a3c 60%,#7d5820);box-shadow:0 6px 12px rgba(0,0,0,.4)}
.peito{left:255px;top:432px;width:560px;text-align:center;color:#1D3B2E}.peito .h{font-size:138px;line-height:.98}.peito .arr{color:#8A5F1C;margin-top:34px}
.luz{left:-300px;top:-100px;width:1900px;height:1600px;background:radial-gradient(closest-side,rgba(120,220,180,.42),transparent)}
.fone{left:140px;top:120px;width:840px;height:1560px;border-radius:112px;transform:rotate(-6deg);background:linear-gradient(120deg,#d9b777,#6e5426 30%,#c9a25c 60%,#574118);padding:9px;box-shadow:0 50px 90px rgba(0,0,0,.7),0 0 120px rgba(150,240,200,.22)}
.fone .lock{height:100%;border-radius:104px;border:17px solid #050906;padding:104px 34px 0;display:flex;flex-direction:column;background:linear-gradient(170deg,#2E7A5B,#12402E 45%,#08201A);position:relative}.fone .lock:before{content:'';position:absolute;top:30px;left:50%;margin-left:-105px;width:210px;height:54px;border-radius:30px;background:#050906}
.fone .lock>p{font-size:33px}.fone .hora{font-size:262px;margin:0 0 34px}.fone .not{width:100%;padding:22px 26px;gap:22px;margin-bottom:16px}.fone .not span{font-size:30px}.fone .lock .h{font-size:98px;margin:44px 0 40px}.fone .at{font-size:29px}
.chv .papel{background:linear-gradient(160deg,#24503D,#16332680),#173527;color:#F6EBD2;border-radius:44px;padding:104px 64px 56px;margin-top:18px;border:3px solid rgba(201,162,92,.6);position:relative}.chv .papel:before{content:'';position:absolute;left:50%;top:30px;width:52px;height:52px;margin-left:-26px;border-radius:50%;background:#B98B45;box-shadow:inset 0 0 0 11px #D9B777,inset 0 6px 10px 11px rgba(0,0,0,.45)}.chv .papel .b{color:#F6EBD2}.chv .rot{color:#E2C182}.chv .ck i{border-color:#C9A25C;color:#E2C182;font:700 32px/36px Poppins;text-align:center}.chv .ck li{border-color:rgba(201,162,92,.4)}.chv .dois .v{color:#F6EBD2;border-color:#C9A25C}.chv .dois .v small{color:#E2C182}
.cordao{position:absolute;left:535px;top:0;width:10px;height:260px;border-radius:5px;background:linear-gradient(90deg,#8a642c,#e0bd7d,#7d5820);z-index:2;box-shadow:6px 8px 10px rgba(0,0,0,.3)}
.aro{left:196px;top:300px;width:680px;text-align:center;color:#17301F}.aro .h{font-size:186px;line-height:.92}.aro p{font-size:38px;line-height:1.35;margin-top:30px}
.topo{left:0;top:0;width:1080px;height:760px;background:linear-gradient(rgba(10,30,21,.75),transparent)}
.den{width:1080px;top:0}.den .rot,.den .h,.den>p,.den ul,.nut{position:relative}.den>p{font-size:38px;line-height:1.4}.den .rot{font-size:28px}
.ferias .h{color:#17301F}.ferias .top,.ferias .at{color:#4A2A0C}.furo .h,.ferias .cr .h{filter:url(#riscado)}.ferias .furo p,.ferias .cr .m{color:#4A2A0C;font-weight:600}.ferias .b,.ferias .den>p{color:#17301F}
.furo{left:180px;top:462px;width:780px;text-align:center;color:#17301F}.furo .h{font-size:150px;line-height:1.1}.furo p{font-size:36px;line-height:1.4;margin-top:26px}
.lan{padding:415px 0 0 285px}.lan .rot{color:#5E4306}.lan .h{font-size:138px;margin:18px 0 30px}.lan>p{width:590px}
.ban .v{position:absolute;left:180px;top:285px;width:800px}.ban .v+.v{top:852px}.ferias .ban .h{color:#FBF1DC;font-size:120px;line-height:1}.ban .rot{color:#FFE9C4;margin-bottom:16px}.ban p{color:#FBF1DC;font-size:38px;margin-top:20px}
.toa{padding:430px 0 0 240px}.toa .rot{color:#6B4A14}.toa .h{font-size:138px;margin:18px 0 30px}.toa>p{width:620px}
.tag{left:328px;top:478px;width:388px;text-align:center;color:#1D3B2E}.tag hr{border:0;border-top:3px solid #C9A25C;width:120px;margin:44px auto}.at{font-family:Poppins;font-weight:600;letter-spacing:0;color:#E2C182}.top .at{font-size:27px}.pe-at{top:1240px;width:1080px;text-align:center;font-size:27px}.dia .at{color:inherit}`;
(async()=>{
 const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});
 await Promise.all(Object.entries(P).filter(([k])=>!process.argv[2]||k==process.argv[2]).map(async([k,a])=>{
  const H=a.alt||1350,p=await b.newPage({viewport:{width:a.n*W,height:H}}),tmp=path.join(__dirname,'fotos',`_${k}.html`);
  fs.writeFileSync(tmp,`<meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?${fam}&display=block"><style>${base}${css}.fx{width:${a.n*W}px;height:${H}px}</style><div class="fx">${a.h()}<div class="grao" style="opacity:.22"></div></div>`);
  try{await p.goto('file://'+tmp,{waitUntil:'load'});
  const erros=await p.evaluate(async([fs,H])=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));await document.fonts.ready;
   const er=[...fs.filter(f=>![...document.fonts].some(x=>x.family.replace(/"/g,'')==f&&x.status=='loaded')),...[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)];
   // mede cada texto pela tinta: margem de 90, pé de 60 e nada de objeto por cima de texto solto
   const obs=[...document.querySelectorAll('.ob:not([src*="body-liso"],[src*="argola"])')].map(o=>[o.src.split('/').pop(),o.getBoundingClientRect()]);
   const w=document.createTreeWalker(document.querySelector('.fx'),4);let t;while(t=w.nextNode()){if(!t.data.trim()||t.parentElement.closest('svg'))continue;if(/[—–]|:(?!\d)/.test(t.data))er.push('pontuação: '+t.data);const r=document.createRange();r.selectNodeContents(t);
    for(const q of r.getClientRects()){const i=Math.floor((q.left+q.right)/2/1080);if(q.left<i*1080+84||q.right>(i+1)*1080-88||q.bottom>H-60)er.push('margem: '+t.data);
     if(!t.parentElement.closest('.papel,.cta'))obs.forEach(([f,o])=>{if(!(f.startsWith('g-')&&f!='g-caneta.png')&&f!='bolsa.png'&&q.left<o.right-20&&q.right>o.left+20&&q.top<o.bottom-20&&q.bottom>o.top+20)er.push(f+' x '+t.data)})}}
   document.querySelectorAll('.fx,.fx *').forEach(e=>{const f=getComputedStyle(e).fontFamily.replace(/"/g,'');if(!fs.includes(f))er.push('fonte: '+f)});return [...new Set(er)]},[FONTES,H]);
  if(erros.length)console.log(k,'ATENÇÃO',erros);
  const dir=a.mes?path.join(__dirname,'../..',a.mes,k):path.join(__dirname,'..','testes-assinatura',k);fs.mkdirSync(dir,{recursive:true});
  for(let n=0;n<a.n;n++)await p.screenshot({path:path.join(dir,`0${n+1}.jpg`),type:'jpeg',quality:92,clip:{x:n*W,y:0,width:W,height:H}});
  console.log(k,'ok')}finally{fs.unlinkSync(tmp);await p.close()}}));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
