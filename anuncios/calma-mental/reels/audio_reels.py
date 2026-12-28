# -*- coding: utf-8 -*-
"""Sonido de los reels de Calma Mental: el mismo colchón suave, aire que respira y cuenco del video aprobado (audio_calma.py),
pero guiado por una lista de eventos: [{t, dur, aire: 'sube'|'baja'|None, cuenco: Hz|None}]. Todo sintetizado, sin música de terceros."""
import wave
import numpy as np
from audio_calma import _sin, _filtro, _reverb, _cuenco, SR


def audio(total, eventos, salida, cuenco_inicio=True):
    n = int(total * SR); t = np.arange(n) / SR
    notas = ((73.42, 0.5, 11.0), (110.0, 0.5, 13.0), (146.83, 0.7, 9.0), (220.0, 0.6, 15.0), (329.63, 0.3, 17.0))
    pad = np.zeros(n)
    for i, (f, a, per) in enumerate(notas):
        lfo = 0.65 + 0.35 * np.sin(2 * np.pi * t / per + i * 1.3)
        pad += a * lfo * (_sin(f, t) + 0.7 * _sin(f * 1.0022, t, 0.7) + 0.5 * _sin(f * 0.9978, t, 1.9))
    pad = _reverb(pad); pad *= 0.075 / np.sqrt(np.mean(pad ** 2)) * 0.4
    r = np.random.default_rng(3); ruido = r.standard_normal(n)
    ruido = _filtro(ruido, lambda f: (1 / (1 + (f / 650.0) ** 4)) * (f / (f + 150.0))); ruido /= np.abs(ruido).max()
    env = np.full(n, 0.12, np.float32)
    for e in eventos:
        if e.get('aire') not in ('sube', 'baja'): continue
        a, b = (0.12, 1.0) if e['aire'] == 'sube' else (1.0, 0.12)
        s = int(e['t'] * SR); m = int(e['dur'] * SR); m = min(m, n - s)
        if m <= 0: continue
        u = np.linspace(0, 1, m); sm = u * u * (3 - 2 * u); env[s:s + m] = a + (b - a) * sm
    env = _filtro(env.astype(np.float64), lambda f: 1 / (1 + (f / 2.0) ** 2)); aire = ruido * env * 0.075
    cu = np.zeros(n)
    if cuenco_inicio: cu += _cuenco(0.5, 220.0, 0.05, n)
    for e in eventos:
        if e.get('cuenco'): cu += _cuenco(e['t'], float(e['cuenco']), 0.07 if e['cuenco'] > 250 else 0.05, n)
    cu = _reverb(cu, seg=3.0, mezcla=0.35, semilla=5)
    x = pad + aire + cu
    x *= np.clip(t / 2.0, 0, 1) * np.clip((total - t) / 2.5, 0, 1)
    x = _filtro(x, lambda f: 1 / (1 + (f / 3800.0) ** 2)); x = x / np.abs(x).max() * 0.7
    st = np.repeat((x * 32767).astype(np.int16)[:, None], 2, axis=1)
    wav = salida + '.wav'
    with wave.open(wav, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
    return wav
