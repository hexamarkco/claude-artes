"""Stories do recesso 2026/27 (1080x1920). Conceito: os 4 dias sem expediente descansam numa rede.
HTML/SVG -> WeasyPrint -> PyMuPDF -> PNG."""
import io, math, random
from weasyprint import HTML
import pymupdf
from PIL import Image, ImageDraw, ImageChops
import os
from marca_kifer import A, HAND, AQUI
OUT=os.environ.get('KIFER_SAIDA',AQUI+'/..')+'/01.png'
TERRA,TERRA_D,DARK,CREAM,SAND,MUST='#842A12','#5A1C0B','#2A180C','#F6F0E4','#E4D2BA','#E4BA72'
PAPER,CORAL,SAGE,BROWN='#FCF9F3','#D9704C','#7F9B7B','#7B6B5E'
SUN,LEAF='#EFD09A','#D8A95B'
W,H=1080,1920

def frond(x,y,ang,L,color,w=1.0):
    """folha de coqueiro: nervura curva + folíolos"""
    s=''; a=math.radians(ang); pts=[]
    for i in range(23):
        t=i/22; d=L*t; drop=L*.42*t*t
        pts.append((x+math.cos(a)*d, y+math.sin(a)*d+drop))
    for i in range(1,22):
        px,py=pts[i]; qx,qy=pts[i+1]; th=math.atan2(qy-py,qx-px); t=i/22
        l=L*.36*math.sin(math.pi*(.12+.84*t))*w
        for sg in (1,-1):
            b=th+sg*math.radians(52); ex,ey=px+math.cos(b)*l,py+math.sin(b)*l+l*.18
            nx,ny=-math.sin(b)*L*.021,math.cos(b)*L*.021
            mx,my=(px+ex)/2,(py+ey)/2
            s+=f'<path d="M{px:.1f} {py:.1f} Q{mx+nx:.1f} {my+ny:.1f} {ex:.1f} {ey:.1f} Q{mx-nx:.1f} {my-ny:.1f} {px:.1f} {py:.1f}Z" fill="{color}"/>'
    s+='<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+f'" fill="none" stroke="{color}" stroke-width="{L*.018:.1f}" stroke-linecap="round"/>'
    return s

def trunk(p0,p1,p2,w0,w1,flip):
    L,R=[],[]; rings=''; n=26
    for i in range(n+1):
        t=i/n; x=(1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0]; y=(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]
        w=w0+(w1-w0)*t; L.append((x-w/2,y)); R.append((x+w/2,y))
        if 0<i<n: rings+=f'<path d="M{x-w/2:.1f} {y-5:.1f} Q{x:.1f} {y+13:.1f} {x+w/2:.1f} {y-5:.1f}" fill="none" stroke="{DARK}" stroke-opacity=".38" stroke-width="5"/>'
    d='M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in L+R[::-1])+'Z'
    return f'<path d="{d}" fill="#6B3A20"/>'+rings

# rede: todas as curvas saem de E1 e chegam em E2
E1,E2=(212,992),(868,992)
def q(sag): return f'M{E1[0]} {E1[1]} Q540 {992+2*sag} {E2[0]} {E2[1]}'
def qy(x,sag): t=(x-E1[0])/(E2[0]-E1[0]); return 992+2*t*(1-t)*2*sag
def band(s1,s2,c): return f'<path d="{q(s1)} Q540 {992+2*s2} {E1[0]} {E1[1]}Z" fill="{c}"/>'
F0,F1=182,300
back=band(96,F0+30,TERRA_D)
cols=[CREAM,CORAL,CREAM,MUST,CREAM,CORAL,CREAM]; ws=[14,24,12,24,12,20,12]; s=F0; front=''
for c,w in zip(cols,ws): front+=band(s,s+w+1,c); s+=w
F1=s
fr=''
for i in range(41):
    x=300+i*12; y=qy(x,F1); fr+=f'<path d="M{x} {y-3:.1f} L{x} {y+34:.1f}" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>'
