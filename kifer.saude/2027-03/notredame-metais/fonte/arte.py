from PIL import Image, ImageDraw, ImageFont, ImageOps
import math,os
from pathlib import Path
FONTE=Path(__file__).resolve().parent
RAIZ=next(p for p in FONTE.parents if (p/'marca'/'fontes').is_dir())
W,H=1080,1350; T='#872d13'; R='#b04a24'; C='#d9774a'; G='#e9c27a'; P='#f0cfc0'; K='#c98a63'; B='#e6d2ba'; CR='#f2ebe3'; O='#fbf6ef'; D='#2e1a11'; TX='#4a2a1e'
im=Image.new('RGB',(W*6,H),CR);d=ImageDraw.Draw(im)
sora={w:str(RAIZ/'marca'/'fontes'/f'Sora-{w}.ttf') for w in [400,600,800]};poppins=str(FONTE/'fontes'/'Poppins-400-render.ttf')
def text(i,x,y,s,sz,c,w=800,p=False,t=None,align='l'):
 f=ImageFont.truetype(poppins if p else sora[w],sz);t=(0 if p else -.055*sz) if t is None else t
 width=sum(f.getlength(ch)+t for ch in s)
 xx=i*W+x-(width/2 if align=='c' else width if align=='r' else 0)
 for ch in s:d.text((xx,y+round(sz*.82)),ch,font=f,fill=c,anchor='ls');xx+=f.getlength(ch)+t
 if xx>(i+1)*W-25:print('overflow',i,s,xx-i*W)
def box(i,x,y,w,h,c,r=0,outline=None,width=1):
 d.rounded_rectangle((i*W+x,y,i*W+x+w,y+h),radius=r,fill=c,outline=outline,width=width)
def poly(i,pts,c):d.polygon([(i*W+int(x),int(y))for x,y in pts],fill=c)
def line(i,pts,c,w=2):d.line([(i*W+x,y)for x,y in pts],fill=c,width=w,joint='curve')
def circ(i,x,y,r,c,outline=None,width=1):d.ellipse((i*W+x-r,y-r,i*W+x+r,y+r),fill=c,outline=outline,width=width)
def page(i,col):text(i,986,98,f'{i+1:02} / 06',24,col,600,t=1.6,align='r')
def small(i,x,y,s,c):text(i,x,y,s,25,c,600,t=1.6)
def paras(i,x,y,ss,sz,c):
 for j,s in enumerate(ss):text(i,x,y+j*sz*1.42,s,sz,c,400,p=True)
def fit(src,w,h,center=(.5,.5)):
 return ImageOps.fit(src.convert('RGB'),(w,h),Image.Resampling.LANCZOS,centering=center)
def photo(i,x,y,w,h,src,center=(.5,.5),radius=0):
 if radius:
  mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=radius,fill=255)
  im.paste(fit(src,w,h,center),(i*W+x,y),mask)
 else:im.paste(fit(src,w,h,center),(i*W+x,y))
def postcard(i,x,y,w,h,src,angle=0):
 card=Image.new('RGB',(w+26,h+58),O);card.paste(fit(src,w,h),(13,13));card=card.convert('RGBA').rotate(angle,resample=Image.Resampling.BICUBIC,expand=True)
 im.paste(card,(i*W+x,y),card)
# backgrounds
for i,col in enumerate([T,CR,T,CR,B,T]):box(i,0,0,W,H,col)
# cover is generated separately and composited at full bleed. no page counter.
cover=Image.open(FONTE/'imagens'/'capa.webp')
photo(0,0,0,W,H,cover)
if True:
 # actual printed cover headline on the large sheet
 small(0,170,185,'NOTREDAME SAÚDE',T)
 line(0,[(170,231),(865,231)],K,3)
 text(0,168,268,'Prata,',139,T)
 text(0,168,409,'Ouro',139,T)
 text(0,550,457,'ou',103,D,400)
 text(0,168,552,'Diamante?',117,T)
 paras(0,170,730,['O que muda na','sua rotina?'],51,D)
 small(0,170,910,'LINHA METAIS',T)
 text(0,170,951,'6 opções de plano',29,TX,400,p=True)
