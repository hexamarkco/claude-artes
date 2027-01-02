"""Teste do acabamento, em uma cópia da capa B da Consulta de pijama. Não é a arte final. Gera o antes e depois da skill."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p/'marca').is_dir())
sys.path.insert(0, str(raiz/'.claude/skills/artes-instagram/scripts')); from gestos import *
F=str(raiz/'andamento/consulta-de-pijama/fonte/imagens')+'/'
f=Faixa(1,[PS]); f.imagem(0,0,W,H,F+'capa-b.png',(.5,.86))
ks_textura(f,1,1010,330,1150,TE,.045)
marca(f,A,84,50)
rotulo(f,W-A,82,'consulta por vídeo','video-camera',TE,OF,22,al='r')
f.texto(A,188,'O próximo',150,TE,300); f.texto(A,330,'é você',190,TE,800)
recado(f,690,372,'nem precisa<br>levantar',44,DD,5,'e')
b=Image.open(raiz/'andamento/consulta-de-pijama/capa-b.jpg'); S=Image.new('RGB',(2280,1430),OF); S.paste(b,(40,40)); S.paste(f.im,(1160,40)); S.resize((1368,858),Image.LANCZOS).save(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'acabamento.jpg'),quality=90)
