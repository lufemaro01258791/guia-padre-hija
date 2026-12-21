#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mantiene vivo el publicador, sin depender del reloj (cron) de GitHub, que corre cada 3 a 8 horas.

Mientras dura la ejecución (unas 5 h 30 min):
  - cada minuto trae el calendario más nuevo y publica lo que ya llegó a su hora (publicar.py);
  - cada 10 minutos responde comentarios (responder.py);
  - después de cada cambio guarda el estado en el repositorio (contenido/estado.json y comentarios.json).

El flujo (.github/workflows/publicar.yml) deja en cola la siguiente ejecución antes de empezar, así que
siempre hay una corriendo o a punto de arrancar. Usa solo la biblioteca estándar de Python.

Variables opcionales: DURACION_MIN (330), PAUSA_S (60), RESPONDER_CADA_S (600).
"""
import os, sys, json, time, subprocess, datetime as dt
from zoneinfo import ZoneInfo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TZ = ZoneInfo('America/Bogota')
PY = sys.executable
DURACION_S = int(os.environ.get('DURACION_MIN', '330')) * 60
PAUSA_S = int(os.environ.get('PAUSA_S', '60'))
RESPONDER_CADA_S = int(os.environ.get('RESPONDER_CADA_S', '600'))
LATIDO_S = 1800
ESTADO = ['contenido/estado.json', 'contenido/comentarios.json']


def log(*a):
    print(dt.datetime.now(TZ).strftime('%d/%m %H:%M:%S'), *a, flush=True)


def run(cmd):
    return subprocess.run(cmd, cwd=RAIZ, text=True, capture_output=True)


def mezclar(remoto, local):
    """Une dos versiones de un JSON de estado: lo local manda, pero no se pierde nada del remoto."""
    if isinstance(remoto, dict) and isinstance(local, dict):
        r = dict(remoto)
        for k, v in local.items():
            r[k] = mezclar(remoto[k], v) if k in remoto else v
        return r
    return local if local not in (None, '', {}, []) else remoto


def guardar(mensaje):
    """Sube los archivos de estado. Si alguien más subió algo antes, mezcla y reintenta."""
    run(['git', 'add', '--'] + ESTADO)
    if run(['git', 'diff', '--cached', '--quiet']).returncode == 0 and \
            int(run(['git', 'rev-list', '--count', 'origin/main..HEAD']).stdout.strip() or 0) == 0:
        return True
    if run(['git', 'diff', '--cached', '--quiet']).returncode != 0:
        run(['git', 'commit', '--quiet', '-m', mensaje])
    for i in range(6):
        p = run(['git', 'push', '--quiet', 'origin', 'HEAD:main'])
        if p.returncode == 0:
            return True
        log('No se pudo subir el estado (intento', i + 1, '):', (p.stderr or '')[-160:].strip())
        if run(['git', 'fetch', '--quiet', 'origin', 'main']).returncode:
            time.sleep(5)
            continue
        locales = {}
        for f in ESTADO:
            try:
                locales[f] = json.load(open(os.path.join(RAIZ, f), encoding='utf-8'))
            except Exception:
                locales[f] = None
        run(['git', 'reset', '--hard', '--quiet', 'origin/main'])
        for f, loc in locales.items():
            if loc is None:
                continue
            try:
                rem = json.loads(run(['git', 'show', 'origin/main:' + f]).stdout or '{}')
            except Exception:
                rem = {}
            json.dump(mezclar(rem, loc), open(os.path.join(RAIZ, f), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        run(['git', 'add', '--'] + ESTADO)
        if run(['git', 'diff', '--cached', '--quiet']).returncode != 0:
            run(['git', 'commit', '--quiet', '-m', mensaje])
        time.sleep(3 * (i + 1))
    log('ATENCIÓN: el estado quedó solo en esta ejecución; se reintenta en la siguiente vuelta.')
    return False


def sincronizar():
    """Trae lo último del repositorio (calendario, foco...). No toca lo que aún no se haya subido."""
    if run(['git', 'fetch', '--quiet', 'origin', 'main']).returncode:
        log('No se pudo traer el repositorio; se sigue con la copia actual.')
        return
    adelante = int(run(['git', 'rev-list', '--count', 'origin/main..HEAD']).stdout.strip() or 0)
    sucio = run(['git', 'status', '--porcelain', '--untracked-files=no']).stdout.strip()
    if adelante or sucio:
        guardar('Estado de publicación (reintento)')
    else:
        run(['git', 'reset', '--hard', '--quiet', 'origin/main'])


def correr(script):
    r = run([PY, os.path.join('automatizacion', script)])
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def main():
    run(['git', 'config', 'user.name', 'publicador'])
    run(['git', 'config', 'user.email', 'publicador@users.noreply.github.com'])
    t0 = time.time()
    ult_resp = 0.0
    ult_latido = t0
    vueltas = 0
    log(f'Bucle iniciado: dura {DURACION_S // 60} min, revisa cada {PAUSA_S} s.')
    while True:
        vueltas += 1
        sincronizar()
        rc, out = correr('publicar.py')
        if 'Publicando' in out or 'ERROR' in out or 'no se publica sola' in out or rc != 0:
            log('--- publicar.py (código', rc, ')')
            print(out.rstrip(), flush=True)
        guardar('Estado de publicación')
        if time.time() - ult_resp >= RESPONDER_CADA_S:
            ult_resp = time.time()
            rc, out = correr('responder.py')
            if 'Respuestas nuevas: 0' not in out or 'AVISO' in out or rc != 0:
                log('--- responder.py (código', rc, ')')
                print(out.rstrip()[-3000:], flush=True)
            guardar('Estado de comentarios')
        if time.time() - ult_latido >= LATIDO_S:
            ult_latido = time.time()
            log(f'Latido: {vueltas} revisiones, todo en orden.')
        if time.time() - t0 + PAUSA_S + 30 >= DURACION_S:
            break
        time.sleep(PAUSA_S)
    sincronizar()
    guardar('Estado de publicación')
    log(f'Bucle terminado tras {vueltas} revisiones; la siguiente ejecución ya está en cola.')


if __name__ == '__main__':
    main()