# end-cover small swipe cue, not across photo subjects
text(0,699,1026,'arrasta',29,T,600);line(0,[(811,1047),(858,1047),(845,1034)],T,3);line(0,[(858,1047),(845,1060)],T,3)
# use quarters of original contact sheet.
sheet=Image.open(FONTE/'imagens'/'cenas.webp').convert('RGB');sw,sh=sheet.size
print('scenes',sw,sh)
scenes=[sheet.crop((int(sw*(i%2)/2)+4,int(sh*(i//2)/2)+4,int(sw*((i%2)+1)/2)-4,int(sh*((i//2)+1)/2)-4))for i in range(4)]
# 2: cinematic room photograph anchored to top edge with thin caption and statement
photo(1,0,0,1080,605,scenes[0],center=(.5,.5))
# photo label as an editorial caption over bottom portion, no generic card
box(1,0,0,1080,84,T)
small(1,90,26,'PRATA  /  PRATA MAX',O);text(1,990,29,'02 / 06',24,O,600,t=1.3,align='r')
# offset print column under photo
poly(1,[(0,553),(1080,624),(1080,1350),(0,1350)],CR)
small(1,88,625,'NA HORA DE INTERNAR',T)
text(1,87,689,'Qual quarto?',115,T)
paras(1,89,832,['Enfermaria ou apartamento,','com assistência em viagem nacional.'],39,TX)
line(1,[(89,973),(983,973)],K,2)
text(1,89,1017,'Até 7',108,T)
text(1,390,1057,'dias úteis',43,D,600)
paras(1,90,1143,['Reembolso parcial de consultas,','conforme o contrato.'],35,TX)
text(1,985,1313,'Imagem ilustrativa',20,TX,400,p=True,align='r')
# band crossing 2/3 cut and becoming the baseline for the postcard
poly(1,[(1008,557),(1080,562),(1180,583),(1180,635),(1080,611),(1008,603)],K)
# 3: travel case/postcard, warm rust background, large typographic play with boarding-pass
small(2,90,96,'OURO  /  OURO MAX',G);page(2,G)
text(2,86,190,'Vai viajar?',137,O)
text(2,91,353,'Assistência internacional.',42,P,400,p=True)
postcard(2,330,420,750,475,scenes[1],angle=-7)
# overlay a genuine editorial ticket label on bottom-left, overlaps image corner as a deliberate collage
box(2,90,697,625,267,O,12)
for yy in range(723,931,19):circ(2,91,yy,5,T)
small(2,123,729,'ASSISTÊNCIA EM VIAGEM',T)
text(2,122,781,'Até 60 mil',94,T)
text(2,123,888,'USD ou EUR',38,D,400,p=True)
line(2,[(123,874),(672,874)],B,3)
paras(2,90,1092,['Apartamento. Reembolso parcial','de consultas em até 5 dias úteis.'],39,O)
text(2,90,1284,'Limites e condições do contrato.',24,P,400,p=True)
# small rust-to-cream page edge continuity in photograph
# 4: concierge photograph right column occupying upper and middle, text rests on left column.
photo(3,535,160,545,1000,scenes[2],center=(.55,.5))
# label typeset on the phone as an illustration, following its perspective
screen=Image.new('RGBA',(230,143),(0,0,0,0));sd=ImageDraw.Draw(screen)
sd.text((18,21),'Concierge',font=ImageFont.truetype(sora[600],25),fill=T)
sd.line((18,58,165,58),fill=K,width=3)
sd.rounded_rectangle((18,76,167,112),radius=7,fill=B)
sd.line((30,88,143,88),fill=K,width=3)
sd.line((30,101,116,101),fill=K,width=3)
screen=screen.rotate(-14,resample=Image.Resampling.BICUBIC,expand=True)
im.paste(screen,(3*W+630,382),screen)
# top label aligned with other slides, distinct vertical picture
small(3,90,96,'DIAMANTE  /  DIAMANTE MAX',T);page(3,T)
# large pale block left to ensure readable typography, pic is main visual
text(3,88,233,'Mais',111,T)
text(3,88,355,'tempo',111,T)
text(3,88,482,'para cuidar',72,D,400)
text(3,88,567,'de você.',91,D,400)
line(3,[(90,705),(492,705)],K,3)
text(3,90,757,'Até 3',97,T)
text(3,90,860,'dias úteis',54,T,600)
paras(3,90,960,['Reembolso total','de consultas,','conforme contrato.'],31,TX)
# bottom footer, clear and legible, on one cream strip
poly(3,[(0,1159),(1080,1117),(1080,1350),(0,1350)],CR)
text(3,89,1180,'Apartamento, concierge e check-up¹.',36,T,600)
text(3,90,1255,'¹ Check-up varia entre as versões.',27,TX,400,p=True)
# 5: guide photo full landscape lower composition with printed callout strips
small(4,90,96,'O QUE MUDA NO MAX?',T);page(4,T)
text(4,87,202,'Compare',125,T)
text(4,88,345,'o que importa.',96,D,400)
photo(4,0,530,1080,820,scenes[3],center=(.5,.57))
# differing flat corner labels balanced over photo, rather than uniform cards
box(4,56,572,370,84,T,10);text(4,82,591,'Rede no RJ',45,O,600)
box(4,535,735,486,87,D,10);text(4,560,757,'Reembolso',43,O,600)
box(4,102,901,393,84,T,10);text(4,129,920,'Benefícios',45,O,600)
# contrasting real-photo editorial annotation strip
poly(4,[(0,1088),(1080,1048),(1080,1350),(0,1350)],B)
paras(4,90,1136,['No Diamante Max, o check-up inclui','dependentes, além dos titulares.'],38,D)
text(4,90,1293,'Confira rede, valores e regras do contrato.',27,TX,400,p=True)
# 6: use exact previously recreated approved template; no changes 
im.paste(Image.open(FONTE/'imagens'/'encerramento.jpg'),(5400,0))
OUT=FONTE.parent
for i in range(6):im.crop((i*W,0,(i+1)*W,H)).save(OUT/f'{i+1:02}.jpg',quality=94,subsampling=0)
im.resize((2160,450),Image.Resampling.LANCZOS).save(FONTE/'previa.jpg',quality=96)
