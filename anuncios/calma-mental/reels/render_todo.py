#!/usr/bin/env python3
"""Uso: python3 render_todo.py <salida> M01=T1 M02=S1 ...   (pieza=reel)
Escribe <salida>/<pieza>/reel.mp4 (con sonido relajante) y cover.jpg. Con --prueba solo guarda 4 cuadros por reel en <salida>/_prueba."""
import os, sys, subprocess
import numpy as np, cv2
from motor import *
import reels
from audio_reels import audio

args = [a for a in sys.argv[1:] if not a.startswith('--')]; prueba = '--prueba' in sys.argv
salida = os.path.abspath(args[0]); pares = [p.split('=') for p in args[1:]]
for pid, rid in pares:
    esc = reels.construir(rid); ini, ev, total = armar(esc)
    ev = ev + reels.eventos_extra(rid, ini)
    if prueba:
        os.makedirs(os.path.join(salida, '_prueba'), exist_ok=True)
        for k, e in enumerate(esc):
            for frac in (0.15, 0.85):
                t = e[0] * frac; fr = e[1](t)
                cv2.imwrite(os.path.join(salida, '_prueba', f'{pid}_{rid}_e{k}_{int(frac*100)}.jpg'), cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
        print(pid, rid, 'duración', round(total, 1), 's'); continue
    d = os.path.join(salida, pid); os.makedirs(d, exist_ok=True)
    mudo = os.path.join(d, '_mudo.mp4'); render(esc, mudo)
    wav = audio(total, ev, os.path.join(d, '_audio'))
    fin = os.path.join(d, 'reel.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mudo, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', fin + '.tmp.mp4'], check=True)
    os.replace(fin + '.tmp.mp4', fin); os.remove(mudo); os.remove(wav)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.4', '-i', fin, '-frames:v', '1', '-q:v', '3', os.path.join(d, 'cover.jpg')], check=True)
    print(pid, rid, round(total, 1), 's', os.path.getsize(fin) // 1024, 'KB', flush=True)
