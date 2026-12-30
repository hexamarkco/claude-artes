"""Opção 1 de capa, 04/06/2027. A girafa é a conta que cresceu e bateu no teto. O teto e o corpo dela passam para o slide 2."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=2
def em(c,x,y,r=0,s=1): return gt(c,f"translate({x} {y}) rotate({r}) scale({s})")
def ptx(x,y,t,s,c,w=500,a="start"): return f"<text x=\"{x}\" y=\"{y}\" text-anchor=\"{a}\" font-family=\"Poppins\" font-weight=\"{w}\" font-size=\"{s}\" fill=\"{c}\">{t}</text>"
EXP="Em alguns contratos, a soma das<br>coparticipações no mês tem um <b style=\"font-weight:700;color:%s\">limite</b>.<br>Passou dele, você não paga a diferença."

T=540                                    # altura do teto
o=chao(1,PS,2)+chao(1,TE,2,f'height:{T}px')
o+=box(0,T,'',f'width:2160px;height:26px;background:{DD}')+box(0,1262,'',f'width:2160px;height:88px;background:#dfb09f')
# titulo no teto
o+=box(A,88,tit('Usou muito o plano?',OF,74,300,1.0,'-.045em')+tit('A conta<br>pode ter teto',GO,150,800,.96,'-.06em').replace('<div style="','<div style="margin-top:16px;'),'width:980px')
M='#a4491f'
perna=lambda x,c:rt(x-31,1100,62,150,24,c)+pa(f'M{x-31} 1206L{x+31} 1206L{x+38} 1264L{x-38} 1264Z',DD)
# rabo, pernas de tras, corpo
g_ir=tr('M1452 1010C1500 1030 1506 1090 1494 1140',GO,20)+ci(1492,1158,26,DD)
g_ir+=perna(930,'#d3a855')+perna(1322,'#d3a855')
g_ir+=pa('M800 1040C800 930 880 900 960 900L1330 900C1420 900 1466 960 1466 1040C1466 1120 1430 1150 1350 1150L900 1150C830 1150 800 1110 800 1040Z',GO)
g_ir+=perna(850,GO)+perna(1420,GO)
# pescoco dobrado no teto
g_ir+=tr(f'M880 1040L880 790C880 690 840 {T+100} 740 {T+100}L470 {T+100}',GO,146,'style="stroke-linecap:butt"')
# crina
g_ir+=tr(f'M958 980L958 780C958 640 890 {T+34} 750 {T+34}',M,18)
# manchas
for d in ('M832 960L900 940L930 990L890 1040L836 1020Z','M826 830L880 806L930 840L916 910L850 916Z','M856 720L916 716L936 770L884 786L838 764Z','M790 582L850 610L890 668L836 694L786 650Z','M690 588L756 584L756 644L706 664L676 630Z','M600 600L652 590L660 650L612 690L578 650Z','M690 684L750 676L776 706L700 712Z',
          'M960 930L1050 924L1076 990L1010 1036L946 1000Z','M1110 920L1210 916L1236 980L1160 1020L1096 980Z','M1270 924L1360 932L1392 990L1320 1030L1256 986Z','M990 1064L1080 1040L1120 1100L1060 1144L980 1130Z','M1170 1054L1250 1034L1290 1090L1240 1144L1150 1126Z','M1330 1060L1410 1030L1444 1070L1400 1130L1330 1120Z','M868 1076L930 1064L946 1120L890 1140Z'):
    g_ir+=pa(d,M,f'stroke="{M}" stroke-width="16" stroke-linejoin="round"')
# cabeca: amassada contra o teto, de cara emburrada
cab=pa('M130 -62C150 10 110 90 40 104C-10 140 -140 190 -196 158C-246 128 -226 62 -170 40C-120 20 -100 -34 -60 -58C-20 -76 110 -84 130 -62Z',GO)
for x in (18,92): cab+=tr(f'M{x} -52C{x+2} -76 {x-8} -84 {x-30} -84',M,24)+ci(x-38,-82,20,DD)                 # chifres dobrados pelo teto
cab+=pa('M96 -20C150 8 214 40 222 74C226 100 176 98 142 72C112 50 92 18 96 -20Z','#d3a855')+pa('M116 8C150 26 192 50 202 72C186 78 156 62 140 48C126 36 118 22 116 8Z',CL)
cab+=pa('M-196 158C-246 128 -226 62 -170 40C-130 24 -92 60 -84 100C-80 134 -96 148 -112 152C-150 168 -180 168 -196 158Z',CR)
cab+=ci(-178,84,9,DD)+ci(-140,74,9,DD)+tr('M-196 132C-170 112 -136 108 -104 120',DD,9)
cab+=ci(-14,22,36,OF)+ci(-25,32,18,DD)+pa('M-54 12C-48 -24 20 -28 26 14L-54 18Z',M)+tr('M-54 -12C-30 -30 4 -30 30 -10',DD,9)
g_ir+=em(cab,410,T+140,-4,1.08)
# etiqueta pendurada no pescoco
et=tr('M0 -120L0 -40',DD,6)+rt(-150,-46,300,190,22,OF)+ci(0,-20,11,PS)+tx(0,54,'a conta',58,TE,800,ls='-.05em')+ptx(0,104,'do mês',36,TX,500,'middle')
g_ir+=em(et,650,T+294,5,1.0)
# vaso
vaso=pa('M-86 0L86 0L64 150L-64 150Z',TE)+rt(-98,-26,196,44,12,RU)+''.join(tr(d,DD,12) for d in('M0 -26C-6 -90 -30 -120 -66 -140','M0 -26C6 -100 24 -140 60 -160','M0 -26L0 -120'))+pa('M-66 -140C-120 -150 -136 -186 -130 -214C-84 -206 -58 -180 -66 -140Z',M)+pa('M60 -160C64 -210 100 -230 134 -228C134 -188 108 -160 60 -160Z',M)
g_ir+=em(vaso,214,1114,0,1.0)
o+=g_(g_ir)
# slide 2
g=X(2)
o+=pg(2,6,GO)+olho(g+A,96,'O QUE É',GO)+box(g+A,144,tit('Teto de coparticipação',OF,75,800,1.0,'-.055em')+f'<div style="font:400 38px/1.46 Poppins;color:#f3dcc0;margin-top:34px">{EXP%GO}</div>','width:920px')
def linha(y,ic_,a,b,c,ct): return box(g+470,y,f'<div class="f" style="gap:24px;align-items:center">{quad(ic_,c,ct,96,28)}<div><div style="font:800 42px/1.1 Sora;letter-spacing:-.045em;color:{DD}">{a}</div><div style="font:500 32px/1.35 Poppins;color:{TX};margin-top:4px">{b}</div></div></div>','width:560px')
o+=linha(700,'arrow-line-up','Chegou no teto','a cobrança para ali',TE,GO)+linha(868,'check-fat','Passou do teto','o resto é perdoado',GO,TE)
render(__file__,o,N)
