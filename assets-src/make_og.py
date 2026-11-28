"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, foto real do Leo na máscara de pincel, selos verdadeiros (5.0 Google, 146 avaliações Treatwell)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
import logo as L
LOGO = L.LOGO.replace('<rect width="400" height="400" fill="#0A0907"/>', '')
MASK = L.mancha(seed=5, faixa=.86, norm=True, prof=.55)
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@500;600&family=Unbounded:wght@700;800&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#0B0A08;color:#F6EFE2;font-family:'IBM Plex Sans',sans-serif;position:relative}}
.hex{{position:absolute;right:-60px;top:-80px;width:760px;opacity:.28;color:#D2AE62}}
.foto{{position:absolute;right:40px;top:28px;width:470px;height:574px;clip-path:url(#m);background:#1D1913}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 25%}}
.logo{{position:absolute;left:46px;top:10px;width:330px;height:330px}}
.txt{{position:absolute;left:62px;top:318px;width:620px}}
h1{{font-family:Unbounded;font-weight:800;font-size:50px;line-height:1.08;letter-spacing:-.01em}}
h1 em{{font-style:normal;color:#E9CF94}}
p{{font-size:25px;color:#E8DCC6;margin-top:14px}}
.selos{{display:flex;gap:12px;margin-top:22px}}
.selos span{{border:2px solid #A9853F;border-radius:999px;padding:8px 18px;font-weight:600;font-size:21px;color:#E9CF94}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><clipPath id="m" clipPathUnits="objectBoundingBox"><path d="{MASK}"/></clipPath></svg>
<svg class="hex" viewBox="0 0 600 520" fill="none" stroke="currentColor" stroke-width="3"><path d="M150 40l52 30v60l-52 30-52-30V70z"/><path d="M254 40l52 30v60l-52 30-52-30V70z"/><path d="M358 40l52 30v60l-52 30-52-30V70z"/><path d="M462 40l52 30v60l-52 30-52-30V70z"/><path d="M202 130l52 30v60l-52 30-52-30v-60z"/><path d="M306 130l52 30v60l-52 30-52-30v-60z"/><path d="M410 130l52 30v60l-52 30-52-30v-60z"/><path d="M514 130l52 30v60l-52 30-52-30v-60z"/><path d="M254 220l52 30v60l-52 30-52-30v-60z"/><path d="M358 220l52 30v60l-52 30-52-30v-60z"/><path d="M462 220l52 30v60l-52 30-52-30v-60z"/></svg>
<div class="foto"><img src="{IMG}/hero.jpg"></div>
<div class="logo">{LOGO.replace('<svg ', '<svg width="330" height="330" ', 1)}</div>
<div class="txt"><h1>Fades and beards on <em>Burgh Quay</em></h1>
<p>Leonardo Cascão · Brazilian barber · Dublin 2</p>
<div class="selos"><span>5.0 on Google</span><span>146 reviews on Treatwell</span></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
