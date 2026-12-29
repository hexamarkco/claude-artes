# Slide 3, o exemplo de teto. Usa a foto do próprio 03.jpg e redesenha só o cartão, na mesma posição
import pathlib, sys
aqui = pathlib.Path(__file__).resolve().parent
raiz = next(p for p in aqui.parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
src = aqui.parent / '03.jpg'
card = (f'<div style="font:600 25px Poppins;letter-spacing:.16em;color:{GO}">NA PRÁTICA</div>'
        f'<div style="font:800 78px/1.02 Sora;letter-spacing:-.04em;color:{OF};margin-top:26px">Um exemplo<br>de teto</div>'
        f'<div style="font:400 35px/1.46 Poppins;color:#F3D9B8;margin-top:30px"><b style="font-weight:600;color:{GO}">R$ 120 por pessoa, por mês</b>, em um<br>contrato com coparticipação total.</div>')
html = img(0, 0, 1080, str(src)) + box(92, 640, card, 'width:860px;height:440px;box-sizing:border-box;padding:44px 56px 0;background:#2E1A11;border-radius:36px')
fotografar(html, 1080).save(src, quality=93, subsampling=0)