def ropes(e,k,t):
    r=''
    for dy in (0,): pass
    return (f'<path d="M{t[0]} {t[1]} L{k[0]} {k[1]}" stroke="{CREAM}" stroke-width="11" stroke-linecap="round"/>'
      +f'<path d="M{k[0]} {k[1]} L{e[0]} {e[1]}" stroke="{CREAM}" stroke-width="16" stroke-linecap="round"/><circle cx="{k[0]}" cy="{k[1]}" r="14" fill="{MUST}"/>')
rop=ropes(E1,(172,968),(82,938))+ropes(E2,(908,968),(998,938))
def loop(xs,y): return ''.join(f'<path d="M{xs[i][0]} {y+d} Q{(xs[i][0]+xs[i][1])/2} {y+d+17} {xs[i][1]} {y+d}" stroke="{c}" stroke-width="13" fill="none"/>' for i,(d,c) in enumerate(((-15,CREAM),(-1,SAND),(13,CREAM))))

LL=[(-3,83),(-1,85),(1,87)]
def svg(body,z=''): return f'<svg class="abs" style="left:0;top:0;{z}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'

random.seed(4)
leaves=''.join(frond(-40,60,a,l,LEAF) for a,l in ((4,520),(38,470),(74,520)))+''.join(frond(1120,60,a,l,LEAF) for a,l in ((176,520),(142,470),(106,520)))
rays=''.join(f'<path d="M540 1010 L{540+1500*math.cos(math.radians(a-3.2)):.0f} {1010+1500*math.sin(math.radians(a-3.2)):.0f} L{540+1500*math.cos(math.radians(a+3.2)):.0f} {1010+1500*math.sin(math.radians(a+3.2)):.0f}Z" fill="{SUN}" fill-opacity=".34"/>' for a in range(184,360,16))
wav=''.join(f'<path d="M{x} {y} q26 -13 52 0 t52 0" stroke="#B5502F" stroke-width="7" fill="none" stroke-linecap="round"/>' for x,y in ((190,1178),(150,1270),(800,1190),(800,1282)))
sea=f'<rect x="0" y="1120" width="1080" height="330" fill="#9A3A1E"/>{wav}'
sand=f'<path d="M0 1352 C180 1312 360 1330 540 1352 S900 1392 1080 1340 L1080 1920 L0 1920Z" fill="{SAND}"/><path d="M0 1376 C180 1336 360 1354 540 1376 S900 1416 1080 1364 L1080 1920 L0 1920Z" fill="{CREAM}"/>'
grains=''
for _ in range(120):
    x,y=random.uniform(20,1060),random.uniform(1420,1900); grains+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice((2.5,3.5,4.5))}" fill="{SAND}"/>'
trunks_=trunk((78,1500),(112,1000),(-70,560),104,70,0)+trunk((1002,1500),(968,1000),(1150,560),104,70,1)

trunks=trunks_+''.join(f'<ellipse cx="{x}" cy="1512" rx="104" ry="30" fill="{CREAM}"/><path d="M{x-104} 1512 A104 30 0 0 1 {x+104} 1512" fill="none" stroke="{SAND}" stroke-width="7"/>' for x in (78,1002))
# coco com canudo e chinelos na areia
coco=(f'<g transform="translate(905 1716)"><ellipse cx="6" cy="86" rx="112" ry="17" fill="{SAND}"/>'
 f'<path d="M22 -40 L58 -138 L98 -152" stroke="{CORAL}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 f'<circle cx="0" cy="10" r="82" fill="{SAGE}"/><path d="M-60 66 A82 82 0 0 0 80 28 A92 92 0 0 1 -60 66Z" fill="#66825F"/>'
 f'<ellipse cx="4" cy="-46" rx="50" ry="19" fill="{PAPER}"/><ellipse cx="4" cy="-44" rx="36" ry="11" fill="{SAND}"/>'
 f'<path d="M26 -52 L36 -80" stroke="{CORAL}" stroke-width="15" stroke-linecap="round"/></g>')
