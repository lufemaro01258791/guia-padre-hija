# -*- coding: utf-8 -*-
"""Música original para las citas en video de Esencia de Hoy.
Todo se sintetiza aquí (piano suave + colchón + campanita al aparecer cada línea): no usa canciones, muestras ni sonidos de terceros,
así que no hay reclamos de derechos en TikTok, Instagram ni Facebook.
Uso: audio(total_seg, tiempos_de_lineas, salida_sin_extension, modo, semilla) -> ruta del .wav"""
import wave
import numpy as np

SR = 44100
# Acordes en notas MIDI (bajo, y tres notas de arriba). Cada modo es una progresión de 4 acordes que se repite.
MODOS = {
    'calido':    [(48, 55, 60, 64), (45, 57, 60, 64), (41, 57, 60, 65), (43, 55, 59, 62)],   # C  Am F  G
    'nostalgia': [(45, 57, 60, 64), (41, 57, 60, 65), (48, 55, 60, 64), (43, 55, 59, 62)],   # Am F  C  G
    'esperanza': [(41, 57, 60, 65), (48, 55, 60, 64), (43, 55, 59, 62), (45, 57, 60, 64)],   # F  C  G  Am
}


def _hz(m): return 440.0 * 2 ** ((m - 69) / 12.0)


def _filtro(x, fn):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1.0 / SR)
    return np.fft.irfft(X * fn(f), len(x))


def _reverb(x, seg=2.8, mezcla=0.38, semilla=7):
    r = np.random.default_rng(semilla); n = int(seg * SR)
    ir = r.standard_normal(n) * np.exp(-np.arange(n) / SR * 2.8)
    ir = _filtro(ir, lambda f: 1 / (1 + (f / 2600.0) ** 2)); ir[0] = 0; ir /= np.abs(ir).sum() * 0.18
    N = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return x * (1 - mezcla) + y * mezcla


def _nota(f, dur, n_total, t0, amp, rng):
    """Una nota de piano suave: armónicos que se apagan a distinta velocidad."""
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 5200: break
        tau = 2.2 / (1 + 0.75 * k)
        y += (1.0 / k ** 1.15) * np.exp(-t / tau) * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28))
    y *= np.clip(t / 0.006, 0, 1) * np.clip((dur - t) / 0.25, 0, 1) * amp
    out = np.zeros(n_total); s = max(0, int(t0 * SR))
    m = min(n, n_total - s)
    if m > 0: out[s:s + m] = y[:m]
    return out


def _campana(t0, f, amp, n_total):
    n = int(2.4 * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.35)) * np.exp(-t / 0.9)
    y *= np.clip(t / 0.004, 0, 1) * amp
    out = np.zeros(n_total); s = int(t0 * SR); m = min(n, n_total - s)
    if m > 0: out[s:s + m] = y[:m]
    return out


def audio(total, tiempos, salida, modo='calido', semilla=1, bpm=64):
    rng = np.random.default_rng(semilla)
    n = int(total * SR); t = np.arange(n) / SR
    prog = MODOS[modo]
    paso = 60.0 / bpm            # una negra
    compas = paso * 4            # un acorde por compás
    x = np.zeros(n)
    # Acordes: bajo largo + arpegio suave en corcheas.
    k = 0; t0 = 0.0
    while t0 < total - 0.3:
        b, a, c, d = prog[k % 4]
        x += _nota(_hz(b - 12), compas + 0.8, n, t0, 0.55, rng)
        patron = [a, c, d, c, a, c, d, c] if k % 2 == 0 else [c, d, a, d, c, d, a, d]
        for i, m in enumerate(patron):
            ti = max(0.0, t0 + i * (paso / 2) + rng.uniform(-0.012, 0.012))
            if ti < total - 0.2:
                x += _nota(_hz(m), 2.4, n, ti, rng.uniform(0.22, 0.34), rng)
        k += 1; t0 += compas
    # Colchón de cuerdas suaves (acorde inicial sostenido, con respiración lenta).
    pad = np.zeros(n)
    for j, m in enumerate(prog[0][1:]):
        lfo = 0.7 + 0.3 * np.sin(2 * np.pi * t / (9.0 + j) + j)
        pad += lfo * (np.sin(2 * np.pi * _hz(m - 12) * t) + 0.6 * np.sin(2 * np.pi * _hz(m - 12) * 1.003 * t))
    pad = _filtro(pad, lambda f: 1 / (1 + (f / 900.0) ** 2))
    pad *= 0.10 / (np.sqrt(np.mean(pad ** 2)) + 1e-9) * 0.5
    x = x + pad
    # Campanita suave cuando aparece cada línea de texto.
    for i, tl in enumerate(tiempos):
        x += _campana(tl, (880.0, 1318.5, 1174.7)[i % 3], 0.05, n)
    x = _reverb(x)
    x = _filtro(x, lambda f: 1 / (1 + (f / 4200.0) ** 2) * (f / (f + 45.0)))
    x *= np.clip(t / 1.2, 0, 1) * np.clip((total - t) / 2.2, 0, 1)
    x = x / (np.abs(x).max() + 1e-9) * 0.72
    # Estéreo leve: la derecha llega 9 ms después.
    d = int(0.009 * SR); der = np.concatenate([np.zeros(d), x[:-d]])
    st = np.stack([x, der * 0.97], axis=1)
    wav = salida + '.wav'
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    return wav


if __name__ == '__main__':
    import sys
    print(audio(float(sys.argv[2]) if len(sys.argv) > 2 else 12.0, [1.0, 3.0, 5.0], sys.argv[1] if len(sys.argv) > 1 else '/tmp/prueba_citas', 'calido', 1))
