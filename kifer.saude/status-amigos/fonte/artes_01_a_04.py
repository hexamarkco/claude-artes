# Artes de indicação para amigos postarem no status (1080x1920). Uso: python3 artes_01_a_04.py [1 2 3 4]
import re,os,sys,random,hashlib
from weasyprint import HTML
import pymupdf
from PIL import Image,ImageDraw,ImageFilter
from marca_kifer import A,AQUI
# As fotos são do site da Kifer e não ficam no repositório. Aponte a pasta em KIFER_FOTOS, e o telefone das artes em KIFER_ZAP.
S=os.environ.get('KIFER_FOTOS',AQUI+'/fotos'); OUT=os.environ.get('KIFER_SAIDA',os.path.dirname(AQUI)); T='/tmp/indica'; os.makedirs(T,exist_ok=True)
rd=lambda f:open(f).read()
KS=''.join(f'<path fill-rule="evenodd" d="{d}"/>' for d in re.findall(r' d="([^"]+)"',rd(A+'/kifer-ks.svg')))
WA=re.search(r' d="([^"]+)"',rd(A+'/whatsapp.svg')).group(1)
IG=re.search(r' d="([^"]+)"',rd(AQUI+'/ig.svg')).group(1)
TERRA,DEEP,DARK,CREAM,SAND,MUST,PAPER,BROWN,GREEN='#842A12','#5A1C0B','#2A180C','#F6F0E4','#E4D2BA','#E4BA72','#FCF9F3','#6B584A','#25D366'
NUM=os.environ.get('KIFER_ZAP', '(21) 00000-0000')
FACES=''.join(f'@font-face{{font-family:Sora;font-weight:{w};src:url(file://{A}/Sora-{w}.ttf)}}' for w in (300,400,600,700,800))+''.join(f'@font-face{{font-family:Poppins;font-weight:{w};src:url(file://{A}/Poppins-{w}.ttf)}}' for w in (400,500,600))+f'@font-face{{font-family:Hand;src:url(file://{A}/HomemadeApple-Regular.ttf)}}'
def t(x,y,txt,css,w=None,al='left',rot=0):
    return f'<div class="a" style="left:{x}px;top:{y}px;{f"width:{w}px;" if w else "white-space:nowrap;"}text-align:{al};{f"transform:rotate({rot}deg);transform-origin:0 50%;" if rot else ""}{css}">{txt}</div>'
def sora(w,s,c,lh=1.04,ls=-.045): return f'font:{w} {s}px/{lh} Sora;letter-spacing:{ls}em;color:{c}'
def pop(w,s,c,lh=1.35): return f'font:{w} {s}px/{lh} Poppins;color:{c}'
def cap(s,c,w=600): return f'font:{w} {s}px/1.2 Poppins;letter-spacing:.16em;color:{c}'
def box(x,y,w,h,c,r=0,ex=''): return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:{r}px;{ex}"></div>'
def ico(d,x,y,s,c): return f'<svg class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 24 24"><path d="{d}" fill="{c}"/></svg>'
def ks(x,y,h,c,ex='',o=1): return f'<svg class="a" style="left:{x}px;top:{y}px;width:{h*574/455:.1f}px;height:{h}px;opacity:{o};{ex}" viewBox="0 0 574 455"><g fill="{c}">{KS}</g></svg>'
def logo(x,y,h,c1,c2): return ks(x,y,h,c1)+t(x+h*1.262+h*.26,y+h*.5-h*.37,'Kifer Saúde',f'font:700 {h*.56:.0f}px/{h*.74:.0f}px Sora;letter-spacing:-.03em;color:{c2}')
def svg(b): return f'<svg class="a" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920">{b}</svg>'
def img(p,x,y,w,h): return f'<img class="a" src="file://{p}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
def shadow(x,y,w,h,r=0,blur=28,al=.35,dy=18,c=(40,15,5)):
    p=blur*3; k=hashlib.md5(repr((w,h,r,blur,al,c)).encode()).hexdigest()[:10]; f=f'{T}/s{k}.png'
    m=Image.new('L',(int(w+2*p),int(h+2*p)),0); ImageDraw.Draw(m).rounded_rectangle((p,p,p+w,p+h),r,fill=int(255*al)); m=m.filter(ImageFilter.GaussianBlur(blur))
    im=Image.new('RGBA',m.size,c+(0,)); im.putalpha(m); im.save(f); return img(f,x-p,y-p+dy,int(w+2*p),int(h+2*p))
def photo(src,W,crop,name):
    im=Image.open(f'{S}/{src}').convert('RGB'); k=W/im.width; im=im.resize((round(W),round(im.height*k)),Image.LANCZOS).crop(crop); im.save(f'{T}/{name}.jpg',quality=95); return f'{T}/{name}.jpg'
