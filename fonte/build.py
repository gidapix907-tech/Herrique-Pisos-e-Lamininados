#!/usr/bin/env python3
"""Gera site/index.html (hospedagem) e artefato.html (prévia). Uso: python3 fonte/build.py"""
import base64, hashlib, io, json, re
from pathlib import Path
from urllib.parse import quote
from PIL import Image, ImageOps

# ================= DADOS DO CLIENTE (edite aqui) =================
NOME = "H M Pisos"
NOME_COMPLETO = "H M Pisos Instalações Técnicas de Pisos e Automação Comercial"
WHATSAPP = "5514997715848"
WHATSAPP_VISIVEL = "(14) 99771-5848"
INSTAGRAM = "https://www.instagram.com/hmpisos/"
CIDADE, UF = "Bauru", "SP"
RUA = ""      # opcional, só se o cliente quiser mostrar um endereço. Ex.: "Rua Exemplo, 123, Centro"
CEP = ""      # opcional. Ex.: "17000-000"
DOMINIO = "https://hmpisos.vercel.app/"  # com barra no fim; troque aqui se o cliente comprar um domínio próprio
GA4_ID = GTM_ID = META_PIXEL_ID = GADS_ID = ""     # só instalar com banner de consentimento (LGPD)
# =================================================================

AQUI = Path(__file__).parent; RAIZ = AQUI.parent; FOTOS = AQUI / "fotos"; SITE = RAIZ / "site"; SITE.mkdir(exist_ok=True)

def b64(dados, tipo): return f"data:{tipo};base64," + base64.b64encode(dados).decode()
def foto(nome, larg, prop=None, q=74, centro=(.5, .5)):
    i = nome if isinstance(nome, Image.Image) else Image.open(FOTOS / f"{nome}.png").convert("RGB")
    if prop: i = ImageOps.fit(i, (larg, round(larg / prop)), Image.LANCZOS, centering=centro)
    else: i = i.resize((larg, round(i.height * larg / i.width)), Image.LANCZOS)
    s = io.BytesIO(); i.save(s, "WEBP", quality=q, method=6); return b64(s.getvalue(), "image/webp")
def assentada(nome, fiadas=7):
    """Monta um piso a partir da amostra de uma régua (para a cor que não tem foto de ambiente)."""
    r = Image.open(FOTOS / f"{nome}-regua.png").convert("RGB"); w, h = r.size
    t = Image.new("RGB", (w + 270, (h + 1) * fiadas), "#6b4e30")
    for f in range(fiadas):
        v = r if f % 4 == 0 else ImageOps.mirror(r) if f % 4 == 1 else ImageOps.flip(r) if f % 4 == 2 else r.rotate(180)
        u = ImageOps.mirror(v); x = -((f * 307) % w)
        while x < t.width: t.paste(v, (x, f * (h + 1))); x += w + 1; v, u = u, v
    return t

CORES = [("canastra", "Canastra", None), ("carajas", "Carajás", "carajas-quarto"), ("iguacu", "Iguaçu", "iguacu-sala"),
         ("pampas", "Pampas", "pampas-sala"), ("pantanal", "Pantanal", "pantanal-sala")]
ALT = {"canastra": "Réguas do piso Evolve na cor Canastra, em tom de mel com veios marcados",
       "carajas": "Quarto com cama clássica e piso Evolve na cor Carajás, claro e com nós da madeira",
       "iguacu": "Sala com lareira, poltronas caramelo e piso Evolve na cor Iguaçu",
       "pampas": "Sala vista de cima, com sofá cinza e piso Evolve na cor Pampas, em tom escuro",
       "pantanal": "Sala ampla com sofá branco e piso Evolve na cor Pantanal, em tom amendoado"}
dados = {}
for k, n, amb in CORES:
    t = assentada(k) if not amb else None
    dados[k] = dict(nome=n, alt=ALT[k], cred="Simulação montada com a amostra da régua" if t else "Imagem de divulgação da linha",
        foto=foto(t or amb, 1200, 4/3), perto=foto(t.crop((120, 0, 820, 572)) if t else f"{k}-textura", 720, 1.25, 72))

regua_html = "".join(f'<label class="cor" style="background-image:url({foto(k + "-regua", 560, None, 76)})"><input type="radio" name="cor" value="{k}"{" checked" if k == "iguacu" else ""}><span>{n}</span></label>' for k, n, _ in CORES)

# réguas da abertura: esquerda, topo, largura, altura (em % da área da foto)
R = [(11, 0, 89, 18), (0, 18, 45, 18), (45, 18, 55, 18), (20, 36, 80, 18), (3, 54, 63, 18), (66, 54, 34, 18), (13, 72, 87, 28)]
hero = "".join(f'<i style="left:{l}%;top:{t}%;width:calc({w}% - {0 if l + w == 100 else 4}px);height:calc({h}% - {0 if t + h == 100 else 4}px);--x:{l};--y:{t};--n:{n};--d:{1 if n % 2 == 0 else -1}"></i>' for n, (l, t, w, h) in enumerate(R))

