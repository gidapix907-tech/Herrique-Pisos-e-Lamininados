#!/usr/bin/env python3
"""Gera favicon e ícones de app a partir do logo ou de um monograma.

Uso com logo (PNG ou JPG, de preferência quadrado e com fundo):
    python3 scripts/gerar_icones.py --logo fonte/logo.png --fundo "#20302A" --saida site/

Uso com monograma (sem logo):
    python3 scripts/gerar_icones.py --letras "AS" --fundo "#20302A" --cor "#E7C58B" \
        --fonte /caminho/fonte.ttf --saida site/

Gera: favicon-32.png, apple-touch-icon.png (180), icon-192.png, icon-512.png e
icon-maskable-512.png (com margem de segurança de 20% para o recorte do Android).
Requer Pillow.
"""
import argparse
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def fonte_padrao():
    for nome in ("Bitter:style=SemiBold", "Lora:style=Bold", "DejaVu Serif:style=Bold"):
        try:
            f = subprocess.run(["fc-match", "-f", "%{file}", nome], capture_output=True, text=True, timeout=5).stdout
            if f and Path(f).exists():
                return f
        except (OSError, subprocess.SubprocessError):
            pass
    return None


def base(args, lado, margem):
    img = Image.new("RGB", (lado, lado), hex2rgb(args.fundo))
    util = round(lado * (1 - 2 * margem))
    if args.logo:
        logo = ImageOps.exif_transpose(Image.open(args.logo)).convert("RGBA")
        logo.thumbnail((util, util), Image.LANCZOS)
        img.paste(logo, ((lado - logo.width) // 2, (lado - logo.height) // 2), logo)
    else:
        d = ImageDraw.Draw(img)
        caminho = args.fonte or fonte_padrao()
        tam = util
        while tam > 8:
            f = ImageFont.truetype(caminho, tam) if caminho else ImageFont.load_default(size=tam)
            if hasattr(f, "set_variation_by_name"):
                try:
                    f.set_variation_by_name("SemiBold")
                except (OSError, ValueError):
                    pass
            x0, y0, x1, y1 = d.textbbox((0, 0), args.letras, font=f)
            if x1 - x0 <= util and y1 - y0 <= util * 0.8:
                break
            tam -= 4
        d.text(((lado - (x1 - x0)) / 2 - x0, (lado - (y1 - y0)) / 2 - y0), args.letras, font=f, fill=hex2rgb(args.cor))
    return img


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--logo")
    g.add_argument("--letras")
    ap.add_argument("--fundo", required=True)
    ap.add_argument("--cor", default="#FFFFFF")
    ap.add_argument("--fonte")
    ap.add_argument("--saida", default=".")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    grande = base(a, 1024, 0.14)
    for nome, lado in (("favicon-32.png", 32), ("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512)):
        grande.resize((lado, lado), Image.LANCZOS).save(out / nome)
    base(a, 1024, 0.24).resize((512, 512), Image.LANCZOS).save(out / "icon-maskable-512.png")
    print("gerados em", out.resolve(), ": favicon-32, apple-touch-icon, icon-192, icon-512, icon-maskable-512")


if __name__ == "__main__":
    main()
