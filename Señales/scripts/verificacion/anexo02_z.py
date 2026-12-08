"""Verificación simbólica y numérica del Anexo 2: Transformada Z bilateral."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import sympy as sp
from sys_helpers import comprobar, comprobar_num, resumen, z

w = sp.Symbol("w")  # w = z^{-1}


def test_bloques1_a_3():
    # Ej. B.1
    comprobar("Ej.B1(a)", sp.simplify(1 / (1 - w / 2) + 1 / (1 + w / 3) - (2 - w / 6) / ((1 - w / 2) * (1 + w / 3))), 0)
    comprobar("Ej.B1(d)", sp.simplify(1 / (1 - 1 / (2 * z)) + (z / 2) / (1 - z / 2) - sp.Rational(3, 4) / ((1 - 1 / (2 * z)) * (1 - z / 2))), 0)

    # Ej. B.6
    comprobar("Ej.B6", sp.simplify(1 / ((1 - w / 3) * (1 - 2 * w)) - (-sp.Rational(1, 5) / (1 - w / 3) + sp.Rational(6, 5) / (1 - 2 * w))), 0)

    # Ej. B.7
    comprobar("Ej.B7(a)", sp.simplify((1 + 2 * w + w ** 2) / (1 - sp.Rational(3, 2) * w + w ** 2 / 2) - (2 + 8 / (1 - w) - 9 / (1 - w / 2))), 0)
    comprobar("Ej.B7(b)", sp.simplify(1 / ((1 - w / 2) ** 2 * (1 - w)) - (4 / (1 - w) - 2 / (1 - w / 2) - 1 / (1 - w / 2) ** 2)), 0)
    # Ej. B.7(c) numérico en z = 2
    s_b7c = sum((1 / np.sqrt(2)) ** k * (np.cos(np.pi * k / 4) - np.sin(np.pi * k / 4)) * (2.0 ** (-k)) for k in range(200))
    comprobar_num("Ej.B7(c) z=2", s_b7c, 2 * (2 - 1) / (4 - 2 + 0.5), tol=1e-10)

    # Ej. B.10
    comprobar("Ej.B10(a)", sp.simplify(1 / ((1 - w / 3) * (1 - w / 2)) - (-2 / (1 - w / 3) + 3 / (1 - w / 2))), 0)
    comprobar("Ej.B10(b)", sp.simplify(-1 / ((1 - w / 2) * (1 - 2 * w)) - (sp.Rational(1, 3) / (1 - w / 2) - sp.Rational(4, 3) / (1 - 2 * w))), 0)

    # Ej. B.11
    comprobar("Ej.B11", sp.simplify(1 / ((1 - w / 2) * (1 - 2 * w)) - (-sp.Rational(1, 3) / (1 - w / 2) + sp.Rational(4, 3) / (1 - 2 * w))), 0)

    # Ej. B.12
    comprobar("Ej.B12 cancelación", sp.simplify((2 + w) / (1 - w / 2 - w ** 2 / 2) - 2 / (1 - w)), 0)

    # Ej. B.13
    comprobar("Ej.B13", sp.simplify(1 / ((1 - w / 2) * (1 - w / 3)) - (3 / (1 - w / 2) - 2 / (1 - w / 3))), 0)

    # Ej. B.18
    comprobar("Ej.B18", sp.simplify((1 + w) / ((1 - w / 2) * (1 - w)) - (-3 / (1 - w / 2) + 4 / (1 - w))), 0)


def test_examenes_anexo02():
    # --- Ej. B.19: Examen Julio 2022, Ej. 1 ---
    H_j22 = 1 / (1 - w / 2) + sp.Rational(1, 2) / (1 - w / 4)
    comprobar("Jul22-1(a) H(z)", sp.simplify(H_j22 - (sp.Rational(3, 2) - w / 2) / (1 - sp.Rational(3, 4) * w + w ** 2 / 8)), 0)
    comprobar("Jul22-1(d) Y(z) fracciones simples",
              sp.simplify((2 + w) * H_j22 - (-4 + 4 / (1 - w / 2) + 3 / (1 - w / 4))), 0)
    # Comprobación en tiempo: y(n) = 2 h(n) + h(n-1)
    h_j22 = lambda k: (0.5 ** k + 0.5 * 0.25 ** k) if k >= 0 else 0.0
    y_j22 = lambda k: (-4.0 if k == 0 else 0.0) + ((4 * 0.5 ** k + 3 * 0.25 ** k) if k >= 0 else 0.0)
    for k in range(-2, 8):
        comprobar_num(f"Jul22-1(d) y({k}) tiempo vs Z", 2 * h_j22(k) + h_j22(k - 1), y_j22(k), tol=1e-12)

    # --- Ej. B.20: Examen Mayo 2023 (Datos), E3 ---
    comprobar("May23D-3(a) H(z) = -3/2 + (5/2)/(1-2w)", sp.simplify((1 + 3 * w) / (1 - 2 * w) - (-sp.Rational(3, 2) + sp.Rational(5, 2) / (1 - 2 * w))), 0)
    comprobar("May23D-3(c) Y(z) fracciones simples",
              sp.apart(-9 * (z + 3) / (z * (z - 2) * (z - 3)), z),
              -sp.Rational(9, 2) / z + sp.Rational(45, 2) / (z - 2) - 18 / (z - 3))
    # Comprobación directa por convolución para Caso 1 (causal: h_c) y Caso 2 (anticausal: h_a)
    hc = lambda k: (-1.5 if k == 0 else 0.0) + (2.5 * (2.0 ** k) if k >= 0 else 0.0)
    ha = lambda k: (-1.5 if k == 0 else 0.0) + (-2.5 * (2.0 ** k) if k <= -1 else 0.0)
    x_m23 = lambda k: 3.0 ** k if k <= 1 else 0.0
    y1_tex = lambda k: (-4.5 if k == 1 else 0.0) + (22.5 * (2.0 ** (k - 1)) if k >= 1 else 0.0) + (18 * (3.0 ** (k - 1)) if k <= 0 else 0.0)
    y2_tex = lambda k: (-4.5 if k == 1 else 0.0) + ((18 * (3.0 ** (k - 1)) - 22.5 * (2.0 ** (k - 1))) if k <= 0 else 0.0)
    for k in range(-3, 5):
        y1_conv = sum(hc(m) * x_m23(k - m) for m in range(max(0, k - 1), 100))
        comprobar_num(f"May23D-3(c) Caso 1 (causal) n={k}", y1_conv, y1_tex(k), tol=1e-9)
        y2_conv = sum(ha(m) * x_m23(k - m) for m in range(-100, 1))
        comprobar_num(f"May23D-3(c) Caso 2 (estable) n={k}", y2_conv, y2_tex(k), tol=1e-9)

    # --- Ej. B.21: Examen Mayo 2025 (Datos), Práctica 2 ---
    H_m25 = (1 + 2 * w) / (1 + 2 * w - 3 * w ** 2)
    comprobar("May25D-P2(a) H(z)", sp.simplify(H_m25 - (sp.Rational(3, 4) / (1 - w) + sp.Rational(1, 4) / (1 + 3 * w))), 0)
    Y_m25 = H_m25 / (1 - 2 * w)
    comprobar("May25D-P2(b) Y(z)", sp.simplify(Y_m25 - (-sp.Rational(3, 4) / (1 - w) + sp.Rational(8, 5) / (1 - 2 * w) + sp.Rational(3, 20) / (1 + 3 * w))), 0)
    # Comprobación en tiempo con la ecuación en diferencias y convolución directa
    h1_m25 = lambda k: 0.75 if k >= 0 else -0.25 * ((-3.0) ** k)
    y_m25_tex = lambda k: (-0.75 + 1.6 * (2.0 ** k)) if k >= 0 else (-0.15 * ((-3.0) ** k))
    for k in range(-4, 6):
        y_conv = sum((2.0 ** m) * h1_m25(k - m) for m in range(0, 120))
        comprobar_num(f"May25D-P2(c) conv. directa n={k}", y_conv, y_m25_tex(k), tol=1e-8)
        # También satisface la ecuación en diferencias!
        lhs = y_m25_tex(k) + 2 * y_m25_tex(k - 1) - 3 * y_m25_tex(k - 2)
        rhs = (2.0 ** k if k >= 0 else 0.0) + 2 * (2.0 ** (k - 1) if k - 1 >= 0 else 0.0)
        comprobar_num(f"May25D-P2 ec. en diferencias n={k}", lhs, rhs, tol=1e-10)


if __name__ == "__main__":
    test_bloques1_a_3()
    test_examenes_anexo02()
    raise SystemExit(resumen())