# logo redesenhada em vetor a partir de fonte/logo-original.png (150x150), clara para fundo escuro
AZUL = "#4db3d0"
SIM = f'<g fill="{AZUL}"><path d="M352 245h50v369h-50zM699 245h49v369h-49z"/><path d="M402 396h297v8H402z"/></g>'
LET = """<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="16" d="M217 708V788M277 708V788M217 747H277M338 788V708L376 751L414 708V788"/><path stroke-width="8.500" d="M520 706H570A20 20 0 0 1 570 746H522V793M700 718Q689 705 664 705H660C623 705 623 747 662 747C708 747 708 791 662 791H656Q638 791 629 777M887 718Q876 705 851 705H847C810 705 810 747 849 747C895 747 895 791 849 791H843Q825 791 816 777"/><circle cx="760" cy="748" r="43" stroke-width="8.500"/><path stroke-width="9.500" stroke-linecap="butt" d="M610 691V819"/></g><g fill="currentColor"><circle cx="307" cy="781" r="12"/><circle cx="444" cy="781" r="12"/></g>"""
SIMBOLO = f'<svg class="sim" viewBox="352 245 396 369" aria-hidden="true">{SIM}</svg>'
LETREIRO = f'<svg class="let" viewBox="207 689 688 132" aria-hidden="true">{LET}</svg>'
LOGO_CHEIA = f'<svg class="logo-cheia" viewBox="195 235 706 660" role="img" aria-label="Logo da H M Pisos, laminados e vinílicos">{SIM}{LET}<path d="M207 823H891" stroke="currentColor" stroke-width="4" opacity=".7"/><text x="207" y="880" textLength="684" font-family="Hanken Grotesk,sans-serif" font-weight="500" font-size="36" fill="currentColor">LAMINADOS E VINÍLICOS</text></svg>'
(AQUI / "logo-clara.svg").write_text(LOGO_CHEIA.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" color="#f1e8dc" ').replace(' class="logo-cheia"', ""), "utf-8")
(AQUI / "simbolo.svg").write_text(SIMBOLO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' class="sim"', ""), "utf-8")

OBRAS = [("obra-quarto", "Quarto com piso amadeirado e rodapé no mesmo tom", "Quarto vazio com piso amadeirado em réguas, rodapé de madeira e porta aberta", (.5, .8)),
         ("obra-carpete", "Carpete em placas de dois tons, num escritório", "Escritório com carpete em placas cinza e preto formando xadrez", (.5, .42)),
         ("obra-rodape", "Rodapé cortado em ângulo nos cantos", "Canto de parede com rodapé de madeira e piso amadeirado escuro", (.5, .8)),
         ("obra-porta", "Arremate na passagem da porta", "Piso amadeirado encontrando a soleira de granito preto numa porta", (.5, .5)),
         ("obra-parede", "Sala ampla com rodapé branco", "Sala com piso amadeirado claro, rodapé branco e parede de cimento queimado", (.5, .85))]
obras_html = "".join(f'<button type="button" class="obra"><span class="f"><img src="{foto(k, 1000, None, 70)}" alt="{alt}" width="1000" height="1000" loading="lazy" style="object-position:{c[0]*100:.0f}% {c[1]*100:.0f}%"></span><span class="l">{leg}</span></button>' for k, leg, alt, c in OBRAS)

def zap(msg): return f'href="https://wa.me/{WHATSAPP}?text={quote(msg)}" target="_blank" rel="noopener"'
MENU = [("pisos", "Pisos"), ("servicos", "Serviços"), ("obras", "Obras"), ("automacao", "Automação"), ("agenda", "Agenda"), ("duvidas", "Dúvidas")]
end = {"@type": "PostalAddress", "addressLocality": CIDADE, "addressRegion": UF, "addressCountry": "BR"}
if RUA: end |= {"streetAddress": RUA, "postalCode": CEP}
jsonld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": NOME_COMPLETO, "alternateName": NOME,
    "description": "Prestação de serviço em instalação técnica de pisos e carpetes, automação comercial e sistemas de gestão em Bauru e região.",
    "url": DOMINIO, "image": DOMINIO + "og-image.jpg", "telephone": "+" + WHATSAPP, "address": end, "areaServed": "Bauru e região", "sameAs": [INSTAGRAM],
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "13:00"}]}
fonte = lambda f: b64((AQUI / "fontes" / f).read_bytes(), "font/woff2")
icone = b64((SITE / "favicon-32.png").read_bytes(), "image/png") if (SITE / "favicon-32.png").exists() else ""

