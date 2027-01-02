import math, os, subprocess, wave
from marca_kifer import AQUI, B
import numpy as np
from scipy import signal

# Trilha original da cartinha de Natal, composta por código (sem gravação de terceiros).
# Sincronizada com o vídeo video.py: envelope, aba, carta, escrita, coração e selo.
VID = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/quadrada-sem-som.mp4'
OUT = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/quadrada.mp4'
WAV = B + '/trilha-natal.wav'
SR, DUR = 48000, 12.5
N = int(SR * DUR)
rng = np.random.default_rng(25)
t_all = np.arange(N) / SR

# horários da escrita, tirados do próprio gerador do vídeo
MOT = AQUI + '/video.py'
G = {'__name__': 'trilha', '__file__': MOT}
exec(open(MOT).read(), G)
WRITE = [(a, b) for (_, _, a, b) in G['sched']]

L = np.zeros(N); R = np.zeros(N)

def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    sig = sig[:N - i] * gain
    l = math.cos((pan + 1) * math.pi / 4); r = math.sin((pan + 1) * math.pi / 4)
    L[i:i + len(sig)] += sig * l * 1.414
    R[i:i + len(sig)] += sig * r * 1.414

def midi(m): return 440.0 * 2 ** ((m - 69) / 12)

def env_ad(n, a=0.004, d=1.2):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-t / d)

def caixinha(m, dur=1.6, vel=1.0):
    """Caixinha de música / celesta: parciais com leve inarmonia e decaimento rápido."""
    n = int(SR * dur); t = np.arange(n) / SR; f = midi(m)
    s = (np.sin(2*np.pi*f*t) + 0.45*np.sin(2*np.pi*2.0*f*t)*np.exp(-t/0.35)
         + 0.18*np.sin(2*np.pi*3.0*f*t)*np.exp(-t/0.2) + 0.12*np.sin(2*np.pi*4.17*f*t)*np.exp(-t/0.12))
    return s * env_ad(n, 0.003, 0.75) * vel

def pad(ms, dur):
    """Colchão suave: notas do acorde com leve desafinação, ataque e soltura lentos."""
    n = int(SR * dur); t = np.arange(n) / SR
    s = np.zeros(n)
    for m in ms:
        f = midi(m)
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            s += np.sin(2*np.pi*ff*t) + 0.25*np.sin(2*np.pi*2*ff*t)
    a = np.minimum(t / 0.6, 1); r = np.minimum((dur - t) / 0.7, 1)
    return s * a * np.clip(r, 0, 1) / (len(ms) * 3)

def baixo(m, dur):
    n = int(SR * dur); t = np.arange(n) / SR; f = midi(m)
    s = np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t)
    return s * np.minimum(t / 0.02, 1) * np.exp(-t / 1.4) * np.clip((dur - t) / 0.3, 0, 1)

def ruido(n): return rng.standard_normal(n)

def bandpass(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR/2), hi / (SR/2)], 'band'); return signal.lfilter(b, a, x)

def lowpass(x, hi, order=2):
    b, a = signal.butter(order, hi / (SR/2), 'low'); return signal.lfilter(b, a, x)

def guizo(dur=0.25):
    """Guizo leve (sininho de trenó) feito com ruído agudo e alguns parciais metálicos."""
    n = int(SR * dur); t = np.arange(n) / SR
    s = bandpass(ruido(n), 5500, 11000) * np.exp(-t / 0.05)
    for f in (6100, 7350, 8900):
        s += 0.25 * np.sin(2*np.pi*f*t + rng.uniform(0, 6)) * np.exp(-t / 0.08)
    return s * np.minimum(t / 0.002, 1)

# ------------------------------------------------------------- música (Ré maior, 100 bpm)
BEAT = 0.6; BAR = 4 * BEAT; T0 = 0.3        # o 5º compasso cai junto com o selo (~9,9 s)
chords = [([62, 66, 69], 50), ([59, 62, 66], 47), ([55, 59, 62], 43), ([57, 61, 64, 67], 45)]
mel = [
    [(0, 69, 1), (1, 66, .5), (1.5, 69, .5), (2, 74, 1.5), (3.5, 73, .5)],
    [(0, 71, 1), (1, 66, .5), (1.5, 71, .5), (2, 74, 1), (3, 73, .5), (3.5, 71, .5)],
    [(0, 71, 1), (1, 67, .5), (1.5, 71, .5), (2, 76, 1), (3, 74, .5), (3.5, 71, .5)],
    [(0, 69, 1), (1, 73, .5), (1.5, 76, .5), (2, 79, 1), (3, 76, .5), (3.5, 73, .5)],
]
for bi, ((notes, bass), line) in enumerate(zip(chords, mel)):
    st = T0 + bi * BAR
    add(pad(notes, BAR + 0.5), st, 0.16 if bi else 0.10)
    if bi >= 1:
        add(baixo(bass - 12 + 12, BAR), st, 0.22)
    for (b, m, d) in line:
        vel = 0.9 if b in (0, 2) else 0.7
        if bi == 0 and b < 2: vel *= 0.6           # começa mais baixinho, enquanto o envelope chega
        add(caixinha(m, 1.4 + d * 0.3, vel), st + b * BEAT, 0.20, pan=-0.25 if m % 2 else 0.25)
    if bi >= 1:  # guizos discretos nos contratempos
        for k in range(8):
            add(guizo(), st + k * BEAT / 2 + BEAT / 2 * (k % 2 == 0) * 0, 0.035 if k % 2 else 0.02, pan=0.5)

