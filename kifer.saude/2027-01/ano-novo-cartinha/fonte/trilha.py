"""Trilha original da cartinha de Ano Novo, composta por código (sem gravação de terceiros).
120 bpm, Sol maior. Tique-taque, meia-noite em 2,0 s, festa, tiques da lista em 10,0 s, final em 14,0 s."""
import math, runpy, subprocess, wave
import numpy as np
from scipy import signal
import os
from marca_kifer import AQUI, B
D = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/'
VID, OUT, WAV = D+'stories-sem-som.mp4', D+'stories.mp4', B+'/trilha-ano-novo.wav'
V = runpy.run_path(AQUI+'/video.py', run_name='trilha')
SR, DUR = 48000, V['DUR']; N = int(SR*DUR); rng = np.random.default_rng(2027)
L, R = np.zeros(N), np.zeros(N)
def add(s, st, g=1.0, pan=0.0):
    i = int(st*SR); s = s[:max(0, N-i)]*g
    L[i:i+len(s)] += s*math.cos((pan+1)*math.pi/4)*1.414; R[i:i+len(s)] += s*math.sin((pan+1)*math.pi/4)*1.414
def T(d): return np.arange(int(SR*d))/SR
def hz(m): return 440*2**((m-69)/12)
def noise(n): return rng.standard_normal(n)
def filt(x, f, kind): b, a = signal.butter(2, np.array(f)/(SR/2), kind); return signal.lfilter(b, a, x)
def caixinha(m, d=1.6):
    t = T(d); f = hz(m)
    return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t/.35)+.18*np.sin(6*np.pi*f*t)*np.exp(-t/.2)+.1*np.sin(2*np.pi*4.17*f*t)*np.exp(-t/.12))*np.minimum(t/.003, 1)*np.exp(-t/.7)
def corda(m, d=1.1, br=.5):
    """Corda dedilhada (Karplus-Strong), som de cavaquinho/ukulele."""
    p = SR/hz(m); k = int(p)-1; f = p-int(p); n = int(SR*d); x = np.zeros(n); x[:k] = filt(noise(k), 5200, 'low')
    h = np.convolve([br/2, 1-br, br/2], [1-f, f]); a = np.zeros(k+4); a[0] = 1; a[k:k+4] = -.993*h   # afinação exata
    y = signal.lfilter([1], a, x); return y/np.max(np.abs(y))*np.clip((d-T(d)[:n])/.1, 0, 1)
def pad(ms, d):
    t = T(d); s = sum(np.sin(2*np.pi*hz(m+x)*t)+.2*np.sin(4*np.pi*hz(m+x)*t) for m in ms for x in (-.1, 0, .1))
    return s*np.minimum(t/.35, 1)*np.clip((d-t)/.5, 0, 1)/(3*len(ms))
def baixo(m, d):
    t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.1*np.sin(6*np.pi*f*t))*np.minimum(t/.012, 1)*np.exp(-t/.5)*np.clip((d-t)/.05, 0, 1)
def bumbo(f=52, d=.3): t = T(d); return np.sin(2*np.pi*(f*t+5*(1-np.exp(-t/.02))))*np.exp(-t/.09)
def chocalho(d=.09): t = T(d); return filt(noise(len(t)), [5500, 12000], 'band')*np.minimum(t/.012, 1)*np.exp(-t/.025)
def palma():
    t = T(.2); e = sum(np.where(t >= o, np.exp(-(t-o)/.012), 0) for o in (0, .011, .022))+.5*np.where(t >= .03, np.exp(-(t-.03)/.05), 0); return filt(noise(len(t)), [900, 3800], 'band')*e
def whoosh(d, lo, hi, pk=.6):
    t = T(d)/d; e = np.where(t < pk, np.sin(np.pi/2*t/pk)**2, np.cos(np.pi/2*(t-pk)/(1-pk))**2); return filt(noise(len(t)), [lo, hi], 'band')*e
