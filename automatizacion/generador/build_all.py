# -*- coding: utf-8 -*-
"""Genera todo el contenido (medios + textos + calendario) en out/repo/contenido."""
import os, sys, json, csv, shutil, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
import content as C
import render_img as RI
import render_reel as RR

OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
MEDIA = OUT + 'contenido/media/'
HORA = '19:00'

GROUPS = {'I02': '2026-12-19', 'C05': '2026-12-22', 'C03': '2026-12-26', 'C11': '2026-12-29', 'C15': '2027-01-02',
          'C17': '2027-01-05', 'R20': '2027-01-07', 'C19': '2027-01-09', 'C24': '2027-01-12', 'R25': '2027-01-14', 'C27': '2027-01-16'}


def wa_link(ref):
    txt = f'Hola, quiero la guía "{C.PRODUCT}". Ref: {ref}'
    return f'https://wa.me/{C.WA_NUM}?text=' + urllib.parse.quote(txt)


def land(p, src, medium='organic'):
    q = dict(a=p['tema'], utm_source=src, utm_medium=medium, utm_campaign='guia_padre_hija', utm_content=p['id'])
    return C.LAND + '?' + urllib.parse.urlencode(q)


def body_text(p):
    out = [p['cap_hook'], '']
    cap = p['cap']
    # listas numeradas juntas, párrafos separados por línea en blanco
    buf = []
    for line in cap:
        if line[:2] in ('1.', '2.', '3.', '4.') and len(line) > 3 and line[2] == ' ':
            buf.append(line)
        else:
            if buf:
                out.append('\n'.join(buf)); out.append(''); buf = []
            out.append(line); out.append('')
    if buf:
        out.append('\n'.join(buf)); out.append('')
    return '\n'.join(out).rstrip()


def offer_line(p):
    if p.get('offer'):
        return f'Guía + 5 bonos: {C.PRICE_TXT} COP, pago único. Garantía de 7 días: escríbenos por WhatsApp.'
    return ''


def compose(p):
    b = body_text(p)
    q = p['q']
    prod = f'«{C.PRODUCT}»: guía de 68 páginas + 5 bonos para imprimir.'
    fb = '\n\n'.join(x for x in [b, q, prod + ('\n' + offer_line(p) if offer_line(p) and C.PRICE_TXT not in b else ''),
                                  f'Para pedirla, escribe GUÍA por WhatsApp al {C.WA_SHOW}.', ' '.join(p['hash'][:2])] if x)
    fb_comment = (f'Mira la guía completa aquí: {land(p, "facebook")}\n'
                  f'O escríbenos por WhatsApp: {wa_link("FB-" + p["id"])}')
    ig = '\n\n'.join(x for x in [b, q, prod + ('\n' + offer_line(p) if offer_line(p) and C.PRICE_TXT not in b else ''),
                                  f'Link en la bio o escribe GUÍA por WhatsApp al {C.WA_SHOW}.', ' '.join(p['hash'])] if x)
    grupo = None
    if p['id'] in GROUPS:
        paras = b.split('\n\n')
        rest = [x for x in paras[1:] if not any(w in x.lower() for w in ('guía', 'bono', 'capítulo'))]
        grupo = '\n\n'.join([p.get('grupo_hook') or paras[0]] + rest + [q])
    wa_estado = f'{p["cap_hook"]}\n\nEscríbeme GUÍA y te cuento cómo recibir «{C.PRODUCT}».'
    return dict(facebook=fb, facebook_comentario=fb_comment, instagram=ig, grupos=grupo, whatsapp_estado=wa_estado)


def main(render=True):
    if render and os.path.exists(OUT + 'contenido/media'):
        shutil.rmtree(OUT + 'contenido/media')
    os.makedirs(MEDIA, exist_ok=True)
    rows = []
    for p in C.P:
        d = MEDIA + p['id'] + '/'
        rel = f'contenido/media/{p["id"]}/'
        if p['kind'] == 'image':
            fn = RI.image_frase if p['tpl'] == 'frase' else RI.image_cita
            if render:
                RI.save_jpg(fn(p), d + 'post.jpg')
                RI.save_jpg(fn(p, 1080, 1920, story=True), d + 'story.jpg')
            media = [rel + 'post.jpg']
            estado_media = [rel + 'story.jpg']
        elif p['kind'] == 'carousel':
            media = []
            ims = RI.carousel(p) if render else [None] * len(p['slides'])
            for i, im in enumerate(ims):
                if render:
                    RI.save_jpg(im, d + f'slide-{i + 1}.jpg')
                media.append(rel + f'slide-{i + 1}.jpg')
            estado_media = [media[0]]
        else:
            if render:
                RR.render(p, d)
            media = [rel + 'reel.mp4']
            estado_media = media
        tx = compose(p)
        rows.append(dict(
            id=p['id'], fecha=p['date'], hora=HORA, formato=p['kind'], tema=p['tema'], oferta=bool(p.get('offer')),
            fuente=p['fuente'], medios=media, portada=(rel + 'cover.jpg') if p['kind'] == 'reel' else None,
            whatsapp_estado_medios=estado_media, fecha_grupos=GROUPS.get(p['id']),
            enlace_landing=land(p, 'facebook'), enlace_whatsapp=wa_link('FB-' + p['id']),
            **tx))
        print('ok', p['id'])
    rows.sort(key=lambda r: (r['fecha'], r['hora']))
    json.dump(rows, open(OUT + 'contenido/calendario.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(OUT + 'contenido/calendario.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['fecha', 'hora', 'id', 'formato', 'archivos', 'texto_facebook', 'primer_comentario_facebook', 'texto_instagram',
                    'fecha_grupos', 'texto_grupos', 'texto_estado_whatsapp'])
        for r in rows:
            w.writerow([r['fecha'], r['hora'], r['id'], r['formato'], ' | '.join(r['medios']), r['facebook'], r['facebook_comentario'],
                        r['instagram'], r['fecha_grupos'] or '', r['grupos'] or '', r['whatsapp_estado']])
    # textos legibles
    with open(OUT + 'contenido/textos.md', 'w', encoding='utf-8') as f:
        f.write('# Textos listos para copiar\n\nCada pieza trae el texto para Facebook, Instagram, grupos y estado de WhatsApp.\n\n')
        for r in rows:
            f.write(f'## {r["fecha"]} · {r["id"]} · {r["formato"]}\n\nArchivos: ' + ', '.join(r['medios']) + '\n\n')
            f.write('**Facebook (Página)**\n\n```\n' + r['facebook'] + '\n```\n\nPrimer comentario:\n\n```\n' + r['facebook_comentario'] + '\n```\n\n')
            f.write('**Instagram**\n\n```\n' + r['instagram'] + '\n```\n\n')
            if r['grupos']:
                f.write(f'**Grupos de Facebook ({r["fecha_grupos"]})**\n\n```\n' + r['grupos'] + '\n```\n\n')
            f.write('**Estado de WhatsApp**\n\n```\n' + r['whatsapp_estado'] + '\n```\n\n---\n\n')
    print('calendario', len(rows))


if __name__ == '__main__':
    main(render='--textos' not in sys.argv)
