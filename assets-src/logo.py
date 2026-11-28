"""Logo da Cascão Barbershop em vetor, redesenhado a partir da foto de perfil do Instagram @cascao_barber.
Mancha dourada de pincel com bordas rasgadas, "CASCÃO" em letra de faroeste com esporas (Sancreek, OFL),
"Barbershop" em script (Norican, OFL), dois arcos de floreio e a tesoura na ponta do arco de baixo.
As letras viram curvas (path), então o SVG não depende de fonte instalada.
Uso: from logo import LOGO, MANCHA_PATH, SWASH_PATH, TESOURA"""
import math, pathlib, random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = pathlib.Path(__file__).resolve().parent
F = HERE / "fontes-logo"


def texto(fonte, s, x, y, tam, track=0.0, larg_max=None):
    """Converte o texto em um path SVG. (x, y) = início da linha de base. Retorna (d, largura)."""
    f = TTFont(F / fonte)
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    esc = tam / upm
    nomes = [cmap[ord(c)] for c in s]
    adv = sum(f["hmtx"][n][0] for n in nomes) * esc + track * tam * (len(s) - 1)
    sx = esc
    if larg_max and adv > larg_max:
        sx = esc * larg_max / adv; adv = larg_max
    pen = SVGPathPen(gs)
    cx = x
    for n in nomes:
        tp = TransformPen(pen, (sx, 0, 0, -esc, cx, y))
        gs[n].draw(tp)
        cx += f["hmtx"][n][0] * sx + track * tam
    return pen.getCommands(), adv


def borda(x0, x1, y, para_dentro, rnd, prof=26):
    """Borda rasgada de pincel: trechos horizontais de tamanho variado, cada um numa profundidade,
    com dentes finos entre eles (as cerdas). para_dentro = +1 (desce) ou -1 (sobe)."""
    pts = []; x = x0; passo = 1 if x1 > x0 else -1
    while (x1 - x) * passo > 0:
        L = 4 + rnd.random() ** 1.8 * 34
        fundo = rnd.random() ** 2.2 * prof
        xa = x + passo * L
        if (x1 - xa) * passo < 0: xa = x1
        # dente: entra, corre na horizontal com leve inclinação, sai
        inc = (rnd.random() - .5) * 8
        pts.append((x + passo * (2 + rnd.random() * 4), y + para_dentro * fundo))
        pts.append((xa - passo * (2 + rnd.random() * 4), y + para_dentro * max(fundo + inc, 0)))
        if rnd.random() < .15:  # cerda fina para fora
            pts.append((xa - passo * 1, y - para_dentro * (2 + rnd.random() * 4)))
        x = xa
    return pts


def mancha(cx=200, cy=200, r=196, faixa=0.62, seed=11, norm=False, prof=1.0):
    """Mancha de pincel: círculo cortado por cima e por baixo com bordas rasgadas na horizontal."""
    rnd = random.Random(seed)
    top = cy - r * faixa; bot = cy + r * faixa
    a0 = math.asin(faixa)
    xr = cx + r * math.cos(a0); xl = cx - r * math.cos(a0)
    pts = []
    for i in range(41):  # lado direito, de cima para baixo
        a = -a0 + 2 * a0 * i / 40
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts += borda(xr, xl, bot, -1, rnd, prof=26 * prof)          # baixo, da direita para a esquerda
    for i in range(41):  # lado esquerdo, de baixo para cima
        a = math.pi - a0 + 2 * a0 * i / 40
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts += borda(xl, xr, top, +1, rnd, prof=34 * prof)  # cima, da esquerda para a direita
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    if norm:  # versão 0..1 para clip-path em objectBoundingBox (máscara de foto)
        xs = [x for x, _ in pts]; ys = [y for _, y in pts]
        x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
        return "M" + " L".join(f"{(x - x0) / w:.4f} {(y - y0) / h:.4f}" for x, y in pts) + "Z"
    riscos = []  # riscos soltos de pincel fora da mancha, como no original
    for k in range(14):
        lado = top if k % 2 == 0 else bot
        x = xl + 30 + rnd.random() * (xr - xl - 60)
        w = 8 + rnd.random() * 30; h = 1.4 + rnd.random() * 2
        off = (-8 - rnd.random() * 10) if lado == top else (6 + rnd.random() * 10)
        riscos.append(f"M{x:.1f} {lado + off:.1f}h{w:.1f}l-1 {h:.1f}h{-w + 2:.1f}Z")
    for k in range(22):  # falhas pretas do pincel por dentro, perto das bordas
        lado = top if k % 3 == 0 else bot
        x = xl + 24 + rnd.random() * (xr - xl - 48)
        w = 5 + rnd.random() * 22; h = 1.4 + rnd.random() * 2.2
        off = (10 + rnd.random() * 14) if lado == top else (-7 - rnd.random() * 8)
        riscos.append(f"M{x:.1f} {lado + off:.1f}h{w:.1f}l-1 {h:.1f}h{-w + 2:.1f}Z")
    return d, "".join(riscos)


MANCHA_PATH, RISCOS = mancha()

# Tesoura pequena (como a do fim do floreio do logo). Centro em (0,0), aponta para a direita.
TESOURA = ('<g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">'
           '<circle cx="-9" cy="-5" r="4.2"/><circle cx="-9" cy="6" r="4.2"/>'
           '<path d="M-5.5 -3 L13 5 M-5.5 4 L13 -4"/></g>')


def logo_svg():
    cas, w1 = texto("Sancreek-Regular.ttf", "CASCÃO", 0, 0, 80, track=0.05)
    x1 = 200 - w1 / 2
    cas, _ = texto("Sancreek-Regular.ttf", "CASCÃO", x1, 180, 80, track=0.05)
    bar, w2 = texto("Norican-Regular.ttf", "Barbershop", 0, 0, 66)
    x2 = 204 - w2 / 2
    bar, _ = texto("Norican-Regular.ttf", "Barbershop", x2, 266, 66)
    # floreio de cima: nasce na esquerda, passa por cima do "arbershop" e sobe na direita
    global SW1, SW2
    sw1 = "M84 212 C150 206 236 206 318 190 C326 188 330 192 322 195 C246 214 158 216 90 217 Z"
    # floreio de baixo: maior, termina na tesoura
    sw2 = "M84 292 C118 286 132 302 196 300 C246 298 282 290 312 282 C292 296 256 306 206 310 C150 314 122 298 90 298 Z"
    SW1, SW2 = sw1, sw2
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
        '<defs><linearGradient id="lg-ouro" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#5F4419"/><stop offset=".45" stop-color="#946F31"/>'
        '<stop offset=".7" stop-color="#A9853F"/><stop offset="1" stop-color="#6E5020"/></linearGradient></defs>'
        '<rect width="400" height="400" fill="#0A0907"/>'
        f'<path d="{MANCHA_PATH}" fill="url(#lg-ouro)"/>'
        f'<path d="{RISCOS}" fill="#0A0907" opacity=".9"/>'
        f'<g fill="#FBF6EC"><path d="{cas}"/><path d="{bar}"/><path d="{sw1}"/><path d="{sw2}"/></g>'
        f'<g transform="translate(326 282) rotate(-14)" color="#FBF6EC">{TESOURA}</g>'
        '</svg>'
    )


LOGO = logo_svg()

if __name__ == "__main__":
    (HERE / "logo-teste.svg").write_text(LOGO, encoding="utf-8")
    print("ok", len(LOGO))