def papel(d, dens):
    n = int(SR*d); s = np.zeros(n)
    for _ in range(int(dens*d)):
        i, l = rng.integers(0, n-800), rng.integers(150, 700); s[i:i+l] += filt(noise(l), [1500, 7000], 'band')*np.hanning(l)*rng.uniform(.3, 1)*np.sin(np.pi*i/n)
    return s
def tique(f):
    t = T(.06); return (np.sin(2*np.pi*f*t)*.8+np.sin(2*np.pi*f*2.7*t)*.4)*np.exp(-t/.008)+filt(noise(len(t)), 3000, 'high')*np.exp(-t/.002)*.4
def sino(m, d=3.0):
    t = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/dc) for r, a, dc in [(.5, .5, 1.6), (1, 1, 1.2), (1.25, .3, .8), (1.5, .35, .7), (2, .5, .6), (2.74, .22, .35), (4.07, .12, .2)])*np.minimum(t/.002, 1)
def rojao(far=1.0):
    """Fogo distante: estouro grave e chuva de estalinhos."""
    t = T(1.5); s = filt(noise(len(t)), 420, 'low')*np.exp(-t/.13)*2.2*np.minimum(t/.004, 1)
    for _ in range(38):
        i = int(SR*(.12+rng.beta(1.5, 3)*1.2)); l = 240
        s[i:i+l] += filt(noise(l), [2500, 9000], 'band')*np.exp(-np.arange(l)/50)*rng.uniform(.15, .6)*(1-i/len(t))
    return s*far

# ---- antes da meia-noite: tique-taque e uma nota de expectativa
for i, a in enumerate([1.0, 1.2, 1.4, 1.6, 1.8]): add(tique(2300 if i % 2 == 0 else 1750), a-.03, .22+.03*i, -.15+.3*(i % 2)); add(corda(62, .5), a-.03, .05+.025*i)
add(tique(2300), .4, .1); add(tique(1750), .7, .13); add(pad([50, 57, 62], 2.1), 0, .13)
add(whoosh(.85, 200, 1500), .1, .1, .1); add(whoosh(.7, 1500, 7000, .95), 1.3, .06)
# ---- meia-noite
add(sino(67), 2.0, .20); add(sino(74, 2.2), 2.0, .07, .2); add(bumbo(45, .5), 2.0, .5)
# ---- música: 6 compassos de 2 s (Sol, Mi menor, Dó, Ré, Sol/Si, Dó-Ré) e acorde final
B = .5
harm = [([55, 62, 67, 71], 43), ([55, 64, 67, 71], 40), ([55, 60, 64, 72], 48), ([57, 62, 66, 74], 50), ([59, 62, 67, 74], 47), ([60, 64, 67, 72], 48)]
mel = [[(0, 79), (1, 83), (1.5, 81), (2, 79), (3, 74), (3.5, 76)], [(0, 79), (1.5, 76), (2, 83), (3, 81), (3.5, 79)], [(0, 76), (1, 79), (1.5, 84), (2.5, 83), (3, 81), (3.5, 79)],
       [(0, 81), (1, 78), (1.5, 81), (2, 86), (3.5, 83)], [(0, 86), (1, 83), (1.5, 79), (2, 81), (2.5, 83), (3.5, 79)], [(0, 84), (1, 83), (1.5, 79), (2, 81), (2.5, 83), (3, 84), (3.5, 86)]]
for k, ((ch, bs), m) in enumerate(zip(harm, mel)):
    st = 2+k*4*B
    parts = [(0, 4, ch, bs)] if k < 5 else [(0, 2, ch, bs), (2, 4, [57, 62, 66, 74], 50)]
    for b0, b1, c, bb in parts:
        add(pad(c, (b1-b0)*B+.3), st+b0*B, .13)
        for b in np.arange(b0, b1, 1.0): add(baixo(bb if b % 2 == 0 else bb+7, .48), st+b*B, .20)
        for b in np.arange(b0, b1, .5):      # batida de cavaquinho
            dn = b % 1 == 0; vel = .075 if b % 2 == 0 else .055 if dn else .06
            for j, n in enumerate(c if dn else c[::-1][:3]): add(corda(n+(12 if n < 60 else 0), .55), st+b*B+j*.011, vel, .3)
    if k: 
        for b in (0, 2): add(bumbo(), st+b*B, .3)
        for b in (1, 3): add(palma(), st+b*B, .085, -.1)
    for q in range(8): add(chocalho(), st+q*B/2, .05 if q % 2 else .03, .4)
    for b, n in m: add(caixinha(n, 1.3), st+b*B, .15 if b % 1 == 0 else .12, -.25)