def wa(x,y,s): # selo oficial, branco no verde
    return box(x,y,s,s,GREEN,s/2)+ico(WA,x+s*.21,y+s*.21,s*.58,'#fff')
def render(name,bg,body):
    html=f'<html><head><meta charset="utf-8"><style>{FACES}@page{{size:1080px 1920px;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}body{{background:{bg}}}.p{{position:relative;width:1080px;height:1920px;overflow:hidden}}.a{{position:absolute}}</style></head><body><div class="p">{body}</div></body></html>'
    HTML(string=html,base_url='/').write_pdf(f'{T}/{name}.pdf'); d=pymupdf.open(f'{T}/{name}.pdf'); assert len(d)==1,len(d)
    z=2*1080/d[0].rect.width; px=d[0].get_pixmap(matrix=pymupdf.Matrix(z,z)); im=Image.frombytes('RGB',(px.width,px.height),px.samples).resize((1080,1920),Image.LANCZOS)
    im.save(f'{OUT}/{name}.jpg',quality=94,subsampling=0); print(name)

# ---------- 1. a Luiza, com rabisco do amigo ----------
def a1():
    p=photo('luiza-portrait.webp',1250,(105,0,1185,1562),'luiza')
    im=Image.open(p); g=Image.new('L',(1,1562)); 
    for y in range(1562): g.putpixel((0,y),int(255*min(1,max(0,(y-900)/360))**1.15))
    im.paste(Image.new('RGB',im.size,DARK),(0,0),g.resize(im.size)); im.save(p,quality=95)
    ink=TERRA
    b=img(p,0,0,1080,1562)
    b+='<div class="a" style="left:-160px;top:1290px;width:1240px;height:630px;overflow:hidden">'+ks(420,70,900,'#35200F','transform:rotate(-10deg)')+'</div>'
    for o in (0,1.6,3.2): b+=t(52+o,262,'essa',f'font:400 80px/1 Hand;color:{ink}',rot=-7)+t(40+o,354,'aqui!',f'font:400 80px/1 Hand;color:{ink}',rot=-7)
    b+=svg(f'<g fill="none" stroke="{CREAM}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M150 500 C130 600 210 660 345 628"/><path d="M296 588 L350 627 L306 678"/></g>'
      f'<path d="M84 1424 C240 1408 470 1404 676 1412 C580 1416 480 1422 400 1434" fill="none" stroke="{MUST}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    b+=t(80,1108,'Precisa de plano de saúde?',sora(300,58,CREAM))
    b+=t(76,1196,'Fala com a<br><span style="color:%s">Luiza Kifer.</span>'%MUST,sora(800,112,CREAM,1.0,-.055)).replace('top:1196','top:1176')
    b+=wa(80,1472,104)+t(212,1470,NUM,sora(800,72,CREAM,1.0,-.04))+t(214,1548,'Diz que fui eu que indiquei',pop(500,32,SAND,1.2))
    b+=logo(80,1652,40,MUST,CREAM)+t(700,1652,'@kifer.saude',pop(500,30,SAND,1.33),300,'right')
    render('01-fala-com-a-luiza',DARK,b)

# ---------- 2. família marcada na foto ----------
def tag(x,y,txt,s=36):
    w=round(len(txt)*s*.60+56); h=74
    return shadow(x-w/2,y,w,h,20,14,.35,8)+svg(f'<path d="M{x-18} {y+3}L{x} {y-19}L{x+18} {y+3}Z" fill="{DARK}"/>')+box(x-w/2,y,w,h,DARK,20)+t(x-w/2,y+13,txt,sora(700,s,CREAM,1.3,-.02),w,'center')
def a2():
    p=photo('family.png',1230,(60,0,1140,1300),'familia')
    b=img(p,0,0,1080,1300)
    b+=svg(f'<path d="M0 1062 C300 1000 760 1000 1080 1084 V1920 H0Z" fill="{CREAM}"/><path d="M0 1056 C300 994 760 994 1080 1078" fill="none" stroke="{MUST}" stroke-width="12"/>')
    b+='<div class="a" style="left:0;top:1100px;width:1080px;height:820px;overflow:hidden">'+ks(560,250,760,'#EDE1D0','transform:rotate(-12deg)')+'</div>'
    b+=tag(330,560,'você')+tag(826,560,'seu amor')+tag(628,846,'a cria')
    b+=t(80,1110,'Quem vai no',sora(300,88,DARK))+t(76,1196,'seu plano?',sora(800,140,TERRA,1,-.06))
    b+=t(80,1360,'Para achar o plano de saúde da família,<br><b style="font-weight:600;color:%s">eu indico a Luiza Kifer.</b>'%TERRA,pop(400,40,DARK,1.35))
    b+=box(80,1500,800,128,DARK,64)+wa(100,1516,96)+t(232,1526,NUM,sora(800,76,CREAM,1.0,-.04))
    b+=logo(80,1662,38,TERRA,DARK)+t(700,1661,'@kifer.saude',pop(500,30,BROWN,1.33),300,'right')
    render('02-quem-vai-no-seu-plano',CREAM,b)

# ---------- 3. a fachada, para MEI e empresa ----------
def a3():
    FAC='#E4BA72'; b=''
    # parede de tijolinho tom sobre tom
    br=''
    for j,y in enumerate(range(0,1920,46)):
        for x in range(-120+(j%2)*60,1080,120): br+=f'<rect x="{x+3}" y="{y+3}" width="114" height="40" rx="5" fill="#DDB066" opacity="{.35+.4*random.Random(x*7+y).random():.2f}"/>'
    b+=svg(br)
    # letreiro
    b+=shadow(60,226,960,396,26,26,.4,20)+box(60,226,960,396,TERRA,26)+box(76,242,928,364,'transparent',16,f'border:4px solid {MUST}')
    b+=t(60,272,'TEM MEI OU EMPRESA?',cap(32,MUST),960,'center')
    b+=t(60,326,'Plano de saúde da família<br>pelo CNPJ costuma sair',sora(300,58,CREAM,1.12),960,'center')
    b+=t(60,452,'mais barato.',sora(800,134,MUST,1.05,-.055),960,'center')
    # vitrine
    wx,wy,ww,wh=96,700,888,690
    p=photo('family-quote.webp',1120,(262,14,262+ww-48,14+wh-24-100),'mei')
    b+=shadow(wx,wy,ww,wh,10,20,.35,14)+box(wx,wy,ww,wh,DARK,10)+box(wx+24,wy,ww-48,wh-24,'#C99D6B')+img(p,wx+24,wy+100,ww-48,wh-24-100)
    # toldo
    n=9; W=1000; s=W/n; x0=40; y0=664; y1=800; aw=''
    for i in range(n):
        c=TERRA if i%2==0 else PAPER; a=x0+i*s; k=(a-540)*.93+540; k2=(a+s-540)*.93+540
        aw+=f'<path d="M{k:.1f} {y0} L{k2:.1f} {y0} L{a+s:.1f} {y1} V{y1+22} A{s/2:.1f} {s/2.4:.1f} 0 0 1 {a:.1f} {y1+22} V{y1}Z" fill="{c}"/>'
        aw+=f'<path d="M{a:.1f} {y1} H{a+s:.1f} V{y1+22} A{s/2:.1f} {s/2.4:.1f} 0 0 1 {a:.1f} {y1+22}Z" fill="{"#6E220E" if i%2==0 else "#EBDCC6"}"/>'
    b+=shadow(60,700,960,130,0,22,.5,40)+svg(aw)+box(78,650,924,20,DARK,8)
    # plaquinha aberto
    b+=svg(f'<path d="M196 868 L262 1010 M328 868 L262 1010" stroke="{DARK}" stroke-width="0"/><path d="M262 850 L190 962 M262 850 L334 962" stroke="{CREAM}" stroke-width="5" fill="none"/>')
    b+='<div class="a" style="left:0;top:0;width:1080px;height:1920px;transform:rotate(-3deg);transform-origin:262px 850px">'+shadow(158,956,208,92,14,12,.45,10)+box(158,956,208,92,CREAM,14)+box(166,964,192,76,'transparent',9,f'border:3px solid {TERRA}')+t(158,979,'ABERTO',sora(800,36,TERRA,1.25,.02),208,'center')+'</div>'
    # balcão / parapeito
    b+=shadow(70,1382,940,34,6,14,.4,12)+box(70,1382,940,34,DARK,6)
    b+=t(60,1434,'Você contrata pelo CNPJ e coloca a família.<br><b style="font-weight:600">Fala com a Luiza Kifer</b>',f'font:400 36px/1.24 Poppins;color:{DARK}',960,'center')
    b+=wa(178,1540,96)+t(296,1552,NUM,sora(800,76,DARK,1.0,-.045))
    b+=logo(80,1662,38,TERRA,DARK)+t(700,1661,'@kifer.saude',pop(500,30,DARK,1.33),300,'right')
    render('03-para-quem-tem-mei',FAC,b)

# ---------- 4. letreiro de boteco ----------
def a4():
    im=Image.new('RGB',(1080,1920),'#24150B'); d=ImageDraw.Draw(im)
    for y in range(0,1920,20):
        d.rectangle((0,y,1080,y+2),fill='#150B05'); d.rectangle((0,y+3,1080,y+4),fill='#38241A'); d.rectangle((0,y+5,1080,y+13),fill='#281810')
    # luz quente no alto
    g=Image.new('L',(1080,1920),0); ImageDraw.Draw(g).ellipse((-160,120,1240,1300),fill=80); g=g.filter(ImageFilter.GaussianBlur(220)); im.paste(Image.new('RGB',im.size,'#A3522C'),(0,0),g)
    # moldura de madeira
    import numpy as np
    rng=np.random.default_rng(4); W=64
    def wood(w,h):
        n=rng.normal(0,1,(h,w//30+2)); k=np.kron(n,np.ones((1,30)))[:,:w]
        from PIL import Image as I
        a=np.cumsum(rng.normal(0,.6,h)); a-=np.linspace(a[0],a[-1],h); a=np.clip(a,-9,9)
        base=np.array([122,66,34])[None,None]+(k*3+a[:,None]*1.6)[...,None]*np.array([1,.7,.45])
        return I.fromarray(np.clip(base,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    hz=wood(1080,W); vt=wood(1920,W).rotate(90,expand=True)
    im.paste(vt,(0,0)); im.paste(vt.transpose(Image.FLIP_LEFT_RIGHT),(1080-W,0))
    m=Image.new('L',(1080,W),0); ImageDraw.Draw(m).polygon([(0,0),(1080,0),(1080-W,W),(W,W)],fill=255); im.paste(hz,(0,0),m); im.paste(hz.transpose(Image.FLIP_TOP_BOTTOM),(0,1920-W),m.transpose(Image.FLIP_TOP_BOTTOM))
    sh=Image.new('L',(1080,1920),0); ImageDraw.Draw(sh).rectangle((0,0,1080,1920),outline=230,width=W+16); sh=sh.filter(ImageFilter.GaussianBlur(14)); inner=Image.new('L',(1080,1920),0); ImageDraw.Draw(inner).rectangle((W,W,1080-W-1,1920-W-1),fill=255)
    from PIL import ImageChops
    im.paste(Image.new('RGB',im.size,'#0A0502'),(0,0),ImageChops.multiply(sh,inner)); d=ImageDraw.Draw(im); d.rectangle((W-3,W-3,1080-W+2,1920-W+2),outline='#4A230F',width=4); d.rectangle((0,0,1079,1919),outline='#5B2D14',width=5)
    im.save(f'{T}/board.png')
    r=random.Random(11)
    def let(txt,s,c,ls=.045): # letrinhas encaixadas, levemente tortas
        o=''
        for ch in txt:
            if ch==' ': o+=f'<span style="display:inline-block;width:{s*.34:.0f}px"></span>'; continue
            o+=f'<span style="display:inline-block;margin-right:{s*ls:.1f}px;transform:rotate({r.uniform(-1.6,1.6):.1f}deg) translateY({r.uniform(-1.5,1.5):.1f}px)">{ch}</span>'
        return o
    def ln(x,y,txt,s,c,w=None,al='left',wt=600):
        st=r.getstate(); a=let(txt,s,c); r.setstate(st); css=f'font:{wt} {s}px/1.1 Sora;'
        return t(x+3,y+5,a,css+'color:#0A0502',w,al)+t(x,y,a,css+f'color:{c}',w,al)
    L,R=120,960; b=img(f'{T}/board.png',0,0,1080,1920)
    b+=ln(L,238,'INDICAÇÃO DO DIA',74,MUST,840,'center',800)
    b+=box(L,346,840,6,MUST,3)
    y=396
    for a,c in (('PÃO NA CHAPA','COM CAFÉ'),('PRAIA','BEM CEDO'),('PROTETOR SOLAR','SEMPRE')):
        b+=ln(L,y,a,44,CREAM)+ln(L,y,c,44,SAND,840,'right'); y+=92
    b+=box(L,y+4,840,6,MUST,3)
    b+=ln(L,732,'PLANO DE SAÚDE',80,CREAM,840,'center',800)
    b+=ln(L,868,'COM A',62,SAND,840,'center')
    b+=ln(L,952,'LUIZA',250,MUST,840,'center',800)
    b+=wa(488,1268,104)
    b+=ln(L,1406,NUM,84,CREAM,840,'center',800)
    b+=ln(L,1532,'DIZ QUE FUI EU QUE INDIQUEI',36,SAND,840,'center')
    b+=logo(L,1650,40,MUST,CREAM)+t(660,1650,'@kifer.saude',pop(500,30,SAND,1.33),300,'right')
    render('04-indicacao-do-dia','#24150B',b)
if __name__=='__main__':
    for n in sys.argv[1:] or '1234': globals()['a'+n]()
