# -*- coding: utf-8 -*-
"""Sonido original para los retos de respiración (estilo «reto con contador y niveles»).
Todo se sintetiza aquí: una nota suave que sube mientras se inhala y baja mientras se exhala, un colchón grave,
campanitas al terminar cada vuelta y un acorde de alivio. No usa canciones, muestras ni sonidos de terceros.
Reutiliza la reverb, el filtro y la campanita de anuncios/citas-sonido/audio_citas.py.
Uso: audio(total, ciclos, campanas, salida, acorde_t=None, semilla=3, pulsos=None) -> ruta del .wav
 - ciclos: lista de (inicio, segundos_inhalar, segundos_exhalar)
 - campanas: lista de (segundo, frecuencia_hz, volumen)
 - pulsos: lista de segundos en que suena un «tum» grave y suave (el reloj de los retos sin respiración)"""
import os
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'citas-sonido'))
import audio_citas as ac  # noqa: E402

SR = ac.SR
F_BAJA, F_ALTA = 196.0, 293.66      # sol3 a re4: el tono sube al inhalar y baja al exhalar


def _suave(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def _guia(inh, exh):
    """Una vuelta de respiración: tono que sube (inhalar) y baja (exhalar) con su volumen. Devuelve array mono."""
    n_i, n_e = int(inh * SR), int(exh * SR)
    xi = np.arange(n_i) / max(n_i - 1, 1)
    xe = np.arange(n_e) / max(n_e - 1, 1)
    f = np.concatenate([F_BAJA + (F_ALTA - F_BAJA) * _suave(xi), F_ALTA - (F_ALTA - F_BAJA) * _suave(xe)])
    a = np.concatenate([_suave(xi) ** 1.3, (1 - _suave(xe)) ** 1.1])
    n = len(f)
    t = np.arange(n) / SR
    f = f * (1 + 0.0018 * np.sin(2 * np.pi * 4.6 * t))              # vibrato casi imperceptible
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + 0.34 * np.sin(2 * ph) + 0.14 * np.sin(3 * ph) + 0.55 * np.sin(ph * 2 / 3)
    return y * a * 0.20


def _tum(tc, amp, n):
    """Un latido suave: nota grave que se apaga rápido."""
    y = np.zeros(n)
    s = int(tc * SR)
    m = int(0.55 * SR)
    if s >= n:
        return y
    m = min(m, n - s)
    tt = np.arange(m) / SR
    env = np.exp(-tt / 0.11) * np.clip(tt / 0.006, 0, 1)
    y[s:s + m] = (np.sin(2 * np.pi * 130.8 * tt) + 0.35 * np.sin(2 * np.pi * 261.6 * tt)) * env * amp
    return y


def audio(total, ciclos, campanas, salida, acorde_t=None, semilla=3, pulsos=None):
    rng = np.random.default_rng(semilla)
    n = int(total * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    # Colchón grave muy suave (sol2 y re3), con respiración lenta.
    bajo = (np.sin(2 * np.pi * 98.0 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 11.0)) +
            0.7 * np.sin(2 * np.pi * 146.8 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 13.0 + 1.0)))
    x += bajo * 0.045 * np.clip(t / 1.5, 0, 1)
    # Guía de respiración.
    for (t0, inh, exh) in ciclos:
        g = _guia(inh, exh)
        s = int(t0 * SR)
        m = min(len(g), n - s)
        if m > 0:
            x[s:s + m] += g[:m]
    # Latidos suaves (reloj).
    for tp in (pulsos or []):
        x += _tum(tp, 0.075, n)
    # Campanitas.
    for (tc, fr, amp) in campanas:
        x += ac._campana(tc, fr, amp, n)
    # Acorde de alivio al final del reto (do-mi-sol-do arpegiado y campanita alta).
    if acorde_t is not None:
        for k, m in enumerate((60, 64, 67, 72)):
            x += ac._nota(ac._hz(m), 3.4, n, acorde_t + 0.14 * k, 0.30 if m < 72 else 0.22, rng)
        x += ac._campana(acorde_t + 0.5, 1568.0, 0.05, n)
    x = ac._reverb(x, seg=2.6, mezcla=0.34, semilla=11)
    x = ac._filtro(x, lambda f: 1 / (1 + (f / 4000.0) ** 2) * (f / (f + 40.0)))
    x *= np.clip(t / 0.25, 0, 1) * np.clip((total - t) / 1.3, 0, 1)
    x = x / (np.abs(x).max() + 1e-9) * 0.72
    d = int(0.009 * SR)
    der = np.concatenate([np.zeros(d), x[:-d]])
    st = np.stack([x, der * 0.97], axis=1)
    wav = salida + '.wav'
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    return wav


if __name__ == '__main__':
    print(audio(24.0, [(2.0, 4.0, 6.0), (12.0, 4.0, 6.0)], [(12.0, 880.0, 0.08), (22.0, 1046.5, 0.08)],
                sys.argv[1] if len(sys.argv) > 1 else '/tmp/prueba_reto', acorde_t=19.0))
