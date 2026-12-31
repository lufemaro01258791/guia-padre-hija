#!/usr/bin/env python3
"""Balanza de contenido: cuenta por semana cuántas publicaciones son valor, identidad o venta.

Regla de Luis (28 dic 2026): 70 % valor e identidad, 30 % venta.
Solo lee los calendarios; no cambia nada. Uso:  python3 automatizacion/balanza.py [AAAA-MM-DD]
(la fecha opcional es el primer día a contar; por defecto, hoy).
"""
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
META_VENTA = 0.30
PRECIO = re.compile(r"\$\s?\d{1,3}\.\d{3}")
FUENTE_VENTA = re.compile(r"oferta|venta|incluye|gu[ií]a \+ 5 bonos", re.I)
FUENTE_IDENTIDAD = re.compile(r"^(cita|valor ·)", re.I)


def clase(x):
    """VENTA, VALOR+PRECIO (valor o identidad con bloque de precio), IDENTIDAD o VALOR."""
    texto = x.get("facebook") or ""
    fuente = x.get("fuente") or ""
    hay_precio = bool(PRECIO.search(texto)) or "💰" in texto
    if x.get("oferta") and (hay_precio or FUENTE_VENTA.search(fuente)):
        return "VENTA"
    if hay_precio:
        return "VALOR+PRECIO"
    if FUENTE_IDENTIDAD.search(fuente):
        return "IDENTIDAD"
    return "VALOR"


def lunes(fecha):
    d = dt.date.fromisoformat(fecha)
    return (d - dt.timedelta(days=d.weekday())).isoformat()


def main():
    desde = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    semanas = defaultdict(lambda: defaultdict(int))

    for x in json.loads((RAIZ / "contenido/calendario.json").read_text(encoding="utf-8")):
        if x.get("serie") == "diaria":   # serie de crecimiento: va aparte de la estrategia de ventas
            continue
        if x["fecha"] >= desde:
            semanas[lunes(x["fecha"])][clase(x)] += 1

    # Línea editorial de comunidad: por diseño es valor o identidad, sin precio.
    ruta = RAIZ / "contenido/esencia/calendario.json"
    if ruta.exists():
        for p in json.loads(ruta.read_text(encoding="utf-8")):
            fecha = p.get("date") or p.get("fecha")
            if fecha and fecha >= desde:
                semanas[lunes(fecha)]["IDENTIDAD"] += 1

    print(f"Balanza desde {desde} (meta: venta hasta {int(META_VENTA*100)} %)")
    print(f"{'semana':<11}{'total':>6}{'valor':>7}{'ident.':>7}{'v+precio':>9}{'venta':>7}  {'venta':>6}  {'venta+precio':>12}")
    for s in sorted(semanas):
        c = semanas[s]
        total = sum(c.values())
        v, ide, vp, ve = c["VALOR"], c["IDENTIDAD"], c["VALOR+PRECIO"], c["VENTA"]
        p_venta = ve / total
        p_todo = (ve + vp) / total
        aviso = "  <- revisar" if p_venta > META_VENTA else ("  <- mucho precio" if p_todo > META_VENTA else "")
        print(f"{s:<11}{total:>6}{v:>7}{ide:>7}{vp:>9}{ve:>7}  {p_venta:>5.0%}  {p_todo:>11.0%}{aviso}")


if __name__ == "__main__":
    main()
