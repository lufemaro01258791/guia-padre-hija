# -*- coding: utf-8 -*-
"""Voz hablada GRATIS y sin internet (después de bajar el modelo una sola vez): Kokoro (licencia Apache 2.0) con sherpa-onnx.
Voces en español: em_alex (hombre, id 29), em_santa (hombre, id 53), ef_dora (mujer, id 28).
Preparación (una sola vez, ver LEEME.md):
  pip install --target ~/sherpa_1x "sherpa-onnx==1.13.8"      # la 2.x ya no trae el motor fonético que el español necesita
  curl -L -o k.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2   # 350 MB
  (extraer en una carpeta NUEVA y poner su ruta en KOKORO_DIR)
Uso desde Python:  from voz import Voz; Voz().frase("Hola", 'alex', 1.2) -> (muestras float32, 24000)"""
import glob, os, sys, wave
import numpy as np

SHERPA = os.environ.get('SHERPA_1X', '/home/claude/sherpa_old')
KOKORO = os.environ.get('KOKORO_DIR') or (glob.glob('/home/claude/tts_work/kokoro/x/kokoro-multi-lang-v1_0') or [''])[0]
IDS = {'alex': 29, 'santa': 53, 'dora': 28}


class Voz:
    def __init__(self):
        if os.path.isdir(SHERPA):
            sys.path.insert(0, SHERPA)
        import sherpa_onnx
        k = KOKORO
        cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
            kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
                model=k + '/model.onnx', voices=k + '/voices.bin', tokens=k + '/tokens.txt',
                data_dir=k + '/espeak-ng-data', dict_dir=k + '/dict', lexicon='', lang='es'),
            num_threads=2, provider='cpu'))
        self.tts = sherpa_onnx.OfflineTts(cfg)

    def frase(self, texto, voz='alex', velocidad=1.15):
        a = self.tts.generate(texto, sid=IDS[voz], speed=velocidad)
        if not len(a.samples):
            raise RuntimeError('La voz no devolvió audio para: ' + texto)
        return np.array(a.samples, dtype=np.float32), a.sample_rate


def guardar_wav(ruta, muestras, sr):
    x = (np.clip(muestras, -1, 1) * 32767).astype(np.int16)
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())


def recortar_silencio(x, sr, umbral=0.012, margen=0.03):
    """Quita el silencio del principio y del final (para que el video empiece y termine en la voz)."""
    a = np.abs(x)
    idx = np.where(a > umbral)[0]
    if not len(idx):
        return x
    i0 = max(0, idx[0] - int(margen * sr)); i1 = min(len(x), idx[-1] + int(margen * sr))
    return x[i0:i1]
