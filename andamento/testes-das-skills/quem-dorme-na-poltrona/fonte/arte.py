import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p/'marca').is_dir())
sys.path.insert(0, str(raiz/'.claude/skills/artes-instagram/scripts'))
from gestos import *
AQUI = pathlib.Path(__file__).resolve().parent
f=Faixa(6,[RU,CR,DD,GO,PS,TE])
# 1 e 2: o cartão gigante, inteiro, cruza o corte
f.texto(X(1)+A,96,'Quem dorme<br>na poltrona?',142,OF,lh=1)
def cartao(g):
    g.ret(0,0,1560,760,OF); g.ret(0,0,1560,130,DD); g.texto(70,42,'CARTÃO DO ACOMPANHANTE',40,GO,700,ls=.08)
    g.icone('armchair',310,440,480,TE); g.texto(610,200,'POLTRONA',34,RU,700,ls=.12); g.texto(600,240,'1A',300,DD); g.texto(610,600,'ao lado do leito',44,TX,500,'poppins')
    for y in range(170,740,38): g.circulo(1110,y,8,SD)
    g.icone('suitcase-rolling',1330,430,330,CL)
girado(f,X(1)+790,960,1560,760,8,cartao)
f.pagina(2,TE); f.texto(X(2)+A,170,'Criança não<br>viaja sozinha',116,DD,lh=1)
f.paragrafo(X(2)+560,520,'Um dos pais ou o responsável pode ficar o tempo todo, até na UTI.',440,38,TX)
f.texto(X(2)+560,800,'Vale até fazer<br>18 anos',54,TE,700,lh=1.1)
# 3: mapa de assentos, 60+ acende
f.pagina(3,GO); f.texto(X(3)+A,120,'60+',430,GO,lh=.95,ls=-.07)
f.paragrafo(X(3)+A,560,'Internado ou em observação, tem direito a companhia.',860,42,OF)
for l in range(3):
    for c in range(5): f.icone('armchair',X(3)+130+c*235,800+l*225,200,GO if (l,c)==(1,2) else '#4a2a1e')
# 4: etiquetas de bagagem, uma cruza
f.pagina(4,TE); f.texto(X(4)+A,170,'Também<br>embarca',132,DD,lh=1)
def etq(t,a,cor,tx):
    def d(g): g.ret(0,0,820,330,cor); g.circulo(70,165,26,GO); g.texto(140,62,t,58,tx,lh=1); g.paragrafo(140,62+58*(1+t.count('<br>'))+18,a,620,34,tx)
    return d
girado(f,X(4)+530,690,820,330,-4,etq('Pessoa com<br>deficiência','Acompanhante ou atendente pessoal.',TE,OF))
girado(f,X(4)+720,1080,820,330,5,etq('Mulher','Em consulta, exame e procedimento, no público e no particular.',OF,DD))
# 5: o carimbo gigante, e a resposta
f.pagina(5,TE); f.texto(X(5)+330,170,'Disseram<br>que não?',116,DD,lh=1)
f.ret(X(5)+330,800,660,440,OF,36)
f.paragrafo(X(5)+380,960,'Para pessoa idosa ou com deficiência, a recusa precisa ser justificada por escrito.',560,40,TX)
placa(f,X(5)+590,660,'NEGADO',168,OF,RU,9,800,.3)
fechamento(f,'Com quem você<br>dividiria a<br>poltrona?','Marca quem ronca baixo.','Ficou com dúvida no plano?','Embarque imediato')
f.salvar(AQUI.parent); f.im.resize((2592, 540), Image.LANCZOS).save(AQUI.parent/'tira.jpg', quality=90)
