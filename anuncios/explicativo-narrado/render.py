# -*- coding: utf-8 -*-
"""Dibuja el video cuadro por cuadro con Chrome (motor.html) y lo manda a ffmpeg.
Uso:
  python3 -I render.py <datos.json> <salida_sin_audio.mp4> [--fps 30]
  python3 -I render.py <datos.json> <carpeta_png_NUEVA> --cuadros 0.5,3.2,7   (solo imágenes de prueba)
Corre con `-I` y con carpetas de salida nuevas (regla del repositorio para archivos de trabajo)."""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = '/usr/bin/google-chrome'


def main():
    datos_ruta, salida = sys.argv[1], sys.argv[2]
    fps = 30
    cuadros = None
    if '--fps' in sys.argv:
        fps = int(sys.argv[sys.argv.index('--fps') + 1])
    if '--cuadros' in sys.argv:
        cuadros = [float(x) for x in sys.argv[sys.argv.index('--cuadros') + 1].split(',')]
    datos = json.load(open(datos_ruta, encoding='utf-8'))
    dur = datos['dur']
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path=CHROME, args=['--no-sandbox', '--disable-gpu', '--font-render-hinting=none'])
        pag = nav.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=1)
        pag.goto('file://' + os.path.join(AQUI, 'motor.html'))
        pag.evaluate('document.fonts.ready')
        pag.wait_for_timeout(400)
        pag.evaluate('d => setup(d)', datos)
        if cuadros:
            os.makedirs(salida, exist_ok=False)
            for t in cuadros:
                pag.evaluate('t => frame(t)', t)
                pag.screenshot(path=os.path.join(salida, 't_%06.2f.png' % t), type='png')
            nav.close()
            return
        n = int(round(dur * fps))
        tmp = salida + '.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp],
                              stdin=subprocess.PIPE)
        t0 = time.time()
        for i in range(n):
            pag.evaluate('t => frame(t)', i / fps)
            ff.stdin.write(pag.screenshot(type='jpeg', quality=90))
            if i % 150 == 0:
                print('cuadro', i, 'de', n, round(time.time() - t0), 's', flush=True)
        ff.stdin.close()
        if ff.wait() != 0:
            raise SystemExit('ffmpeg falló')
        os.replace(tmp, salida)
        nav.close()
    print('listo', salida, round(time.time() - t0), 's')


if __name__ == '__main__':
    main()
