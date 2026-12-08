"""Verificación simbólica y numérica del Anexo 1: Transformada de Laplace bilateral."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import sympy as sp
from scipy import integrate
from sys_helpers import comprobar, comprobar_num, resumen, x, s

j = sp.I


def test_bloques1_a_3():
    # Ej. A.1(b) Opp 9.2
    sp_pos = sp.Symbol("sp_pos", positive=True)
    F1 = sp.integrate(sp.exp(-5 * x) * sp.exp(-(sp_pos - 5) * x), (x, 1, sp.oo))
    comprobar("Ej.A1(b) Laplace e^{-5x}u(x-1)", F1, sp.exp(-sp_pos) / sp_pos)
    G1 = sp.integrate(-sp.exp(-5 * x) * sp.exp(-(-sp_pos - 5) * x), (x, -sp.oo, 1))
    comprobar("Ej.A1(b) Laplace -e^{-5x}u(-x+1)", G1, sp.exp(sp_pos) / (-sp_pos))

    # Ej. A.4(a) Opp 9.9
    comprobar("Ej.A4(a) fracciones simples", sp.apart(2 * (s + 2) / (s ** 2 + 7 * s + 12), s), -2 / (s + 3) + 4 / (s + 4))
    # Ej. A.4(b) Opp 9.13
    comprobar("Ej.A4(b) alpha=-1, beta=1/2", sp.simplify(sp.Rational(1, 2) / (s + 1) + sp.Rational(1, 2) / (s - 1)), s / (s ** 2 - 1))

    # Ej. A.5 Opp 9.22
    comprobar("Ej.A5(d)", sp.apart((s + 2) / (s ** 2 + 7 * s + 12), s), -1 / (s + 3) + 2 / (s + 4))
    comprobar("Ej.A5(e)", sp.apart((s + 1) / (s ** 2 + 5 * s + 6), s), -1 / (s + 2) + 2 / (s + 3))
    comprobar("Ej.A5(f) impropia",
              sp.simplify((s + 1) ** 2 / (s ** 2 - s + 1) - (1 + 3 * (s - sp.Rational(1, 2)) / ((s - sp.Rational(1, 2)) ** 2 + sp.Rational(3, 4))
                                                              + sp.sqrt(3) * (sp.sqrt(3) / 2) / ((s - sp.Rational(1, 2)) ** 2 + sp.Rational(3, 4)))), 0)
    comprobar("Ej.A5(g) impropia polo doble", sp.apart((s ** 2 - s + 1) / (s + 1) ** 2, s), 1 - 3 / (s + 1) + 3 / (s + 1) ** 2)

    # Ej. A.6 Opp 9.15 y 9.16
    al = sp.Symbol("alpha", real=True)
    comprobar("Ej.A6(b) factorización", sp.expand((s + 1) * (s ** 2 + al * s + al ** 2)),
              s ** 3 + (1 + al) * s ** 2 + al * (al + 1) * s + al ** 2)

    # Ej. A.7 Opp 9.17 y 9.35
    H17 = (2 / s) / (1 + 8 / s) + (1 / s) / (1 + 2 / s)
    comprobar("Ej.A7(a) Opp 9.17", sp.simplify(H17 - (3 * s + 12) / (s ** 2 + 10 * s + 16)), 0)
    H35 = (1 - 1 / s - 6 / s ** 2) / (1 + 2 / s + 1 / s ** 2)
    comprobar("Ej.A7(b) Opp 9.35", sp.simplify(H35 - (s ** 2 - s - 6) / (s ** 2 + 2 * s + 1)), 0)


def test_examenes_anexo01():
    # --- Ej. A.8: Enero 2023, Ej. 2 ---
    H_e23 = 1 + sp.Rational(7, 2) * s + sp.Rational(3, 2) * s ** 2
    comprobar("Ene23-2(a) factorización H(s)", sp.expand((3 * s + 1) * (s + 2) / 2), H_e23)
    comprobar("Ene23-2(b) H^{-1}(s) fracciones simples",
              sp.apart(1 / H_e23, s), sp.Rational(2, 5) / (s + sp.Rational(1, 3)) - sp.Rational(2, 5) / (s + 2))
    # Comprobación numérica de la integral bilateral de h^{-1}(x) en sigma = -1 (dentro de (-2, -1/3))
    s_val = -1.0 + 0.7j
    L_num = (integrate.quad(lambda t: (-0.4 * np.exp(-2 * t) * np.exp(-s_val * t)).real, 0, 50)[0]
             + 1j * integrate.quad(lambda t: (-0.4 * np.exp(-2 * t) * np.exp(-s_val * t)).imag, 0, 50)[0]
             + integrate.quad(lambda t: (-0.4 * np.exp(-t / 3) * np.exp(-s_val * t)).real, -50, 0)[0]
             + 1j * integrate.quad(lambda t: (-0.4 * np.exp(-t / 3) * np.exp(-s_val * t)).imag, -50, 0)[0])
    comprobar_num("Ene23-2(b) L{h^{-1}} en s=-1+0.7j", L_num, 2 / ((3 * s_val + 1) * (s_val + 2)), tol=1e-7)

    # --- Ej. A.9: Junio 2023, Ej. 2 ---
    H1, H2 = 4 / (s + 2), 10 / (s + 5)
    H_j23 = sp.simplify(H1 / (1 - H1 * H2))
    comprobar("Jun23-2(a) H(s) total", sp.simplify(H_j23 - 4 * (s + 5) / ((s + 10) * (s - 3))), 0)
    comprobar("Jun23-2(c) fracciones simples", sp.apart(H_j23, s), sp.Rational(20, 13) / (s + 10) + sp.Rational(32, 13) / (s - 3))

    # --- Ej. A.10: Enero 2024, Cuestión 2 ---
    H_e24 = (s - sp.Rational(1, 2)) / (s ** 2 + 3 * s - 4)
    comprobar("Ene24-2(a) fracciones simples", sp.apart(H_e24, s), sp.Rational(9, 10) / (s + 4) + sp.Rational(1, 10) / (s - 1))

    # --- Ej. A.11: Mayo 2024, Ej. 2 ---
    H_int = (1 / (s + 2)) / (1 - (1 / (s + 2)) * (-1 / s))
    comprobar("May24-2(a) lazo interior = s/(s+1)^2", sp.simplify(H_int - s / (s + 1) ** 2), 0)
    A_m24 = (1 / (s + 1)) * H_int
    H_m24 = sp.simplify(A_m24 / (1 - A_m24 * (1 / s)))
    comprobar("May24-2(a) H(s) = 1/(s^2+3s+3)", sp.simplify(H_m24 - 1 / (s ** 2 + 3 * s + 3)), 0)
    # Comprobación numérica de L{h(x)} en s = 0.5 + 1.2j
    sv = 0.5 + 1.2j
    h_m24 = lambda t: (2 / np.sqrt(3)) * np.exp(-1.5 * t) * np.sin(np.sqrt(3) / 2 * t)
    Lm24 = (integrate.quad(lambda t: (h_m24(t) * np.exp(-sv * t)).real, 0, 50)[0]
            + 1j * integrate.quad(lambda t: (h_m24(t) * np.exp(-sv * t)).imag, 0, 50)[0])
    comprobar_num("May24-2(c) L{h(x)} numérico", Lm24, 1 / (sv ** 2 + 3 * sv + 3), tol=1e-9)

    # --- Ej. A.12: Junio 2024 (Datos), Ej. 3 ---
    comprobar("Jun24D-3(a) (s+2)/(s+3) = 1 - 1/(s+3)", sp.apart((s + 2) / (s + 3), s), 1 - 1 / (s + 3))
    comprobar("Jun24D-3(b) inverso (s+3)/(s+2) = 1 + 1/(s+2)", sp.apart((s + 3) / (s + 2), s), 1 + 1 / (s + 2))
    # (c) comprobación de g(x) por convolución directa en varios x
    f_j24 = lambda t: (1.0 if 0 <= t <= 2 else 0.0) + (1.0 if -2.5 <= t <= -1.5 else 0.0)
    g_tex = lambda t: sum(
        ((2 / 3 + (1 / 3) * np.exp(-3 * (t - ak))) if t >= ak else 0.0)
        - ((2 / 3 + (1 / 3) * np.exp(-3 * (t - bk))) if t >= bk else 0.0)
        for ak, bk in ((-2.5, -1.5), (0.0, 2.0))
    )
    for xv in (-3.0, -2.0, -1.0, 0.5, 1.5, 3.0):
        conv_exp = integrate.quad(lambda u: f_j24(u) * np.exp(-3 * (xv - u)), -3.0, xv, points=[-2.5, -1.5, 0.0, 2.0])[0]
        comprobar_num(f"Jun24D-3(c) g({xv})", f_j24(xv) - conv_exp, g_tex(xv), tol=1e-8)

    # --- Ej. A.13: Mayo 2025, Ej. 2 ---
    comprobar("May25-2(b) H^{-1} = s - 4/(s-1)", sp.apart((s ** 2 - s - 4) / (s - 1), s), s - 4 / (s - 1))
    p1, p2 = (1 - sp.sqrt(17)) / 2, (1 + sp.sqrt(17)) / 2
    comprobar("May25-2(a) polos", sp.expand((s - p1) * (s - p2)), s ** 2 - s - 4)


if __name__ == "__main__":
    test_bloques1_a_3()
    test_examenes_anexo01()
    raise SystemExit(resumen())
