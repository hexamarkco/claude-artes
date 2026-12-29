"""Instrumentos e mixagem. Todo som é sintetizado por código, sem gravação nem música de terceiros, então não há direito autoral a resolver.

Em trilha(S):  S.batida(início, fim, harmonia, bpm, voz)   base que se repete
               S.add(S.sino(84), segundo, volume, lado)   efeito em um instante. lado de -1 (esquerda) a 1 (direita)
Notas em número MIDI (60 é o dó central). harmonia é uma lista de (acorde, baixo)."""
import math, os, subprocess, tempfile, wave
import numpy as np
from scipy import signal
SR = 48000; rng = np.random.default_rng(5); DUR = 0; N = 0; L = R = None
def novo(dur):
    global DUR, N, L, R, rng
    DUR = dur; N = int(SR*dur); L, R = np.zeros(N), np.zeros(N); rng = np.random.default_rng(5)
def add(s, st, g=1.0, pan=0.0):
    i = max(0, int(st*SR))
    if i >= N: return
    s = s[:N-i]*g; L[i:i+len(s)] += s*math.cos((pan+1)*math.pi/4)*1.414; R[i:i+len(s)] += s*math.sin((pan+1)*math.pi/4)*1.414
def T(d): return np.arange(int(SR*d))/SR
def hz(m): return 440*2**((m-69)/12)
def noise(n): return rng.standard_normal(n)
def filt(x, f, k): b, a = signal.butter(2, np.array(f)/(SR/2), k); return signal.lfilter(b, a, x)
def marimba(m, d=.7): t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t/.05)+.1*np.sin(2*np.pi*9.2*f*t)*np.exp(-t/.02))*np.minimum(t/.002, 1)*np.exp(-t/.17)
def rhodes(m, d=1.0): t = T(d); f = hz(m); return np.sin(2*np.pi*f*t+1.1*np.exp(-t/.25)*np.sin(2*np.pi*f*t)+.25*np.exp(-t/.04)*np.sin(2*np.pi*14*f*t))*np.minimum(t/.004, 1)*np.exp(-t/.6)*np.clip((d-t)/.06, 0, 1)
def baixo(m, d): t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.minimum(t/.008, 1)*np.exp(-t/.45)*np.clip((d-t)/.04, 0, 1)
def bumbo(f=50, d=.35): t = T(d); return np.sin(2*np.pi*(f*t+5*(1-np.exp(-t/.02))))*np.exp(-t/.1)
def choc(d=.08): t = T(d); return filt(noise(len(t)), [6000, 12500], 'band')*np.minimum(t/.01, 1)*np.exp(-t/.022)
def aro(): t = T(.07); return (np.sin(2*np.pi*1720*t)+.6*np.sin(2*np.pi*2480*t))*np.exp(-t/.009)+filt(noise(len(t)), 3000, 'high')*np.exp(-t/.004)*.4
def palma(): t = T(.2); e = sum(np.where(t >= o, np.exp(-(t-o)/.012), 0) for o in (0, .011, .022))+.5*np.where(t >= .03, np.exp(-(t-.03)/.05), 0); return filt(noise(len(t)), [900, 3800], 'band')*e
def whoosh(d, lo, hi, pk=.6): t = T(d)/d; e = np.where(t < pk, np.sin(np.pi/2*t/pk)**2, np.cos(np.pi/2*(t-pk)/(1-pk))**2); return filt(noise(len(t)), [lo, hi], 'band')*e
def sino(m, d=2.0): t = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/dc) for r, a, dc in [(1, 1, .9), (2, .45, .5), (2.76, .3, .3), (5.4, .12, .12)])*np.minimum(t/.002, 1)
def bip(f=1950, d=.09): t = T(d); return np.sin(2*np.pi*f*t)*np.minimum(t/.004, 1)*np.clip((d-t)/.01, 0, 1)
def pop(f0=300, f1=900, d=.12): t = T(d); f = f0+(f1-f0)*(t/d)**.6; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.04)*np.minimum(t/.003, 1)
def sobe(m0, m1, d): t = T(d); m = m0+(m1-m0)*(np.where(t/d < .5, 4*(t/d)**3, 1-(-2*t/d+2)**3/2)); ph = 2*np.pi*np.cumsum(hz(m))/SR; return (np.sin(ph)+.3*np.sin(2*ph))*np.minimum(t/.05, 1)*np.clip((d-t)/.05, 0, 1)
def tecla(): t = T(.04); return filt(noise(len(t)), [1200, 5000], 'band')*np.exp(-t/.006)

def corda(m, d=1.1, br=.5):
    p = SR/hz(m); k = int(p)-1; f = p-int(p); n = int(SR*d); x = np.zeros(n); x[:k] = filt(noise(k), 5200, 'low')
    h = np.convolve([br/2, 1-br, br/2], [1-f, f]); a = np.zeros(k+4); a[0] = 1; a[k:k+4] = -.993*h
    y = signal.lfilter([1], a, x); return y/np.max(np.abs(y))*np.clip((d-T(d)[:n])/.1, 0, 1)
def caixinha(m, d=1.4): t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t/.35)+.18*np.sin(6*np.pi*f*t)*np.exp(-t/.2))*np.minimum(t/.003, 1)*np.exp(-t/.6)
def pad(ms, d): t = T(d); s = sum(np.sin(2*np.pi*hz(m+x)*t)+.2*np.sin(4*np.pi*hz(m+x)*t) for m in ms for x in (-.1, 0, .1)); return s*np.minimum(t/.35, 1)*np.clip((d-t)/.4, 0, 1)/(3*len(ms))
def batida(ini, fim, harm, bpm=112, voz='marimba', v=1.0, padrao=(0, 3, 6), clave=None, k0=0):
    """Base que se repete por compasso. harm é uma lista de (acorde, baixo)."""
    B = 60/bpm; f = {'marimba': marimba, 'rhodes': rhodes, 'corda': corda, 'caixinha': caixinha}[voz]; k = 0
    while ini+k*4*B < fim-.05:
        c, b0 = harm[(k+k0) % len(harm)]; s0 = ini+k*4*B
        def on(b, x, g, p=0):
            if s0+b*B < fim: add(x, s0+b*B, g*v, p)
        for q in range(8):
            on(q/2, choc(), .05 if q % 2 else .03, .4)
            if q in padrao: [on(q/2, f(n+(12 if voz == 'marimba' else 0), .5), .05, -.25) for n in c]
            if q in (0, 3, 6): on(q/2, baixo(b0 if q != 3 else b0+7, .42), .25)
            if q in (0, 4): on(q/2, bumbo(), .32)
            if q in (2, 6): on(q/2, aro() if clave else palma(), .09, -.1)
        k += 1
def reverb(x, d=1.0, m=.12): t = T(d); ir = filt(noise(len(t)), 6500, 'low')*np.exp(-t/(d/5)); ir /= np.sqrt(np.sum(ir**2)); return x*(1-m)+signal.fftconvolve(x, ir)[:len(x)]*m*1.2
def mixar(vid, out):
    mx = np.stack([filt(reverb(c), 35, 'high') for c in (L, R)], 1); t = np.arange(N)/SR; mx *= (np.clip((DUR-t)/.6, 0, 1)*np.clip(t/.01, 0, 1))[:, None]
    mx *= .14/np.sqrt(np.mean(mx**2)); mx = np.tanh(mx*1.2)/1.2; mx *= min(1, 10**(-2.5/20)/np.max(np.abs(mx)))
    w_ = os.path.join(tempfile.mkdtemp(), 'som.wav')
    with wave.open(w_, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', w_, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', out], check=True); os.remove(w_); print('som ok')