# compasso final: acorde de Ré no selo, arpejo de brilho e caixinha sustentada
FIN = T0 + 4 * BAR
add(pad([62, 66, 69, 74], DUR - FIN), FIN, 0.18)
add(baixo(38, DUR - FIN), FIN, 0.28)
for k, m in enumerate([74, 78, 81, 86, 90]):
    add(caixinha(m, 2.2, 0.8), FIN + 0.35 + k * 0.07, 0.17, pan=-0.4 + k * 0.2)
add(caixinha(78, 2.6, 1.0), FIN, 0.22)

# ------------------------------------------------------------- efeitos sincronizados
def whoosh(dur, lo=300, hi=2200, peak=0.6):
    n = int(SR * dur); t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    e = np.where(t / dur < peak, np.sin(np.pi/2 * t / (dur*peak)) ** 2, np.cos(np.pi/2 * (t - dur*peak) / (dur*(1-peak))) ** 2)
    return bandpass(ruido(n), lo, hi) * e

def papel(dur, dens=40):
    """Farfalhar de papel: estalinhos curtos de ruído filtrado."""
    n = int(SR * dur); s = np.zeros(n)
    for _ in range(int(dens * dur)):
        i = rng.integers(0, n - 800); ln = rng.integers(150, 700)
        g = rng.uniform(0.3, 1.0) * np.sin(np.pi * i / n)
        s[i:i+ln] += bandpass(ruido(ln), 1500, 7000) * np.hanning(ln) * g
    return s

def baque(dur=0.35, f=90):
    n = int(SR * dur); t = np.arange(n) / SR
    tone = np.sin(2*np.pi*(f + 60*np.exp(-t/0.03))*t) * np.exp(-t / 0.09)
    click = lowpass(ruido(n), 1800) * np.exp(-t / 0.012)
    return tone + 0.4 * click

add(whoosh(0.9, 200, 1500), 0.15, 0.10, pan=0.2)                 # envelope chega
add(papel(0.65, 55), 1.15, 0.10, pan=0.1)                          # aba abrindo
add(whoosh(0.5, 900, 4000), 1.2, 0.05)
add(papel(0.75, 30) + whoosh(0.75, 1200, 5000) * 0.6, 1.85, 0.09)  # carta saindo
add(whoosh(0.8, 400, 2500), 2.6, 0.08, pan=-0.2)                   # carta vindo para a frente
add(baque(0.3, 120), 3.38, 0.10)                                   # carta pousa
for k, m in enumerate([81, 83, 86, 88]):                           # ramo entrando, brilhinho
    add(caixinha(m, 0.9, 0.5), 3.05 + k * 0.06, 0.06, pan=0.6)

# caneta riscando o papel durante a escrita
pen = np.zeros(N)
for a, b in WRITE:
    i0, i1 = int(a * SR), int(b * SR)
    n = i1 - i0
    if n <= 0: continue
    base = bandpass(ruido(n), 2500, 7500)
    tt = np.arange(n) / SR
    mod = 0.55 + 0.45 * np.sin(2*np.pi*rng.uniform(6, 9)*tt + rng.uniform(0, 6)) ** 2
    mod *= 0.7 + 0.3 * np.sin(2*np.pi*rng.uniform(1.5, 2.5)*tt) ** 2
    fade = np.minimum(np.minimum(tt / 0.03, (n/SR - tt) / 0.05), 1)
    pen[i0:i1] += base * mod * fade
add(pen, 0, 0.045, pan=-0.15)

# selo de cera carimbado e brilho do anel
SEAL = 9.8 + 0.6 * 0.35
add(baque(0.5, 70), SEAL, 0.30)
add(lowpass(ruido(int(SR * 0.08)), 900) * np.exp(-np.arange(int(SR*0.08))/SR/0.02), SEAL, 0.10)
add(whoosh(0.7, 3000, 12000, 0.15), SEAL + 0.25, 0.05)

# ------------------------------------------------------------- reverb, mixagem e master
def reverb(x, secs=1.8, mix=0.22):
    n = int(SR * secs); t = np.arange(n) / SR
    ir = lowpass(ruido(n), 6000) * np.exp(-t / (secs / 5))
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = signal.fftconvolve(x, ir)[:len(x)]
    return x * (1 - mix) + wet * mix * 1.2

L = reverb(L); R = reverb(R)
b, a = signal.butter(2, 35 / (SR/2), 'high'); L = signal.lfilter(b, a, L); R = signal.lfilter(b, a, R)
fade = np.clip((DUR - t_all) / 1.2, 0, 1) ** 1.5
fade *= np.clip(t_all / 0.05, 0, 1)
L *= fade; R *= fade
mx = np.stack([L, R], 1)
# compressor/limitador simples e pico em -1 dBFS
rms = np.sqrt(np.mean(mx ** 2))
mx *= 0.13 / rms
mx = np.tanh(mx * 1.3) / 1.3
pk = np.max(np.abs(mx))
if pk > 10 ** (-1.5 / 20): mx *= 10 ** (-1.5 / 20) / pk
pcm = (mx * 32767).astype(np.int16)
os.makedirs(os.path.dirname(WAV), exist_ok=True)
with wave.open(WAV, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VID, '-i', WAV, '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest',
                '-movflags', '+faststart', OUT], check=True)
print('ok', OUT, 'escrita', WRITE[0][0], '->', WRITE[-1][1], 'selo', SEAL)
