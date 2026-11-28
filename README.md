# Cascão Barber · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE`, `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - Logo em vetor em `assets-src/logo.py`: mancha de pincel gerada, "CASCÃO" (Sancreek) e "Barbershop" (Norican) em curvas (`assets-src/fontes-logo/`, OFL), floreios e tesoura. A mesma mancha, normalizada, vira as máscaras de foto (`M_HERO`, `M_LEO`...).
- `python3 assets-src/make_og.py`: gera `og-image.jpg`.
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia; o Google mostra +353 86 455 7500 (vira `353864557500`).
- Horário (`HORARIO` no script) vem do app de agenda dele (InBarber). Teste de horário: `index.html?t=19:30&d=6` (hora e dia da semana, 0 = domingo).
- Preços do montador (`estado()`): Haircut €30/30 min, Beard €25/30, Haircut & Beard €55/60, Eyebrow €10/10, Keratin €50/60 (app InBarber); Shave €20/10 (Treatwell).
- Fotos (`img/`): frames dos reels do @cascao_barber (vídeo da VERIX STUDIO, collabs com @dye_campos) e posts de foto dele. Nenhuma criança, nenhum banco de imagem.
