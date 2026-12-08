#!/usr/bin/env python3
"""Verificación del Tema NN.  Ejecutar: .venv/bin/python scripts/verificacion/temaNN.py

Una función test_* por ejercicio o ejemplo con resultado calculable.
Calcula a partir del ENUNCIADO, no copiando la solución del .tex.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sys_helpers import *  # noqa: E402,F401,F403


def test_ej01():
    """Ej. 1 — TF de f(x) = e^{-2(x-1)} u(x-1).  Solución del .tex: e^{-jξ}/(2+jξ)."""
    f = sp.exp(-2 * (x - 1)) * u(x - 1)
    comprobar("Ej.1 TF", tf_vc(f), sp.exp(-j * xi) / (2 + j * xi))


def test_ej02():
    """Ej. 2 — contraste numérico cuando sympy no resuelve."""
    val = tf_vc_num(lambda t: np.exp(-abs(t - 1) * 2), 0.7)
    comprobar_num("Ej.2 TF en ξ=0.7", val, np.exp(-0.7j) * 4 / (4 + 0.7**2))


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    raise SystemExit(resumen())
