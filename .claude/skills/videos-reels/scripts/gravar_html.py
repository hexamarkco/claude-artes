"""Plano reserva para quem não tem skia: grava uma animação feita em HTML, CSS, SVG ou canvas, quadro a quadro.

A página precisa definir window.quadro = (t) => { ... } que desenha o instante t em segundos, sem depender do relógio.
Nada de animação CSS solta nem setTimeout, porque o tempo quem manda é a gravação.

    python gravar_html.py cena.html 24 saida-mudo.mp4        (página, duração em segundos, arquivo)

Os vídeos aprovados foram feitos com cena.py. Este caminho é mais lento e só foi testado com uma animação curta."""
import os, pathlib, subprocess, sys, time
def main(pagina, dur, out, fps=30, w=1080, h=1920):
    from playwright.sync_api import sync_playwright
    n = round(float(dur) * fps); t0 = time.time()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(fps), '-i', '-', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        k = dict(args=['--allow-file-access-from-files'])
        if os.environ.get('KIFER_CHROME'): k = dict(executable_path=os.environ['KIFER_CHROME'], args=k['args'] + ['--no-sandbox'])
        b = p.chromium.launch(**k); g = b.new_page(viewport={'width': w, 'height': h}); g.goto(pathlib.Path(pagina).resolve().as_uri()); g.evaluate('document.fonts.ready')
        for i in range(n): g.evaluate('t => window.quadro(t)', i / fps); ff.stdin.write(g.screenshot(type='jpeg', quality=97))
        b.close()
    ff.stdin.close(); assert ff.wait() == 0; print('ok', out, n, 'quadros em', round(time.time() - t0), 's')
if __name__ == '__main__':
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    main(*sys.argv[1:4])
