"""Verificación simbólica y numérica del Tema 11: Muestreo, reconstrucción y procesado discreto.

Convención del curso (CLAUDE.md):
  F(xi) = int f(x) e^{-j xi x} dx
  f(x)  = (1/(2pi)) int F(xi) e^{j xi x} dxi
  sinc(u) = sin(u)/u (NO normalizada)
  Omega = Xs * xi,  X(Omega) = Fs(Omega / Xs)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import sympy as sp
from scipy import integrate
from sys_helpers import comprobar, comprobar_num, resumen, x, xi, j, sinc

pi = sp.pi
a, Xs, xis, xim = sp.symbols("a Xs xis xim", positive=True)


def _sinc_np(u):
    return np.sinc(np.asarray(u) / np.pi)


def _rect_np(v):
    return np.where(np.abs(v) < 0.5, 1.0, 0.0)


def test_teoria_tema11():
    """Teoría y ejemplo de la Diapositiva 24 (F(xi)=e^{-a|xi|})."""
    # Slide 24: Fs(xi) en [0, xis/2] = (1/Xs) * (e^{-a xi} + e^{-a(xis-xi)})/(1 - e^{-a xis})
    av, xsv = 0.7, 3.0
    for wv in (0.0, 0.5, 1.2, 1.5):
        s_dir = sum(np.exp(-av * abs(wv - k * xsv)) for k in range(-100, 101))
        s_cerr = (np.exp(-av * abs(wv)) + 2 * np.exp(-av * xsv) / (1 - np.exp(-av * xsv)) * np.cosh(av * wv))
        comprobar_num(f"Slide 24 Fs(xi={wv})", s_dir, s_cerr, tol=1e-12)

    # Slide 24: f_r(x) = f(x) + x sin(xis x / 2) / (pi (a^2 + x^2) sinh(a xis / 2))
    Fr = lambda w: (np.exp(-av * w) + np.exp(-av * (xsv - w))) / (1 - np.exp(-av * xsv))
    for xv in (0.0, 0.4, 1.3, 2 * np.pi / xsv, 4 * np.pi / xsv):
        fr_num = integrate.quad(lambda w: Fr(w) * np.cos(w * xv), 0, xsv / 2)[0] / np.pi
        fr_tex = av / (np.pi * (av ** 2 + xv ** 2)) + xv * np.sin(xsv * xv / 2) / (np.pi * (av ** 2 + xv ** 2) * np.sinh(av * xsv / 2))
        comprobar_num(f"Slide 24 fr(x={xv:.3f})", fr_num, fr_tex, tol=1e-10)
    # En nodos x = k Xs, fr(k Xs) = f(k Xs) exactamente
    for k in (1, 2, -3):
        xk = k * (2 * np.pi / xsv)
        err_node = xk * np.sin(xsv * xk / 2) / (np.pi * (av ** 2 + xk ** 2) * np.sinh(av * xsv / 2))
        comprobar_num(f"Slide 24 nodo k={k}: fr(kXs)=f(kXs)", err_node, 0.0, tol=1e-12)

    # Energía Ec = Xs Ed (Parseval sin aliasing) para f(x) = sinc(2x) (xim = 2, Xs = 1 < pi/2)
    Xsv = 1.0
    Ec = integrate.quad(lambda t: _sinc_np(2 * t) ** 2, -200, 200, limit=500)[0]
    Ed = sum(_sinc_np(2 * k * Xsv) ** 2 for k in range(-2000, 2001))
    comprobar_num("Teoría Parseval Ec = Xs Ed (sinc(2x), Xs=1)", Ec, Xsv * Ed, tol=1e-3)


def test_bloques1_y_2():
    """Bloques I y II: Nyquist, aliasing, Whittaker-Shannon, ZOH/FOH."""
    # Ej. 11.4(c): muestreo crítico de cos(xi0 x + phi) en xi_s = 2 xi0 -> cos(phi) cos(xi0 x)
    phi = 0.7
    for k in range(-5, 6):
        comprobar_num(f"Ej.04(c) muestreo crítico k={k}", np.cos(np.pi * k + phi), np.cos(phi) * ((-1) ** k), tol=1e-12)

    # Ej. 11.8: ZOH, FOH y corrector
    H_zoh = sp.integrate(sp.exp(-j * xi * x), (x, 0, Xs))
    comprobar("Ej.08 ZOH TF", sp.simplify(H_zoh - Xs * sp.exp(-j * xi * Xs / 2) * sinc(xi * Xs / 2)), 0)
    H_foh = sp.integrate((1 - x / Xs) * sp.exp(-j * xi * x), (x, 0, Xs)) + sp.integrate((1 + x / Xs) * sp.exp(-j * xi * x), (x, -Xs, 0))
    comprobar("Ej.08 FOH TF", sp.simplify(H_foh - Xs * sinc(xi * Xs / 2) ** 2), 0)
    comprobar("Ej.08 H_corr = H_FOH / H_ZOH",
              sp.simplify((Xs * sinc(xi * Xs / 2) ** 2) / (Xs * sp.exp(-j * xi * Xs / 2) * sinc(xi * Xs / 2))
                          - sp.exp(j * xi * Xs / 2) * sinc(xi * Xs / 2)), 0)

    # Ej. 11.9(a): interpolador derivador g(x) = d/dx sinc(pi x / Xs)
    g_sym = sp.diff(sinc(pi * x / Xs), x)
    g_tex = ((pi * x / Xs) * sp.cos(pi * x / Xs) - sp.sin(pi * x / Xs)) / ((pi / Xs) * x ** 2)
    comprobar("Ej.09(a) interpolador derivador g(x)", sp.simplify(g_sym - g_tex), 0)


def test_bloque3_examenes():
    """Bloque III: exámenes Enero 2023 Ej.1, Enero 2024 C3, Mayo 2024 Ej.3 / Mayo 2025 Ej.1."""
    # --- Examen Enero 2023, Ej. 1: reconstructor producto de sincs ---
    # H1 = Xs rect(xi/(2pi)), H2 = A rect(xi/(12pi)) -> H = (1/2pi)(H1*H2): trapecio meseta 5pi, soporte 7pi, altura A Xs
    H1 = lambda w: _rect_np(w / (2 * np.pi))
    H2 = lambda w: _rect_np(w / (12 * np.pi))
    for wv, esp in [(0.0, 1.0), (4.5 * np.pi, 1.0), (5.0 * np.pi, 1.0), (6.0 * np.pi, 0.5), (7.0 * np.pi, 0.0), (8.0 * np.pi, 0.0)]:
        H_num = integrate.quad(lambda u: H1(u) * H2(wv - u), -8 * np.pi, 8 * np.pi, limit=400,
                               points=[-np.pi, np.pi, wv - 6 * np.pi, wv + 6 * np.pi])[0] / (2 * np.pi)
        comprobar_num(f"Ene23-1 H(xi={wv / np.pi:.1f}pi) / (A Xs)", H_num, esp, tol=1e-6)

    # --- Examen Enero 2024, Cuestión 3: deltas alternantes + pasabanda ---
    # c(m) = (1/(2Xs))(1 - (-1)^m) = 0 (par), 1/Xs (impar)
    for m in range(-4, 5):
        cm = (1 - (-1) ** m) / 2.0
        comprobar_num(f"Ene24-C3 c({m})*Xs", cm, 0.0 if m % 2 == 0 else 1.0, tol=1e-12)
    # h(x) = 2 sinc(pi x) cos(xi_s x) <-> rect((xi-xi_s)/(2pi)) + rect((xi+xi_s)/(2pi))
    xsv = 10.0 * np.pi
    for wv, esp in [(0.0, 0.0), (9.5 * np.pi, 1.0), (10.5 * np.pi, 1.0), (12.0 * np.pi, 0.0), (-10.0 * np.pi, 1.0)]:
        # producto-a-suma para cuadratura exacta
        val = (1 / np.pi) * (integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=np.pi + (wv - xsv))[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=np.pi - (wv - xsv))[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=np.pi + (wv + xsv))[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=np.pi - (wv + xsv))[0])
        comprobar_num(f"Ene24-C3 H(xi={wv / np.pi:.1f}pi)", val, esp, tol=1e-6)

    # --- Examen Mayo 2024, Ej. 3 & Mayo 2025, Ej. 1: onda cuadrada bipolar ---
    # Caso (i): Delta = 2 X0 / 3 (X0 = 1)
    p1 = lambda t: 1.0 if abs(t) < 1 / 3 else -1.0
    for m in range(-4, 5):
        cm_num = integrate.quad(lambda t: p1(t) * np.cos(2 * np.pi * m * t), -0.5, 0.5, points=[-1 / 3, 1 / 3])[0]
        cm_tex = (1 / 3) if m == 0 else (2 / (np.pi * m)) * np.sin(2 * np.pi * m / 3)
        comprobar_num(f"May24/25 Delta=2X0/3 c({m})", cm_num, cm_tex, tol=1e-10)
    # Caso (ii): Delta = X0 / 2 (X0 = 1)
    p2 = lambda t: 1.0 if abs(t) < 0.25 else -1.0
    for m in range(-4, 5):
        cm_num = integrate.quad(lambda t: p2(t) * np.cos(2 * np.pi * m * t), -0.5, 0.5, points=[-0.25, 0.25])[0]
        cm_tex = 0.0 if m % 2 == 0 else 2 * ((-1) ** ((m - 1) // 2)) / (np.pi * m)
        comprobar_num(f"May24/25 Delta=X0/2 c({m})", cm_num, cm_tex, tol=1e-10)


def test_bloque4_examenes():
    """Bloque IV: C/D-Hd-D/C y exámenes Mayo 2023 Datos, Junio 2023, Junio 2024 Datos, Mayo 2025 Datos."""
    # Ej. 11.15(b): derivador con retardo Xs/2 -> hd(n) = (-1)^n / (pi Xs (n - 1/2)^2)
    for k in (-3, -1, 0, 1, 2, 4):
        hd_num = integrate.quad(lambda u: (1j * u * np.exp(1j * u * (k - 0.5))).real, -np.pi, np.pi)[0] / (2 * np.pi)
        hd_tex = ((-1) ** k) / (np.pi * (k - 0.5) ** 2)
        comprobar_num(f"Ej.15(b) derivador retardo Xs/2 n={k}", hd_num, hd_tex, tol=1e-10)

    # Ej. 11.17(b): integración exacta por suma con xis > xim (f(x) = sinc(x)^2 -> xim = 2, integral exacta = pi; probamos xis = 2.5 < 2*xim = 4!)
    Xsv = 2 * np.pi / 2.5  # xis = 2.5 > 2 = xim, pero < 4 = 2 xim
    I_sum = Xsv * sum(_sinc_np(k * Xsv) ** 2 for k in range(-2000, 2001))
    comprobar_num("Ej.17(b) integral exacta (=pi) con xis=2.5 > xim=2", I_sum, np.pi, tol=1e-3)

    # --- Examen Junio 2023, Ej. 1: derivador discreto hd(n) = (-1)^n / (Xs n) ---
    for k in (-3, -1, 0, 1, 2, 3):
        hd_num = integrate.quad(lambda u: (1j * u * np.exp(1j * u * k)).real, -np.pi, np.pi)[0] / (2 * np.pi)
        hd_tex = 0.0 if k == 0 else ((-1) ** k) / k
        comprobar_num(f"Jun23-1 hd({k})*Xs", hd_num, hd_tex, tol=1e-10)

    # --- Examen Junio 2024 (Datos), Ej. 1: sin(xi0 x) a través de C/D -> rect(Om/pi) -> D/C ---
    # Probamos directamente mediante muestreo + filtrado ideal en VD + Whittaker-Shannon en 3 regímenes (Xs = 1, xis = 2pi)
    ns = np.arange(-400, 401)
    hd_lpf = 0.5 * _sinc_np(0.5 * np.pi * ns)
    for xi0, esp_fn, tag in [
        (0.3 * np.pi, lambda t: np.sin(0.3 * np.pi * t), "banda paso"),
        (1.0 * np.pi, lambda t: 0.0, "banda rechazo"),
        (1.7 * np.pi, lambda t: -np.sin(0.3 * np.pi * t), "aliasing con signo -"),
    ]:
        xn = np.sin(xi0 * ns)
        # salida en el centro (convolución en rango seguro)
        yn = np.convolve(xn, hd_lpf, mode="same")
        tv = 0.37
        # reconstrucción Whittaker-Shannon usando muestras centrales [-150, 150]
        sel = np.abs(ns) <= 150
        g_num = np.sum(yn[sel] * _sinc_np(np.pi * (tv - ns[sel])))
        comprobar_num(f"Jun24D-1(c) {tag} (xi0={xi0 / np.pi:.1f}pi)", g_num, esp_fn(tv), tol=2e-2)

    # --- Examen Mayo 2025 (Datos), T3: pasabanda h(x) = (2Xs/pi) sinc(x) cos(3x) <-> Xs en 2<|xi|<4 ---
    for wv, esp in [(0.0, 0.0), (1.5, 0.0), (2.5, 1.0), (3.5, 1.0), (4.5, 0.0), (-3.0, 1.0)]:
        val = (1 / np.pi) * (integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=1 + (wv - 3))[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=1 - (wv - 3))[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=1 + (wv + 3))[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0, 0, np.inf, weight="sin", wvar=1 - (wv + 3))[0])
        comprobar_num(f"May25D-T3 H(xi={wv})/Xs", val, esp, tol=1e-6)


if __name__ == "__main__":
    test_teoria_tema11()
    test_bloques1_y_2()
    test_bloque3_examenes()
    test_bloque4_examenes()
    raise SystemExit(resumen())