def flip(x,y,r): return (f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 -92 C44 -92 48 -40 38 0 C32 34 42 92 0 92 C-42 92 -32 34 -38 0 C-48 -40 -44 -92 0 -92Z" fill="{TERRA}"/>'
 f'<path d="M0 -80 C34 -80 38 -38 29 0 C24 34 32 80 0 80 C-32 80 -24 34 -29 0 C-38 -38 -34 -80 0 -80Z" fill="{CORAL}"/>'
 f'<path d="M-34 12 Q-24 -36 0 -52 Q24 -36 34 12" stroke="{CREAM}" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
chin=flip(128,1722,-18)+flip(222,1740,6)

def day(cx,rot,wd,num,extra='',hd=TERRA):
    cy=qy(cx,F0)-72
    return f'''<div class="abs day" style="left:{cx-74}px;top:{cy-104:.0f}px;transform:rotate({rot}deg)"><div class="sh"></div><div class="pg"><div class="hd" style="background:{hd}">{wd}</div><div class="n">{num}</div></div>{extra}</div>'''
hat=f'<svg class="abs" style="left:-26px;top:-100px" width="216" height="112" viewBox="0 0 216 112"><ellipse cx="108" cy="84" rx="106" ry="23" fill="#C98F3F"/><path d="M52 82 C52 14 74 6 108 6 S164 14 164 82 C140 94 76 94 52 82Z" fill="#DDA653"/><path d="M52 82 C52 72 53 63 54 55 C84 68 132 68 162 55 C163 63 164 72 164 82 C140 94 76 94 52 82Z" fill="{TERRA}"/></svg>'
gl=f'<svg class="abs" style="left:6px;top:-44px" width="136" height="54" viewBox="0 0 136 54"><path d="M2 8 H134" stroke="{DARK}" stroke-width="9" stroke-linecap="round"/><path d="M8 8 H62 C62 40 54 50 36 50 S8 40 8 8Z M74 8 H128 C128 40 118 50 100 50 S74 40 74 8Z" fill="{DARK}"/><path d="M20 16 L32 16 L22 34Z M86 16 L98 16 L88 34Z" fill="#fff" fill-opacity=".35"/></svg>'

CSS=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Sora;font-weight:700;src:url(file://{A}/Sora-700.ttf)}}
@font-face{{font-family:Sora;font-weight:800;src:url(file://{A}/Sora-800.ttf)}}
@font-face{{font-family:Poppins;font-weight:500;src:url(file://{A}/Poppins-500.ttf)}}
@font-face{{font-family:Poppins;font-weight:600;src:url(file://{A}/Poppins-600.ttf)}}
@font-face{{font-family:Hand;src:url(file://{HAND})}}
@page{{size:{W}px {H}px;margin:0}} *{{margin:0;padding:0;box-sizing:border-box}} .abs{{position:absolute}}
body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;font-family:Poppins;color:{DARK}}}
.logo{{left:0;top:236px;width:1080px;text-align:center}} .logo img{{width:66px;vertical-align:middle}}
.logo span{{font-family:Sora;font-weight:700;font-size:36px;letter-spacing:-.5px;vertical-align:middle;margin-left:14px;color:{TERRA}}}
h1{{left:0;top:322px;width:1080px;text-align:center;font-family:Sora;font-weight:800;font-size:134px;line-height:.98;letter-spacing:-6.5px;color:{TERRA}}}
.pill{{left:140px;top:744px;width:800px;height:92px;border-radius:46px;background:{DARK};text-align:center;font-family:Sora;font-weight:700;font-size:41px;line-height:90px;letter-spacing:-.8px;color:{CREAM}}}
.pill b{{color:{MUST};font-weight:700}}
.day{{width:148px;height:208px}} .day .sh{{position:absolute;left:9px;top:9px;width:148px;height:208px;border-radius:22px;background:{TERRA_D}}}
.day .pg{{position:absolute;left:0;top:0;width:148px;height:208px;border-radius:22px;background:{PAPER};overflow:hidden}}
.hd{{height:50px;font-family:Sora;font-weight:700;font-size:28px;line-height:49px;letter-spacing:2px;color:{CREAM};text-align:center}}
.n{{font-family:Sora;font-weight:800;font-size:92px;line-height:96px;letter-spacing:-4px;text-align:center;color:{DARK};padding-right:4px}}
.box{{width:430px;height:232px;top:1338px;border-radius:38px;padding:26px 0 0 36px}}
.bs{{width:430px;height:232px;top:1352px;border-radius:38px}}
.lb{{font-family:Poppins;font-weight:600;font-size:34px;line-height:38px;margin-bottom:5px}}
.dt{{font-family:Sora;font-weight:800;font-size:106px;line-height:104px;letter-spacing:-5px;margin-left:-4px}}
.wd{{font-family:Poppins;font-weight:500;font-size:32px;line-height:38px}}
.hand{{font-family:Hand;font-size:84px;left:0;top:1640px;width:1080px;text-align:center;color:#A9713A;transform:rotate(-4deg)}}
</style></head><body>'''
base=f'''<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{MUST}"></div>
{svg(rays+f'<circle cx="540" cy="1010" r="400" fill="{SUN}"/>'+leaves+sea+sand+grains+trunks+loop(LL,930)+loop([(1080-b,1080-a) for a,b in LL],930)+rop+back)}
<div class="abs logo"><img src="file://{A}/ks-rust.png"><span>Kifer Saúde</span></div>
<h1 class="abs">Vamos ali<br>na rede e<br>já voltamos</h1>
<div class="abs pill">Sem expediente de <b>31/12 a 03/01</b></div>'''
dias=f'''{day(322,13,'QUI','31')}{day(758,-13,'DOM','03',gl)}{day(463,5,'SEX','01',hat)}{day(617,-5,'SÁB','02')}'''
frente=f'''{svg(fr+front)}
<div class="abs bs" style="left:92px;background:{SAND}"></div><div class="abs box" style="left:92px;background:{PAPER};border:4px solid {TERRA}"><div class="lb">Atendemos até</div><div class="dt" style="color:{TERRA}">30/12</div><div class="wd" style="color:{BROWN}">quarta-feira</div></div>
<div class="abs bs" style="left:558px;background:{TERRA_D}"></div><div class="abs box" style="left:558px;background:{TERRA};color:{CREAM};border:4px solid {CREAM}"><div class="lb">Voltamos dia</div><div class="dt" style="color:{MUST}">04/01</div><div class="wd">segunda-feira</div></div>
{svg(chin+coco)}
<div class="abs hand">até 2027!</div>'''
def layer(b):
    doc=pymupdf.open(stream=HTML(string=CSS+b+'</body></html>',base_url='/').write_pdf(),filetype='pdf'); assert len(doc)==1
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=pymupdf.Matrix(2/.75,2/.75),alpha=True).tobytes('png'))).convert('RGBA')
im=layer(base); d=layer(dias)
m=Image.new('L',d.size,0); pts=[(0,0),(2*W,0),(2*W,2*E2[1]),(2*E2[0],2*E2[1])]+[(2*x,2*(qy(x,F0)+4)) for x in range(E2[0],E1[0]-1,-4)]+[(0,2*E1[1])]
ImageDraw.Draw(m).polygon(pts,fill=255)
d.putalpha(ImageChops.multiply(d.getchannel('A'),m)); im.alpha_composite(d); im.alpha_composite(layer(frente))
im=im.convert('RGB').resize((W,H),Image.LANCZOS); im.save(OUT); print(im.size)
