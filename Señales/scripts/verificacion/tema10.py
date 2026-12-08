"""Verificación simbólica y numérica del Tema 10: TF en variable discreta, DFT y FFT.

Convención del curso (CLAUDE.md):
  X(Omega) = sum_{n=-inf}^{inf} x(n) e^{-j Omega n}  (2pi-periódica)
  x(n)     = (1/(2pi)) int_{-pi}^{pi} X(Omega) e^{j Omega n} dOmega
  sinc(u)  = sin(u)/u (NO normalizada)
  X_d(m)   = sum_{n=0}^{N-1} x(n) e^{-j m (2pi/N) n}
  x(n)     = (1/N) sum_{m=0}^{N-1} X_d(m) e^{j m (2pi/N) n}
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import sympy as sp
from scipy import integrate
from sys_helpers import comprobar, comprobar_num, resumen, dft, idft, conv_vd, conv_circular, j, n, Omega

pi = sp.pi
w = sp.Symbol("w")  # w = e^{-j Omega}
Om = sp.Symbol("Om", real=True)


def _dtft_num(valores: dict[int, complex], om: float) -> complex:
    return sum(v * np.exp(-1j * om * k) for k, v in valores.items())


def _idtft_num(Xfunc, nval: int) -> complex:
    re = integrate.quad(lambda u: (Xfunc(u) * np.exp(1j * u * nval)).real, -np.pi, np.pi, limit=400)[0] / (2 * np.pi)
    im = integrate.quad(lambda u: (Xfunc(u) * np.exp(1j * u * nval)).imag, -np.pi, np.pi, limit=400)[0] / (2 * np.pi)
    return re + 1j * im


def _sinc_np(u):
    return np.sinc(np.asarray(u) / np.pi)


def test_teoria_tema10():
    """Teoría y ejemplos de diapositivas (conv. periódica, Dirichlet, Slide 32, DFT/interp)."""
    # Ejemplo Slide 15: convolución periódica en frecuencia de rect(Om/pi) y rect(Om/(3pi/2))
    X1 = lambda u: 1.0 if abs(((u + np.pi) % (2 * np.pi)) - np.pi) < np.pi / 2 else 0.0
    X2 = lambda u: 1.0 if abs(((u + np.pi) % (2 * np.pi)) - np.pi) < 3 * np.pi / 4 else 0.0
    for om, esp in [(0.0, 0.5), (np.pi / 4, 0.5), (np.pi / 2, 0.375), (3 * np.pi / 4, 0.25), (np.pi, 0.25)]:
        conv = integrate.quad(lambda th: X1(th) * X2(om - th), -np.pi, np.pi, limit=400,
                              points=[-np.pi / 2, np.pi / 2])[0] / (2 * np.pi)
        comprobar_num(f"Teoría Ej. conv. periódica Om={om:.3f}", conv, esp, tol=1e-5)

    # Par IV: a^{|n|} <-> (1-a^2)/(1-2a cos(Om)+a^2)
    for av in (0.5, 1 / 3, -0.7):
        for om in (0.0, 0.8, 2.3):
            s_dir = sum(av ** abs(k) * np.exp(-1j * om * k) for k in range(-200, 201))
            comprobar_num(f"Teoría a^|n| a={av:.2f}, Om={om}", s_dir, (1 - av ** 2) / (1 - 2 * av * np.cos(om) + av ** 2), tol=1e-10)

    # Par V: (1/(1-e^{-jOm})) - 1/2 = (1+e^{-jOm})/(2(1-e^{-jOm})) = (1/(2j)) cot(Om/2)
    expr_u = 1 / (1 - sp.exp(-j * Om)) - sp.Rational(1, 2)
    comprobar("Teoría Par V: 1/(1-e^{-jOm}) - 1/2 = (1+e^{-jOm})/(2(1-e^{-jOm}))",
              sp.simplify(expr_u - (1 + sp.exp(-j * Om)) / (2 * (1 - sp.exp(-j * Om)))), 0)
    comprobar_num("Teoría Par V: parte impar = (1/(2j)) cot(Om/2) en Om=1.1",
                  1 / (1 - np.exp(-1.1j)) - 0.5, 1 / (2j * np.tan(1.1 / 2)), tol=1e-12)

    # Ejemplo Slide 32: H = 2/((1-w/2)(1-w/4)) = 4/(1-w/2) - 2/(1-w/4)
    H32 = 2 / ((1 - w / 2) * (1 - w / 4))
    comprobar("Slide 32(c) H(w) fracciones simples", sp.simplify(H32 - (4 / (1 - w / 2) - 2 / (1 - w / 4))), 0)
    Y32 = H32 / (1 - w / 4)
    comprobar("Slide 32(d) Y(w) polo doble", sp.simplify(Y32 - (8 / (1 - w / 2) - 4 / (1 - w / 4) - 2 / (1 - w / 4) ** 2)), 0)
    # Verificación en tiempo: ecuación en diferencias y(n) - 3/4 y(n-1) + 1/8 y(n-2) = 2 (1/4)^n u(n)
    y32 = lambda k: (8 * 0.5 ** k - (2 * k + 6) * 0.25 ** k) if k >= 0 else 0.0
    for k in range(12):
        lhs = y32(k) - 0.75 * y32(k - 1) + 0.125 * y32(k - 2)
        comprobar_num(f"Slide 32(d) ec. en diferencias n={k}", lhs, 2 * 0.25 ** k, tol=1e-12)

    # Interpolación de Dirichlet (N=5 impar)
    x5 = np.array([1.0, 2.0, -1.0, 0.5, 3.0])
    Xd5 = dft(x5)
    for om in (0.37, 1.92, 4.11):
        X_exact = sum(x5[k] * np.exp(-1j * om * k) for k in range(5))
        om0 = 2 * np.pi / 5
        X_int = sum(Xd5[m] * (np.sin(2.5 * (om - m * om0)) / np.sin(0.5 * (om - m * om0)))
                    * np.exp(-1j * (om - m * om0) * 2) for m in range(5)) / 5
        comprobar_num(f"Teoría interp. Dirichlet N=5 Om={om}", X_int, X_exact, tol=1e-11)


def test_bloque1():
    """Bloque I: Ej. 10.1 a 10.13."""
    # Ej. 10.1: ortogonalidad
    for r in (0, 1, -2, 5):
        val = integrate.quad(lambda u: np.cos(u * r), -np.pi, np.pi)[0] / (2 * np.pi)
        comprobar_num(f"Ej.01 ortogonalidad r={r}", val, 1.0 if r == 0 else 0.0, tol=1e-12)

    # Ej. 10.2 (Opp 5.1)
    for om in (0.0, 0.9, np.pi):
        s1 = sum(0.5 ** (k - 1) * np.exp(-1j * om * k) for k in range(1, 200))
        comprobar_num(f"Ej.02(a) Om={om:.2f}", s1, np.exp(-1j * om) / (1 - 0.5 * np.exp(-1j * om)), tol=1e-10)
        s2 = sum(0.5 ** abs(k - 1) * np.exp(-1j * om * k) for k in range(-200, 201))
        comprobar_num(f"Ej.02(b) Om={om:.2f}", s2, 3 * np.exp(-1j * om) / (5 - 4 * np.cos(om)), tol=1e-10)

    # Ej. 10.3 (Opp 5.2)
    for om in (0.4, 1.3):
        comprobar_num("Ej.03(a)", _dtft_num({-1: 1, 1: 1}, om), 2 * np.cos(om), tol=1e-12)
        comprobar_num("Ej.03(b)", _dtft_num({-2: 1, 2: -1}, om), 2j * np.sin(2 * om), tol=1e-12)

    # Ej. 10.4 (Hsu 6.11, 6.12, 6.66)
    for om in (0.5, 2.1):
        s4a = sum((2.0 ** k) * np.exp(-1j * om * k) for k in range(-200, 0))
        comprobar_num(f"Ej.04(a) a=2 Om={om}", s4a, -1 / (1 - 2 * np.exp(-1j * om)), tol=1e-10)
        N = 7
        s4b = sum(np.exp(-1j * om * k) for k in range(N))
        comprobar_num(f"Ej.04(b) N=7 Om={om}", s4b, np.exp(-1j * om * (N - 1) / 2) * np.sin(N * om / 2) / np.sin(om / 2), tol=1e-12)
        comprobar_num("Ej.04(d)", _dtft_num({1: 1, 2: 2, -1: -1, -2: -2}, om), -2j * np.sin(om) - 4j * np.sin(2 * om), tol=1e-12)

    # Ej. 10.5 (Slides 18, 19, 22)
    prod = sum((0.5 * _sinc_np(np.pi * k / 2)) * (0.5 * _sinc_np(np.pi * k / 2) * (-1) ** k) for k in range(-5000, 5001))
    comprobar_num("Ej.05(a) ortogonalidad sinc y sinc*(-1)^n", prod, 0.0, tol=1e-4)
    for k in range(-5, 6):
        z_exact = 1.5 * _sinc_np(1.5 * np.pi * k)
        z_rec = _idtft_num(lambda u: 1.0 if abs(u) < np.pi / 2 else 2.0, k)
        comprobar_num(f"Ej.05(b) Delta=3pi n={k}", z_rec, z_exact, tol=1e-6)

    # Ej. 10.7 (Soliman 7.12-7.13)
    for om in (0.6, 1.8):
        comprobar_num("Ej.07(a)", _dtft_num({-2: -1, -1: 2, 0: 3, 1: 2, 2: -1}, om), 3 + 4 * np.cos(om) - 2 * np.cos(2 * om), tol=1e-12)
        av, om0 = 0.6, 0.9
        s7b = sum(av ** k * np.cos(om0 * k) * np.exp(-1j * om * k) for k in range(250))
        comprobar_num("Ej.07(b)", s7b, (1 - av * np.cos(om0) * np.exp(-1j * om)) / (1 - 2 * av * np.cos(om0) * np.exp(-1j * om) + av ** 2 * np.exp(-2j * om)), tol=1e-10)
        s7c = sum(k * av ** k * np.exp(-1j * om * k) for k in range(250))
        comprobar_num("Ej.07(c)", s7c, av * np.exp(-1j * om) / (1 - av * np.exp(-1j * om)) ** 2, tol=1e-10)
        s7d = sum(0.5 ** k * np.sin(np.pi * k / 4) * np.exp(-1j * om * k) for k in range(250))
        comprobar_num("Ej.07(d)", s7d, (np.sqrt(2) / 4 * np.exp(-1j * om)) / (1 - np.sqrt(2) / 2 * np.exp(-1j * om) + 0.25 * np.exp(-2j * om)), tol=1e-10)

    # Ej. 10.8 (Opp 5.21)
    for om in (0.7, 2.2):
        comprobar_num("Ej.08(a)", sum(np.exp(-1j * om * k) for k in range(2, 6)), np.exp(-3.5j * om) * np.sin(2 * om) / np.sin(om / 2), tol=1e-12)
        comprobar_num("Ej.08(b)", sum(0.5 ** (-k) * np.exp(-1j * om * k) for k in range(-200, 0)), 0.5 * np.exp(1j * om) / (1 - 0.5 * np.exp(1j * om)), tol=1e-10)
        comprobar_num("Ej.08(c)", sum((1 / 3) ** abs(k) * np.exp(-1j * om * k) for k in range(-200, -1)), (1 / 9) * np.exp(2j * om) / (1 - (1 / 3) * np.exp(1j * om)), tol=1e-10)
        s8d = sum((2.0 ** k) * np.sin(np.pi * k / 4) * np.exp(-1j * om * k) for k in range(-200, 1))
        comprobar_num("Ej.08(d)", s8d, (-np.sqrt(2) / 4 * np.exp(1j * om)) / (1 - np.sqrt(2) / 2 * np.exp(1j * om) + 0.25 * np.exp(2j * om)), tol=1e-10)
        s8e = sum(0.5 ** abs(k) * np.cos(np.pi * (k - 1) / 8) * np.exp(-1j * om * k) for k in range(-200, 201))
        esp8e = (np.exp(-1j * np.pi / 8) / 2) * 3 / (5 - 4 * np.cos(om - np.pi / 8)) + (np.exp(1j * np.pi / 8) / 2) * 3 / (5 - 4 * np.cos(om + np.pi / 8))
        comprobar_num("Ej.08(e)", s8e, esp8e, tol=1e-10)
        comprobar_num("Ej.08(f)", sum(k * np.exp(-1j * om * k) for k in range(-3, 4)), -2j * (np.sin(om) + 2 * np.sin(2 * om) + 3 * np.sin(3 * om)), tol=1e-12)
        s8j = sum((k - 1) * (1 / 3) ** abs(k) * np.exp(-1j * om * k) for k in range(-200, 201))
        comprobar_num("Ej.08(j)", s8j, -12j * np.sin(om) / (5 - 3 * np.cos(om)) ** 2 - 4 / (5 - 3 * np.cos(om)), tol=1e-10)
    # Ej. 08(i) DSF N0=6
    a8i = dft([1, 1, 1, 1, 1, 0]) / 6
    comprobar_num("Ej.08(i) a(m)", a8i, [5 / 6 if m == 0 else -np.exp(1j * m * np.pi / 3) / 6 for m in range(6)], tol=1e-12)

    # Ej. 10.9 (Opp 5.4, Hsu 6.67)
    for k in (-3, -2, -1, 0, 1, 2, 3):
        x9b = _idtft_num(lambda u: 2j if u > 0 else -2j, k)
        comprobar_num(f"Ej.09(b) n={k}", x9b, 0.0 if k % 2 == 0 else -4 / (np.pi * k), tol=1e-7)
        x9d = _idtft_num(lambda u: 1j * u, k)
        comprobar_num(f"Ej.09(d) n={k}", x9d, 0.0 if k == 0 else ((-1) ** k) / k, tol=1e-7)

    # Ej. 10.10 (Opp 5.5)
    for k in (-2, 0, 1, 2, 3):
        x10 = _idtft_num(lambda u: np.exp(-1.5j * u) if abs(u) < np.pi / 4 else 0.0, k)
        comprobar_num(f"Ej.10 n={k}", x10, np.sin(np.pi / 4 * (k - 1.5)) / (np.pi * (k - 1.5)), tol=1e-7)

    # Ej. 10.12 (Opp 5.22)
    for k in (-1, 0, 1, 2, 3):
        x12a = _idtft_num(lambda u: 1.0 if np.pi / 4 <= abs(u) <= 3 * np.pi / 4 else 0.0, k)
        esp12a = (0.75 * _sinc_np(0.75 * np.pi * k) - 0.25 * _sinc_np(0.25 * np.pi * k))
        comprobar_num(f"Ej.12(a) n={k}", x12a, esp12a, tol=1e-7)
        x12c = _idtft_num(lambda u: np.exp(-0.5j * u), k)
        comprobar_num(f"Ej.12(c) n={k}", x12c, ((-1) ** (k - 1)) / (np.pi * (k - 0.5)), tol=1e-7)
    comprobar("Ej.12(g) fracciones simples",
              sp.simplify((1 - w / 3) / (1 - w / 4 - w ** 2 / 8) - (sp.Rational(2, 9) / (1 - w / 2) + sp.Rational(7, 9) / (1 + w / 4))), 0)


def test_bloque2():
    """Bloque II: Ej. 10.14 a 10.26."""
    # Ej. 10.17 (Opp 5.9): x(n) = delta(n) + delta(n+1) - delta(n+2)
    x17 = {-2: -1, -1: 1, 0: 1}
    for om in (0.3, 1.4, -2.1):
        X17 = _dtft_num(x17, om)
        comprobar_num(f"Ej.17 Im(X) Om={om}", X17.imag, np.sin(om) - np.sin(2 * om), tol=1e-12)
    comprobar_num("Ej.17 energía Parseval = 3", sum(v ** 2 for v in x17.values()), 3.0)

    # Ej. 10.18 (Opp 5.10): sum n (1/2)^n = 2
    comprobar("Ej.18 sum n (1/2)^n = 2", sp.summation(n * sp.Rational(1, 2) ** n, (n, 0, sp.oo)), 2)

    # Ej. 10.20 (Opp 5.23)
    x20 = {-3: -1, -1: 1, 0: 2, 1: 1, 3: 1, 4: 2, 5: 1, 7: -1}
    comprobar_num("Ej.20(a) X(0)=6", _dtft_num(x20, 0.0), 6.0)
    comprobar_num("Ej.20(d) X(pi)=2", _dtft_num(x20, np.pi), 2.0)
    comprobar_num("Ej.20(f)(i) int |X|^2 = 28pi",
                  integrate.quad(lambda u: abs(_dtft_num(x20, u)) ** 2, -np.pi, np.pi)[0], 28 * np.pi, tol=1e-7)
    dX20 = lambda u: sum((-1j * k) * v * np.exp(-1j * u * k) for k, v in x20.items())
    comprobar_num("Ej.20(f)(ii) int |X'|^2 = 316pi",
                  integrate.quad(lambda u: abs(dX20(u)) ** 2, -np.pi, np.pi)[0], 316 * np.pi, tol=1e-7)

    # Ej. 10.22 (Opp 5.25)
    x22 = {-3: 1, -1: -1, 0: 2, 1: 3, 2: -2, 5: -1}
    y22 = {-6: -0.5, -5: -0.5j, -4: 0.5, -3: -1 - 0.5j, -2: 1 - 1j, -1: 2 + 2j,
           0: 1, 1: -1 - 2j, 2: 0.5 + 1j, 3: 0.5j, 4: -0.5, 5: 0.5j}
    for om in (0.4, 1.9, -1.2):
        X22 = _dtft_num(x22, om)
        Y22_esp = X22.imag + X22.real * np.exp(1j * om)
        comprobar_num(f"Ej.22 Y(Om) Om={om}", _dtft_num(y22, om), Y22_esp, tol=1e-12)

    # Ej. 10.24(b) (Opp 5.18): DSF de 1/(5-4cos(2pi t)) = (1/3)(1/2)^{|m|}
    for mval in (0, 1, 2, -3):
        cm = integrate.quad(lambda t: np.cos(2 * np.pi * mval * t) / (5 - 4 * np.cos(2 * np.pi * t)), 0, 1)[0]
        comprobar_num(f"Ej.24(b) c({mval})=(1/3)(1/2)^|m|", cm, (1 / 3) * 0.5 ** abs(mval), tol=1e-10)


def test_bloque3():
    """Bloque III: Ej. 10.27 a 10.32 (incluye Examen Junio 2024, Ej. 4)."""
    # Ej. 10.27(b) (Opp 5.15): Y(pi) = (2 Om_c - pi)/pi = 1/2 -> Om_c = 3pi/4
    omc = 3 * np.pi / 4
    G = lambda u: 1.0 if abs(((u + np.pi) % (2 * np.pi)) - np.pi) < omc else 0.0
    Ypi = integrate.quad(lambda th: G(th) * G(np.pi - th), -np.pi, np.pi, limit=400, points=[-omc, omc, np.pi - omc, -np.pi + omc])[0] / (2 * np.pi)
    comprobar_num("Ej.27(b) Y(pi)=1/2 con Om_c=3pi/4", Ypi, 0.5, tol=1e-6)

    # Ej. 10.30(a)(iii) y (b)(ii) (Opp 5.30)
    R1 = lambda u: 1.0 if abs(((u + np.pi) % (2 * np.pi)) - np.pi) < np.pi / 6 else 0.0
    R2 = lambda u: 1.0 if abs(((u + np.pi) % (2 * np.pi)) - np.pi) < np.pi / 3 else 0.0
    H3_pi8 = integrate.quad(lambda th: R1(th) * R2(np.pi / 8 - th), -np.pi, np.pi, limit=400)[0] / (2 * np.pi)
    H3_pi4 = integrate.quad(lambda th: R1(th) * R2(np.pi / 4 - th), -np.pi, np.pi, limit=400)[0] / (2 * np.pi)
    comprobar_num("Ej.30(a)(iii) H3(pi/8)=1/6", H3_pi8, 1 / 6, tol=1e-5)
    comprobar_num("Ej.30(a)(iii) H3(pi/4)=1/8", H3_pi4, 1 / 8, tol=1e-5)
    a30 = dft([1, 1, 1, 0, 0, 0, 1, 1]) / 8
    comprobar_num("Ej.30(b)(ii) a(0)=5/8, a(1)=(1+sqrt2)/8", [a30[0], a30[1]], [5 / 8, (1 + np.sqrt(2)) / 8], tol=1e-12)

    # Ej. 10.32: EXAMEN JUNIO 2024, EJ. 4
    H1 = lambda u: (2 / np.pi) * abs(u) if abs(u) <= np.pi / 2 else 1.0
    H2 = lambda u: 1.0 if abs(u) <= np.pi / 2 else 2.0 - (2 / np.pi) * abs(u)
    H3 = lambda u: 1.0 if abs(u) < np.pi / 2 else -1.0
    H4 = lambda u: 0.0 if abs(u) < np.pi / 2 else 1.0
    Heq = lambda u: H1(u) * H3(u) + (H1(u) + H2(u)) * H4(u)
    Heq_tri = lambda u: (2 / np.pi) * abs(u) if abs(u) <= np.pi / 2 else 2.0 - (2 / np.pi) * abs(u)
    for u in (-2.9, -2.1, -1.57, -0.7, 0.0, 0.8, 1.57, 2.3, 3.0):
        comprobar_num(f"Jun24-4(b) Heq(Om={u:.2f}) = dos triángulos", Heq(u), Heq_tri(u), tol=1e-12)
    # h4(n) = delta(n) - (1/2) sinc(pi n/2) <-> H4(Om)
    for k in range(-5, 6):
        h4_num = _idtft_num(H4, k)
        h4_tex = (1.0 if k == 0 else 0.0) - 0.5 * _sinc_np(np.pi * k / 2)
        comprobar_num(f"Jun24-4(a) h4({k}) <-> H4", h4_num, h4_tex, tol=1e-6)
    # heq(n) = (1/2) sinc^2(pi n/4) cos(pi n/2) <-> Heq(Om)
    for k in range(-6, 7):
        heq_num = _idtft_num(Heq, k)
        heq_tex = 0.5 * (_sinc_np(np.pi * k / 4) ** 2) * np.cos(np.pi * k / 2)
        comprobar_num(f"Jun24-4(c) heq({k})", heq_num, heq_tex, tol=1e-7)
    comprobar_num("Jun24-4(c) heq(2) = -2/pi^2", 0.5 * (_sinc_np(np.pi / 2) ** 2) * np.cos(np.pi), -2 / np.pi ** 2, tol=1e-12)


def test_bloque4():
    """Bloque IV: Ej. 10.33 a 10.41 (incluye Examen Mayo 2024 Datos, Ej. 3)."""
    # Ej. 10.33
    comprobar("Ej.33(a) Opp 5.19", sp.simplify(1 / (1 - w / 6 - w ** 2 / 6) - (sp.Rational(3, 5) / (1 - w / 2) + sp.Rational(2, 5) / (1 + w / 3))), 0)
    comprobar("Ej.33(b) Opp 5.13", sp.simplify((-12 + 5 * w) / (12 - 7 * w + w ** 2) - (1 / (1 - w / 3) - 2 / (1 - w / 4))), 0)

    # Ej. 10.34 (Opp 5.14, 5.20)
    H34 = sp.Rational(16, 17) - sp.Rational(1, 17) * w ** 2
    comprobar("Ej.34(a) H(pi/2)=1", H34.subs(w, -j), 1)
    comprobar("Ej.34(a) H*X = 16/17 + (4/17)w", sp.simplify(H34 / (1 - w / 4) - (sp.Rational(16, 17) + sp.Rational(4, 17) * w)), 0)

    # Ej. 10.35 (Opp 5.29)
    comprobar("Ej.35(a)(i)", sp.simplify(1 / ((1 - w / 2) * (1 - 3 * w / 4)) - (-2 / (1 - w / 2) + 3 / (1 - 3 * w / 4))), 0)
    comprobar("Ej.35(a)(ii)", sp.simplify(1 / ((1 - w / 2) * (1 - w / 4) ** 2) - (4 / (1 - w / 2) - 2 / (1 - w / 4) - 1 / (1 - w / 4) ** 2)), 0)
    comprobar("Ej.35(b)(i)", sp.simplify(1 / ((1 + w ** 2 / 4) * (1 - w / 2)) - (sp.Rational(1, 2) / (1 - w / 2) + (sp.Rational(1, 2) + w / 4) / (1 + w ** 2 / 4))), 0)

    # Ej. 10.36 (Opp 5.33, 5.34)
    comprobar("Ej.36(a)(iv)", sp.simplify((1 - w / 4) / (1 + w / 2) ** 2 - (-sp.Rational(1, 2) / (1 + w / 2) + sp.Rational(3, 2) / (1 + w / 2) ** 2)), 0)
    comprobar("Ej.36(a)(v)", sp.simplify(1 / ((1 - w / 4) * (1 + w / 2) ** 2) - (sp.Rational(1, 9) / (1 - w / 4) + sp.Rational(2, 9) / (1 + w / 2) + sp.Rational(2, 3) / (1 + w / 2) ** 2)), 0)
    comprobar("Ej.36(b) suma de cubos", sp.expand((1 + w / 2) * (1 - w / 2 + w ** 2 / 4)), 1 + w ** 3 / 8)

    # Ej. 10.37(a) (Opp 5.31)
    for k in (-3, -2, -1, 0, 1, 2, 3):
        h37 = _idtft_num(lambda u: abs(u), k)
        esp37 = np.pi / 2 if k == 0 else (0.0 if k % 2 == 0 else -2 / (np.pi * k ** 2))
        comprobar_num(f"Ej.37(a) h({k})", h37, esp37, tol=1e-7)

    # Ej. 10.38 (Opp 5.36)
    comprobar("Ej.38(b)(iv)", sp.simplify((1 + sp.Rational(5, 4) * w - w ** 2 / 8) / (1 - w / 4 - w ** 2 / 8) - (1 + 2 / (1 - w / 2) - 2 / (1 + w / 4))), 0)
    comprobar("Ej.38(c) inverso con retardo", sp.simplify((1 + w + w ** 2 / 4) / (1 - w / 2) - (-3 - w / 2 + 4 / (1 - w / 2))), 0)

    # Ej. 10.39(a) (Opp 5.48)
    A_y = sp.expand(2 * (1 - w) * (1 + w / 4) - (1 + w / 2) * (1 - sp.Rational(5, 4) * w))
    B_x = sp.expand(sp.Rational(4, 3) * (1 - w) + sp.Rational(5, 3) * (1 + w / 2))
    comprobar("Ej.39(a) ec. única", sp.simplify(B_x / A_y - (3 - w / 2) / (1 - sp.Rational(3, 4) * w + w ** 2 / 8)), 0)
    comprobar("Ej.39(a) fracciones simples", sp.simplify((3 - w / 2) / ((1 - w / 2) * (1 - w / 4)) - (4 / (1 - w / 2) - 1 / (1 - w / 4))), 0)

    # Ej. 10.41: EXAMEN MAYO 2024 (DATOS), EJ. 3 (doble vía)
    # h(n) = 3^{2-n} u(n), x(n) = 2^{-n} u(n+2)
    h_ex = lambda k: 3.0 ** (2 - k) if k >= 0 else 0.0
    x_ex = lambda k: 2.0 ** (-k) if k >= -2 else 0.0
    y_tex = lambda k: (27 * 2.0 ** (-k) - 8 * 3.0 ** (-k)) if k >= -2 else 0.0
    for k in range(-4, 10):
        y_conv = sum(h_ex(m) * x_ex(k - m) for m in range(0, max(0, k + 3)))
        comprobar_num(f"May24D-3(a) conv. real n={k}", y_conv, y_tex(k), tol=1e-11)
    # Vía espectral: Y(w) = 36 w^{-2} / ((1 - w/2)(1 - w/3)) = w^{-2} [108/(1-w/2) - 72/(1-w/3)]
    comprobar("May24D-3(b) fracciones simples",
              sp.simplify(36 / ((1 - w / 2) * (1 - w / 3)) - (108 / (1 - w / 2) - 72 / (1 - w / 3))), 0)
    for k in (-2, -1, 0, 1, 4):
        y_spec = 108 * 0.5 ** (k + 2) - 72 * (1 / 3) ** (k + 2)
        comprobar_num(f"May24D-3(b) vía espectral n={k}", y_spec, y_tex(k), tol=1e-11)


def test_bloque5_y_6():
    """Bloques V y VI: Ej. 10.42 a 10.50 (fase lineal, paso-todo, DFT, FFT)."""
    # Ej. 10.44: paso-todo
    av = 0.6
    for om in (0.0, 0.7, 1.9, np.pi):
        H_ap = (-av + np.exp(-1j * om)) / (1 - av * np.exp(-1j * om))
        comprobar_num(f"Ej.44(a) |H_ap|=1 Om={om:.2f}", abs(H_ap), 1.0, tol=1e-12)
    comprobar("Ej.44(c) fracciones simples",
              sp.simplify((sp.Rational(1, 2) + w) / ((1 + w / 2) * (1 - w / 2)) - (-sp.Rational(3, 4) / (1 + w / 2) + sp.Rational(5, 4) / (1 - w / 2))), 0)
    # Retardo de grupo numérico vs fórmula (1-a^2)/(1-2a cos + a^2)
    eps = 1e-6
    for om in (0.5, 1.8):
        ph = lambda u: np.angle((-av + np.exp(-1j * u)) / (1 - av * np.exp(-1j * u)))
        tg_num = -(ph(om + eps) - ph(om - eps)) / (2 * eps)
        comprobar_num(f"Ej.44(b) tau_g Om={om}", tg_num, (1 - av ** 2) / (1 - 2 * av * np.cos(om) + av ** 2), tol=1e-5)

    # Ej. 10.47 (Hsu 6.55): DFT de {0,1,2,3}
    X47 = dft([0, 1, 2, 3])
    comprobar_num("Ej.47 DFT{0,1,2,3}", X47, [6, -2 + 2j, -2, -2 - 2j], tol=1e-12)
    comprobar_num("Ej.47 IDFT", idft(X47), [0, 1, 2, 3], tol=1e-12)

    # Ej. 10.48(b) (Soliman 9.7): muestreo espectral de a^n u(n) en N=8
    av = 0.7
    X8 = [1 / (1 - av * np.exp(-1j * 2 * np.pi * m / 8)) for m in range(8)]
    x8_rec = idft(X8)
    comprobar_num("Ej.48(b) aliasing temporal a^n/(1-a^8)", x8_rec, [av ** k / (1 - av ** 8) for k in range(8)], tol=1e-11)

    # Ej. 10.49: convolución circular (N=4) y lineal vía DFT con zero padding (N=8)
    x1, x2 = [1, 2, 3, 4], [2, 1, 2, 1]
    yc = conv_circular(x1, x2)
    comprobar_num("Ej.49(a) conv. circular directa", yc, [14, 16, 14, 16], tol=1e-12)
    comprobar_num("Ej.49(a) conv. circular vía DFT4", idft(dft(x1) * dft(x2)), [14, 16, 14, 16], tol=1e-12)
    ylin = conv_vd(x1, x2)
    comprobar_num("Ej.49(b) conv. lineal directa", ylin, [2, 5, 10, 16, 12, 11, 4], tol=1e-12)
    x1p, x2p = x1 + [0, 0, 0, 0], x2 + [0, 0, 0, 0]
    comprobar_num("Ej.49(b) conv. lineal vía DFT8", idft(dft(x1p) * dft(x2p)), [2, 5, 10, 16, 12, 11, 4, 0], tol=1e-12)

    # Ej. 10.50: FFT radix-2 y resolución
    x8 = np.array([1.0, -2.0, 3.0, 0.5, -1.0, 2.5, 0.0, 4.0])
    G = dft(x8[0::2])
    H = dft(x8[1::2])
    W8 = np.exp(-1j * 2 * np.pi * np.arange(4) / 8)
    X_radix2 = np.concatenate([G + W8 * H, G - W8 * H])
    comprobar_num("Ej.50(a) FFT radix-2 N=8", X_radix2, dft(x8), tol=1e-12)
    comprobar("Ej.50(b) 1024^2 = 1048576", 1024 ** 2, 1048576)
    comprobar("Ej.50(b) (1024/2)*log2(1024) = 5120", 512 * 10, 5120)
    comprobar_num("Ej.50(c) df = 40000/4096", 40000 / 4096, 9.765625, tol=1e-6)
    comprobar_num("Ej.50(c) T0 = 4096/40000", 4096 / 40000, 0.1024, tol=1e-9)


if __name__ == "__main__":
    test_teoria_tema10()
    test_bloque1()
    test_bloque2()
    test_bloque3()
    test_bloque4()
    test_bloque5_y_6()
    raise SystemExit(resumen())
