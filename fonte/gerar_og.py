"""Imagem de compartilhamento 1200x630 (usa o Chrome pelo Playwright). Uso: python3 fonte/gerar_og.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
A=Path(__file__).parent.resolve()
R=[(0,0,430),(130,90,650),(780,90,420),(0,180,330),(330,180,870)]
h=f'''<meta charset=utf-8><style>@font-face{{font-family:T;font-weight:300 700;src:url(file://{A}/fontes/titulo.woff2)}}@font-face{{font-family:X;font-weight:100 900;src:url(file://{A}/fontes/texto.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#1d1814;color:#f1e8dc;position:relative;overflow:hidden;text-align:center;padding-top:284px}}
i{{position:absolute;height:86px;background:url(file://{A}/fotos/pampas-sala.png) 0 0/1200px auto}}h1{{font:460 62px/1.05 T;padding-top:300px;letter-spacing:-.02em}}p{{font:500 26px/1.3 X;color:#cfc0ae;margin:12px 0 16px}}b{{display:inline-block;background:#d99a55;color:#1d1814;font:680 24px/1 X;padding:15px 28px;border-radius:3px}}</style>
{''.join(f'<i style="left:{x}px;top:{y}px;width:{w-4}px;background-position:{-x}px {-y-430}px"></i>' for x,y,w in R)}
<img src="file://{A}/logo-clara.svg" height="164" style="display:block;margin:0 auto"><p>Piso novo sem quebrar o antigo<br>Instalação de pisos e automação comercial em Bauru</p><b>Peça seu orçamento pelo WhatsApp</b>'''
t=A/'og.html';t.write_text(h,'utf-8')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome');g=b.new_page(viewport={'width':1200,'height':630});g.goto(f'file://{t}');g.wait_for_timeout(500)
    g.screenshot(path=str(A.parent/'site/og-image.jpg'),type='jpeg',quality=84)
t.unlink()
