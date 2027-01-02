import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p/'marca').is_dir())
sys.path.insert(0, str(raiz/'.claude/skills/artes-instagram/scripts'))
from gestos import *
AQUI = pathlib.Path(__file__).resolve().parent
f=Faixa(3,[PS,RU,GO])
# A cena: poltrona gigante, pessoa torta (imagem)
f.ret(X(1),1130,W,220,CO); f.texto(X(1)+A,100,'Dormir<br>torto é<br>direito',150,TE,lh=1)
f.ret(X(1)+150,700,1100,420,TE,90,so=1); f.ret(X(1)+230,520,330,520,RU,110,so=1); f.ret(X(1)+120,800,190,380,DD,80,so=1)
figura(f,'pessoa-dormindo.png',X(1)+330,560,720,520)
# B cartao de embarque
f.texto(X(2)+A,96,'Quem dorme<br>na poltrona?',142,OF,lh=1)
def cartao(g):
    g.ret(0,0,1200,760,OF); g.ret(0,0,1200,130,DD); g.texto(50,42,'CARTÃO DO ACOMPANHANTE',40,GO,700,ls=.08)
    g.icone('armchair',330,430,520,TE); g.texto(640,190,'POLTRONA',34,RU,700,ls=.12); g.texto(630,230,'1A',300,DD); g.texto(640,590,'ao lado do leito',44,TX,500,'poppins')
g=copia(f); girado(g,X(2)+600,930,1200,760,8,cartao); f.im.paste(g.im.crop((X(2),0,X(3),H)),(X(2),0))
# C cadeiras
f.texto(X(3)+A,96,'Puxa uma<br>cadeira',190,TE,lh=.98); f.texto(X(3)+A,500,'No hospital, ela é sua por lei',50,DD,600,'poppins')
for x,y,s,c in ((170,1120,420,RU),(520,1080,560,DD),(930,1130,470,TE)): f.icone('chair',X(3)+x,y,s,c,so=3)
S = Image.new('RGB', (3360, 1430), OF)
for i in range(3): S.paste(f.im.crop((i*W, 0, (i+1)*W, H)), (40+i*1110, 40))
S.resize((1680, 715), Image.LANCZOS).save(AQUI.parent/'tres-capas.jpg', quality=90)
