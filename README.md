# Site da H M Pisos

- `site/`: suba esta pasta na hospedagem (Vercel, Netlify, Hostinger).
- `fonte/build.py`: dados do cliente no topo (endereço, CEP, domínio, WhatsApp). Depois de editar, rode `python3 fonte/build.py` (precisa de Pillow).
- `fonte/template.html`: textos, visual e agenda.
- `fonte/fotos/`: fotos originais e recortes da cartela de cores.

## Logo
`fonte/logo-clara.svg` (completa) e `fonte/simbolo.svg` (só o H) foram redesenhadas a partir da imagem de 150 px do cliente. Se ele tiver o arquivo original, prefira o dele.

## Agenda
No fim de `fonte/template.html`, procure `DIAS_COM_OBRA` e coloque as datas ocupadas, por exemplo `['2027-01-12', '2027-01-13']`. Depois rode o `build.py` e publique de novo.

## Antes de publicar
1. Troque `DOMINIO` pelo endereço final. Sem isso, a prévia no WhatsApp e o Google não funcionam direito.
2. `RUA` e `CEP` são opcionais: preencha só se o cliente quiser mostrar um endereço.
3. Na Vercel, o `vercel.json` já aponta para a pasta `site`.
