# Site da H M Pisos

- `site/`: suba esta pasta na hospedagem (Vercel, Netlify, Hostinger).
- `fonte/build.py`: dados do cliente no topo (endereço, CEP, domínio, WhatsApp). Depois de editar, rode `python3 fonte/build.py` (precisa de Pillow).
- `fonte/template.html`: textos, visual e agenda.
- `fonte/fotos/`: fotos originais e recortes da cartela de cores.

## Logo
`fonte/logo-clara.svg` (completa) e `fonte/simbolo.svg` (só o H) foram redesenhadas a partir da imagem de 150 px do cliente. Se ele tiver o arquivo original, prefira o dele.

## Agenda
No fim de `fonte/template.html`, procure `DIAS_COM_OBRA` e coloque as datas ocupadas, por exemplo `['2027-01-12', '2027-01-13']`. Depois rode o `build.py` e publique de novo.

## Endereço do site
Está em `DOMINIO`, no topo de `fonte/build.py` (hoje `https://hmpisos.vercel.app/`). Se mudar, troque lá, rode o `build.py` e envie para o GitHub. Quando mudar a imagem de compartilhamento, aumente o `?v=` em `og-image.jpg`, porque o WhatsApp guarda a antiga.