# ---- final
F = 14.0
add(pad([55, 62, 67, 71, 74], DUR-F), F, .17); add(baixo(43, 2.5), F, .3); add(bumbo(45, .5), F, .42); add(sino(79, 3), F, .10); add(palma(), F, .1)
for j, n in enumerate([55, 62, 67, 71, 74, 79]): add(corda(n, 2.6, .4), F+j*.028, .12, .2)
for j, n in enumerate([79, 83, 86, 91, 95]): add(caixinha(n, 2.4), F+.5+j*.125, .12, -.4+.2*j)
for j, n in enumerate([91, 86, 83, 79]): add(caixinha(n, 2), F+1.5+j*.25, .08, .3-.2*j)
# ---- efeitos no tempo do vídeo
for x, y, r_, t0, *_ in V['FOGOS']: add(rojao(), t0-.02, .085*min(1.5, r_/160)*(1 if t0 < 14 else .75), (x-540)/700)
add(whoosh(.7, 700, 4000, .4), 2.12, .06, .3); add(tique(900), 2.85, .12, .4)
add(papel(.6, 55), V['A0'], .09); add(papel(.6, 32)+whoosh(.6, 1200, 5000)*.5, V['S0'], .08); add(whoosh(.7, 400, 2500), V['F0'], .07, -.2); add(bumbo(110, .2), V['F1']-.03, .1)
add(whoosh(.35, 3000, 11000, .2), 4.6, .06, .6)
n = N-int(4.6*SR); ch = noise(n)*(rng.random(n) < .004); add(filt(ch, [3500, 11000], 'band')*np.clip(np.arange(n)/SR/.3, 0, 1), 4.6, .06, .6)
def risca(a, b, g):
    t = T(b-a); s = filt(noise(len(t)), [2500, 7500], 'band')*(.5+.5*np.sin(2*np.pi*7.3*t+a)**2)*(.7+.3*np.sin(2*np.pi*2.1*t)**2)
    add(s*np.clip(np.minimum(t/.03, (b-a-t)/.05), 0, 1), a, g, -.15)
V['preparar'].__globals__['PAPERIM'], sched = V['montar_carta']()
for it in sched: risca(it[3], it[4], .038)
risca(F+.1, F+1.15, .03)
for i in range(4): add(caixinha([79, 83, 86, 91][i], 1.2), V['TICK0']+i*V['TICKD'], .12, .1); add(tique(1500), V['TICK0']+i*V['TICKD'], .1)

def reverb(x, d=1.5, m=.17):
    t = T(d); ir = filt(noise(len(t)), 6000, 'low')*np.exp(-t/(d/5)); ir /= np.sqrt(np.sum(ir**2)); return x*(1-m)+signal.fftconvolve(x, ir)[:len(x)]*m*1.2
mx = np.stack([filt(reverb(c), 35, 'high') for c in (L, R)], 1)
t = np.arange(N)/SR; mx *= (np.clip((DUR-t)/1.0, 0, 1)**1.3*np.clip(t/.04, 0, 1))[:, None]
mx *= .14/np.sqrt(np.mean(mx**2)); mx = np.tanh(mx*1.2)/1.2; mx *= min(1, 10**(-3.5/20)/np.max(np.abs(mx)))
with wave.open(WAV, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VID, '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', OUT], check=True)
print('ok', OUT, 'baixo/pico', np.max(np.abs(mx)))
