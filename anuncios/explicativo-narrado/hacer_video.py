# -*- coding: utf-8 -*-
"""Video explicativo con voz hablada, subtítulos palabra por palabra y final que vuelve al inicio (ciclo). TODO gratis, con código.
Uso:
  python3 -I hacer_video.py <guion.json> <carpeta_salida_NUEVA> [--audio voz_propia.mp3|wav]
Salida: reel.mp4 (1080x1920, 30 fps), cover.jpg, voz.wav, datos.json, informe.txt
Si se da --audio (la voz de una persona, de Google AI Studio, etc.), se usa ese audio en lugar de la voz gratis y los subtítulos se sincronizan solos.
Corre con `-I`; la carpeta de salida debe ser nueva."""
import difflib, json, os, re, subprocess, sys, time, wave
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'citas-sonido'))

NUM = {'0': 'cero', '1': 'uno', '2': 'dos', '3': 'tres', '4': 'cuatro', '5': 'cinco', '6': 'seis', '7': 'siete', '8': 'ocho', '9': 'nueve', '10': 'diez'}


def norm(w):
    w = re.sub(r'[^\wáéíóúüñ]', '', w.lower())
    return NUM.get(w, w)


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('Falló: ' + ' '.join(cmd[:4]) + '\n' + r.stderr[-600:])
    return r.stdout


def leer_wav(ruta):
    with wave.open(ruta, 'rb') as w:
        assert w.getnchannels() == 1
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    return x, sr


def voz_gratis(guion, salida_wav):
    from voz import Voz, guardar_wav, recortar_silencio
    v = Voz()
    sr = 24000
    partes, t = [], 0.0
    for i, b in enumerate(guion['beats']):
        frases = re.split(r'(?<=[.?!])\s+', b['texto'].strip())
        for j, f in enumerate(frases):
            x, sr = v.frase(f, guion.get('voz', 'alex'), guion.get('velocidad', 1.15))
            x = recortar_silencio(x, sr)
            partes.append(x)
            ultima = (i == len(guion['beats']) - 1 and j == len(frases) - 1)
            if not ultima:
                pausa = guion.get('pausa_escena', .3) if j == len(frases) - 1 else guion.get('pausa_frase', .15)
                partes.append(np.zeros(int(pausa * sr), dtype=np.float32))
    y = np.concatenate(partes)
    y = y / max(1e-6, np.abs(y).max()) * .93
    guardar_wav(salida_wav, y, sr)
    return len(y) / sr


def palabras_guion(guion):
    out = []
    for i, b in enumerate(guion['beats']):
        for p in b['texto'].split():
            out.append({'p': p, 'n': norm(p), 'beat': i})
    return out


def transcribir(wav16):
    from faster_whisper import WhisperModel
    x, sr = leer_wav(wav16)
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(x, language='es', word_timestamps=True, beam_size=5)
    return [{'n': norm(w.word), 't0': w.start, 't1': w.end} for s in segs for w in (s.words or []) if norm(w.word)]


def alinear(script, oidas, dur):
    a = [w['n'] for w in script]; b = [w['n'] for w in oidas]
    bloques = difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()
    t0 = [None] * len(a); t1 = [None] * len(a); ok = 0
    for i, j, n in bloques:
        for k in range(n):
            t0[i + k] = oidas[j + k]['t0']; t1[i + k] = oidas[j + k]['t1']; ok += 1
    # interpolar los que no coinciden (por largo de letras) entre vecinos ya conocidos
    i = 0
    while i < len(a):
        if t0[i] is not None:
            i += 1; continue
        j = i
        while j < len(a) and t0[j] is None:
            j += 1
        ini = t1[i - 1] if i > 0 else 0.0
        fin = t0[j] if j < len(a) else dur
        tot = sum(len(a[k]) + 1 for k in range(i, j)); acu = 0
        for k in range(i, j):
            t0[k] = ini + (fin - ini) * acu / tot; acu += len(a[k]) + 1
            t1[k] = ini + (fin - ini) * acu / tot
        i = j
    for k in range(len(a)):  # que nunca se crucen
        if k and t0[k] < t0[k - 1]:
            t0[k] = t0[k - 1]
        if t1[k] < t0[k]:
            t1[k] = t0[k] + .05
    return t0, t1, ok / max(1, len(a))


