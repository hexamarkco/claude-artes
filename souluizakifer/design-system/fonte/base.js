// Fontes e CSS comuns a gerar.js e testes.js
const fam=['Inter+Tight:wght@400;500;700','Monsieur+La+Doulaise','Instrument+Sans:ital,wght@0,400;0,700;1,400;1,700','Playfair+Display:ital,wght@1,400;1,700','Instrument+Serif:ital@0;1','Figtree:wght@400;700','Pinyon+Script','Montserrat:wght@400;700','Mr+Dafoe'].map(f=>'family='+f).join('&');
const base=`*{box-sizing:border-box;margin:0}.fx{position:relative;width:6480px;height:1350px;overflow:hidden;color:var(--txt);background:var(--bg)}.ab{position:absolute}.fit{display:inline-block;white-space:nowrap}
.ft{position:absolute;top:0;height:1350px;overflow:hidden}.ft img{position:absolute;left:0}.tom{position:absolute;inset:0;background:var(--tom);mix-blend-mode:color;opacity:var(--f)}.rec{filter:brightness(.93) contrast(1.04) saturate(.9)}.ob{display:block;position:relative;filter:brightness(.88) saturate(.92)}
.sb{position:absolute;left:4%;right:4%;height:60px;background:radial-gradient(closest-side,rgba(0,0,0,.65),transparent)}.grao{position:absolute;inset:0;background:url(grao.png);opacity:.42;mix-blend-mode:overlay}`;
module.exports={fam,base};