V = dict(
    TITULO=f"{NOME} | Pisos e automação comercial em {CIDADE}", NOME=NOME, DOMINIO=DOMINIO,
    DESCRICAO="Instalação de piso vinílico, laminado, carpete e porcelanato líquido em Bauru e região, com nivelamento e rodapé. Também automação comercial. Peça orçamento.",
    JSONLD=json.dumps(jsonld, ensure_ascii=False), F_TITULO=fonte("titulo.woff2"), F_TEXTO=fonte("texto.woff2"),
    I_HERO=foto("pampas-sala", 1400, None, 76), I_IGUACU=dados["iguacu"]["foto"], I_PECA=foto("obra-escritorio", 900, 1.7, 68, (.5, .45)), I_FIM=foto("carajas-quarto", 1600, None, 70),
    HERO_REGUAS=hero, OBRAS=obras_html, SIMBOLO=SIMBOLO, LETREIRO=LETREIRO, LOGO_CHEIA=LOGO_CHEIA, CORES=regua_html, CORES_JS=json.dumps(dados, ensure_ascii=False), ZAP_NUM=WHATSAPP, ZAP_VISIVEL=WHATSAPP_VISIVEL,
    MENU="".join(f'<a href="#{i}">{t}</a>' for i, t in MENU),
    ZAP=zap("Olá, H M Pisos! Vim pelo site e quero um orçamento."), ZAP_AUTO=zap("Olá, H M Pisos! Vim pelo site e quero falar sobre automação comercial."),
    ZAP_DUVIDA=zap("Olá, H M Pisos! Vim pelo site e tenho uma dúvida."), INSTA=f'href="{INSTAGRAM}" target="_blank" rel="noopener"',
    ENDERECO_TXT=(f"{RUA}, {CIDADE}/{UF}, CEP&nbsp;{CEP}." if RUA else "O serviço é feito no seu endereço. Mande a cidade e o bairro pelo WhatsApp para combinar a visita e o orçamento."),
    ENDERECO_RODAPE=(f"{RUA}<br>{CIDADE}/{UF}, CEP&nbsp;{CEP}" if RUA else f"Atendimento em {CIDADE}/{UF} e região"),
    IC_INSTA='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><circle cx="12" cy="12" r="4"/><path d="M17 7h.01"/></svg>',
    IC_ZAP='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.2-4.1A8.2 8.2 0 1 1 8.300 19z"/><path d="M9 8.600c-.4 3 3 6.500 6.200 6.300l.8-1.700-2-1-1 .9c-1-.5-1.700-1.200-2.100-2.100l.9-1-.9-2z"/></svg>')
tpl = (AQUI / "template.html").read_text("utf-8")
def monta(extra, tira):
    h = tpl
    if tira: h = re.sub(r"/\*ARTEFATO\*/.*?/\*FIM\*/", "", h, flags=re.S)
    for k, v in {**V, **extra}.items(): h = h.replace("{{" + k + "}}", v)
    faltou = re.findall(r"\{\{[A-Z_]+\}\}", h); assert not faltou, faltou
    return h
def separa(h):
    """Tira fotos e fontes de dentro do HTML do site: a página fica leve e o WhatsApp consegue ler a prévia."""
    pasta = SITE / "assets"; pasta.mkdir(exist_ok=True); usados = set()
    def troca(m):
        d = base64.b64decode(m[2]); nome = hashlib.sha1(d).hexdigest()[:12] + (".woff2" if "woff2" in m[1] else ".webp")
        (pasta / nome).write_bytes(d); usados.add(nome); return "assets/" + nome
    h = re.sub(r"data:(font/woff2|image/webp);base64,([A-Za-z0-9+/=]+)", troca, h)
    for f in pasta.iterdir():
        if f.name not in usados: f.unlink()
    return h
BUSCA = '<meta name="claude:search" content="Site de uma página da H M Pisos, prestadora de serviço de instalação de pisos e carpetes em Bauru que também faz automação comercial. A pessoa vê cores de piso vinílico, fotos de obras, escolhe um dia no calendário e pede orçamento pelo WhatsApp. Visual escuro em tons de madeira, com fotos montadas em réguas.">'
(RAIZ / "artefato.html").write_text(monta(dict(CLAUDE_SEARCH=BUSCA, ICONES=f'<link rel="icon" href="{icone}">'), False), "utf-8")
(SITE / "index.html").write_text(separa(monta(dict(CLAUDE_SEARCH="", ICONES='<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">'), True)), "utf-8")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}sitemap.xml\n")
(SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{DOMINIO}</loc></url></urlset>\n')
print("ok", (SITE / "index.html").stat().st_size // 1024, "KB")