def main():
    guion_ruta, salida = sys.argv[1], sys.argv[2]
    externo = sys.argv[sys.argv.index('--audio') + 1] if '--audio' in sys.argv else None
    guion = json.load(open(guion_ruta, encoding='utf-8'))
    os.makedirs(salida, exist_ok=False)
    wav = os.path.join(salida, 'voz.wav')
    t_ini = time.time()
    if externo:
        sh(['ffmpeg', '-v', 'error', '-y', '-i', externo, '-ac', '1', '-ar', '24000', wav])
        x, sr = leer_wav(wav)
        dur_voz = len(x) / sr
    else:
        dur_voz = voz_gratis(guion, wav)
    print('voz lista', round(dur_voz, 1), 's', round(time.time() - t_ini), 's de trabajo', flush=True)
    w16 = os.path.join(salida, 'voz16k.wav')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-ac', '1', '-ar', '16000', w16])
    script = palabras_guion(guion)
    oidas = transcribir(w16)
    t0, t1, cobertura = alinear(script, oidas, dur_voz)
    print('alineación: %.0f%% de las palabras coinciden con lo que se oye' % (cobertura * 100), flush=True)

    fin_video = dur_voz + .12
    palabras = [{'p': script[k]['p'], 't0': round(t0[k], 3), 't1': round(t1[k], 3)} for k in range(len(script))]
    beats, k0 = [], 0
    for i, b in enumerate(guion['beats']):
        n = len(b['texto'].split())
        idx = range(k0, k0 + n); k0 += n
        ini = 0.0 if i == 0 else max(0.0, t0[idx[0]] - .04)
        beats.append({'escena': b['escena'], 't0': ini, 'idx': list(idx), 'claves': b.get('claves', []), 'tit': b.get('titulos', [])})
    for i, b in enumerate(beats):
        b['t1'] = beats[i + 1]['t0'] if i + 1 < len(beats) else fin_video
        b['anclas'] = {}
        for k in b['idx']:
            b['anclas'].setdefault(script[k]['n'], round(t0[k], 3))
            b['anclas'].setdefault(script[k]['p'].lower().strip('.,:;?!¿¡'), round(t0[k], 3))
        titulos = []
        for ti in b['tit']:
            clave = norm(ti['en']); t = b['t0']
            for k in b['idx']:
                if script[k]['n'] == clave:
                    t = max(b['t0'], t0[k] - .05); break
            titulos.append({'t': round(t, 3), 'fin': round(t + ti.get('dur', 2.2), 3), 'texto': ti['texto'], 'color': ti.get('color', 'dor'), 'tam': ti.get('tam')})
        b['titulos'] = titulos
        del b['tit'], b['idx']
    datos = {'dur': fin_video, 'beats': beats, 'palabras': palabras}
    dj = os.path.join(salida, 'datos.json')
    json.dump(datos, open(dj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    mudo = os.path.join(salida, 'sin_audio.mp4')
    sh([sys.executable, '-I', os.path.join(AQUI, 'render.py'), dj, mudo])

    # audio: voz + colchón suave original + campanita al salir cada título (todo sintetizado aquí, sin derechos)
    import audio_citas
    tit = sorted({ti['t'] for b in beats for ti in b['titulos']})
    bed = audio_citas.audio(fin_video, tit, os.path.join(salida, 'colchon'), guion.get('musica', 'esperanza'), guion.get('semilla', 7))
    mezcla = os.path.join(salida, 'mezcla.wav')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-i', bed, '-filter_complex',
        '[0:a]loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,apad=whole_dur=%.3f[v];[1:a]aresample=44100,volume=%s[b];'
        '[v][b]amix=inputs=2:duration=first:normalize=0,atrim=0:%.3f,afade=t=in:d=0.005,afade=t=out:st=%.3f:d=0.005[o]'
        % (fin_video, guion.get('volumen_musica', '0.16'), fin_video, fin_video - .005), '-map', '[o]', '-ac', '2', mezcla])
    final = os.path.join(salida, 'reel.mp4')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-i', mezcla, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', final])
    # portada: el cuadro con el título del gancho
    tp = os.path.join(salida, 'tmp_portada')
    sh([sys.executable, '-I', os.path.join(AQUI, 'render.py'), dj, tp, '--cuadros', '0.9'])
    sh(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(tp, 't_000.90.png'), '-q:v', '2', os.path.join(salida, 'cover.jpg')])
    print('LISTO', final, 'duración', round(fin_video, 2), 's; trabajo total', round(time.time() - t_ini), 's')


if __name__ == '__main__':
    main()
