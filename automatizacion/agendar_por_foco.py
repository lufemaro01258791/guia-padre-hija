# -*- coding: utf-8 -*-
"""Reparte las piezas sin publicar del calendario en ventanas de un solo producto (contenido/foco.json).
Uso:
  python3 automatizacion/agendar_por_foco.py            muestra el plan, sin cambiar nada
  python3 automatizacion/agendar_por_foco.py --aplicar  guarda las nuevas fechas en contenido/calendario.json
Producto de una pieza: su campo 'campana' (postres, kit); si no tiene, es 'guia' (guía de crianza).
Las piezas ya publicadas (contenido/estado.json) no se tocan."""
import json, os, sys, datetime as dt

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
CAL, EST, FOCO = RAIZ + 'contenido/calendario.json', RAIZ + 'contenido/estado.json', RAIZ + 'contenido/foco.json'


def producto(e):
    return e.get('campana') or 'guia'


def main():
    aplicar = '--aplicar' in sys.argv
    cal = json.load(open(CAL, encoding='utf-8'))
    est = json.load(open(EST, encoding='utf-8')) if os.path.exists(EST) else {}
    cfg = json.load(open(FOCO, encoding='utf-8'))
    publicada = lambda i: bool(est.get(i, {}).get('facebook') or est.get(i, {}).get('instagram'))
    pend = [e for e in cal if not publicada(e['id'])]
    cubiertos = {v['producto'] for v in cfg['ventanas']}
    sin_ventana = [e['id'] for e in pend if producto(e) not in cubiertos]
    if sin_ventana:
        print('AVISO: sin ventana, no se tocan:', ', '.join(sin_ventana))
    ahora = dt.datetime.now()
    plan = {}
    for v in cfg['ventanas']:
        mias = [e for e in pend if producto(e) == v['producto']]
        mias.sort(key=lambda e: (e['fecha'], e['hora']))
        orden = [i for i in v.get('orden', []) if any(e['id'] == i for e in mias)]
        primero = [next(e for e in mias if e['id'] == i) for i in orden]
        resto = [e for e in mias if e['id'] not in orden]
        mias = primero + resto
        d0, d1 = dt.date.fromisoformat(v['desde']), dt.date.fromisoformat(v['hasta'])
        slots = []
        d = d0
        while d <= d1:
            slots += [(d.isoformat(), h) for h in v['horas']]
            d += dt.timedelta(days=1)
        if len(mias) > len(slots):
            sys.exit(f'ERROR {v["producto"]}: {len(mias)} piezas y solo {len(slots)} espacios entre {v["desde"]} y {v["hasta"]}. Alarga la ventana o agrega horas.')
        n = len(mias)
        for k, e in enumerate(mias):
            f, h = slots[int(k * len(slots) / n)] if n < len(slots) else slots[k]
            if dt.datetime.fromisoformat(f'{f}T{h}:00') <= ahora + dt.timedelta(hours=1):
                sys.exit(f'ERROR {e["id"]}: {f} {h} ya pasó o es dentro de menos de 1 hora.')
            plan[e['id']] = (f, h)
        print(f'{v["producto"]:8} {v["desde"]} a {v["hasta"]}: {n} piezas en {len(slots)} espacios')
    for e in cal:
        if e['id'] in plan:
            f, h = plan[e['id']]
            if e.get('fecha_grupos'):
                e['fecha_grupos'] = f
            e['fecha'], e['hora'] = f, h
    cal.sort(key=lambda e: (e['fecha'], e['hora']))
    for e in cal:
        if e['id'] in plan:
            print(' ', e['fecha'], e['hora'], e['id'], producto(e))
    if aplicar:
        json.dump(cal, open(CAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('Guardado.')
    else:
        print('(solo plan; agrega --aplicar para guardar)')


if __name__ == '__main__':
    main()
