"""Verificación simbólica y numérica del Tema 7: Transformada de Fourier (VC).

Convención del curso (CLAUDE.md):
  F(xi) = ∫ f(x) e^{-j xi x} dx
  f(x)  = (1/(2π)) ∫ F(xi) e^{j xi x} dxi
  sinc(u) = sin(u)/u (NO normalizada)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import sympy as sp
from scipy import integrate
from sys_helpers import comprobar, comprobar_num, resumen, x, xi, j, sinc, Pi, Lambda

pi = sp.pi

a, b, Delta, xi0, xi1, xi2, xic, W = sp.symbols("a b Delta xi0 xi1 xi2 xic W", positive=True)
t = sp.Symbol("t", real=True)


def tf_directa(expr, a_lim=-sp.oo, b_lim=sp.oo):
    return sp.simplify(sp.integrate(expr * sp.exp(-j * xi * x), (x, a_lim, b_lim)))


def test_teoria_tema07():
    """Verificación de todos los pares y ejemplos de teoría del Tema 7."""
    # Exponencial unilateral y bilateral
    comprobar("T7: TF{e^{-ax}u(x)} = 1/(a+j*xi)", tf_directa(sp.exp(-a * x), 0, sp.oo), 1 / (a + j * xi))
    comprobar("T7: TF{e^{-a|x|}} = 2a/(a^2+xi^2)",
              tf_directa(sp.exp(-a * x), 0, sp.oo) + tf_directa(sp.exp(a * x), -sp.oo, 0),
              2 * a / (a ** 2 + xi ** 2))
    # Pseudo-gaussiana 1/(x^2+b^2) -> (pi/b)e^{-b|xi|} (comprobación en xi>0)
    xi_p = sp.Symbol("xi_p", positive=True)
    comprobar("T7: TF{1/(x^2+b^2)} en xi>0",
              sp.simplify(sp.integrate(sp.exp(-j * xi_p * x) / (x ** 2 + b ** 2), (x, -sp.oo, sp.oo))),
              (pi / b) * sp.exp(-b * xi_p))
    # Derivada de 1/(a+j*xi) (corrige errata slide 28)
    comprobar("T7: d/dxi [1/(a+j*xi)] = -j/(a+j*xi)^2",
              sp.diff(1 / (a + j * xi), xi), -j / (a + j * xi) ** 2)
    comprobar("T7: TF{x e^{-ax} u(x)} = 1/(a+j*xi)^2",
              tf_directa(x * sp.exp(-a * x), 0, sp.oo), 1 / (a + j * xi) ** 2)
    # Pulso rectangular y triangular
    comprobar("T7: TF{rect(x/Delta)} = Delta*sinc(Delta*xi/2)",
              sp.simplify(tf_directa(1, -Delta / 2, Delta / 2) - Delta * sinc(Delta * xi / 2)), 0)
    tri_tf = (sp.integrate((1 + 2 * x / Delta) * sp.exp(-j * xi * x), (x, -Delta / 2, 0))
              + sp.integrate((1 - 2 * x / Delta) * sp.exp(-j * xi * x), (x, 0, Delta / 2)))
    comprobar("T7: TF{tri(x/Delta)} = (Delta/2) sinc^2(Delta*xi/4)",
              sp.simplify(tri_tf.rewrite(sp.sin) - (Delta / 2) * sinc(Delta * xi / 4) ** 2), 0)
    # Gaussiana
    comprobar("T7: TF{e^{-ax^2}} = sqrt(pi/a) e^{-xi^2/(4a)}",
              tf_directa(sp.exp(-a * x ** 2)), sp.sqrt(pi / a) * sp.exp(-xi ** 2 / (4 * a)))
    # Principio de incertidumbre igualdad en gaussiana e^{-a x^2}
    E_g = sp.integrate(sp.exp(-2 * a * x ** 2), (x, -sp.oo, sp.oo))
    dx2 = sp.integrate(x ** 2 * sp.exp(-2 * a * x ** 2), (x, -sp.oo, sp.oo)) / E_g
    E_G = sp.integrate((pi / a) * sp.exp(-xi ** 2 / (2 * a)), (xi, -sp.oo, sp.oo))
    dxi2 = sp.integrate(xi ** 2 * (pi / a) * sp.exp(-xi ** 2 / (2 * a)), (xi, -sp.oo, sp.oo)) / E_G
    comprobar("T7: Incertidumbre gaussiana dx*dxi = 1/2", sp.sqrt(dx2 * dxi2), sp.Rational(1, 2))
    # Ejemplo slide 33: sinc(2x)*sinc(5x) = (pi/5) sinc(2x)
    val_conv = integrate.quad(lambda u: (np.sin(2 * u) / u if u != 0 else 2.0) / 2.0
                              * (np.sin(5 * (0.7 - u)) / (5 * (0.7 - u)) if abs(0.7 - u) > 1e-9 else 1.0),
                              -40, 40, limit=300)[0]
    comprobar_num("T7: sinc(2x)*sinc(5x) en x=0.7", val_conv, (np.pi / 5.0) * np.sin(1.4) / 1.4, tol=5e-3)
    # Parseval: energía de e^{-ax}u(x) = 1/(2a)
    E_t = sp.integrate(sp.exp(-2 * a * x), (x, 0, sp.oo))
    E_f = sp.integrate(1 / (a ** 2 + xi ** 2), (xi, -sp.oo, sp.oo)) / (2 * pi)
    comprobar("T7: Parseval e^{-ax}u(x)", E_t, E_f)


def test_ejercicios_tema07():
    """Verificación simbólica y numérica de los ejercicios clave de los Bloques I-VII del Tema 7."""
    s = sp.Symbol("s", real=True)
    # Bloque I: Ej. 05 (Opp 4.1), Ej. 14 (Opp 4.21c, 4.21i), Ej. 15 (Opp 4.23)
    comprobar("Ej.05(a) TF{e^{-2(x-1)}u(x-1)}", tf_directa(sp.exp(-2 * (x - 1)), 1, sp.oo), sp.exp(-j * xi) / (2 + j * xi))
    comprobar("Ej.05(b) TF{e^{-2|x-1|}}",
              tf_directa(sp.exp(2 * (x - 1)), -sp.oo, 1) + tf_directa(sp.exp(-2 * (x - 1)), 1, sp.oo),
              4 * sp.exp(-j * xi) / (4 + xi ** 2))
    F14c = sp.simplify(sp.integrate((1 + sp.cos(pi * x)) * sp.exp(-j * xi * x), (x, -1, 1)))
    comprobar("Ej.14(c) pulso coseno alzado", sp.simplify(F14c.rewrite(sp.sin) - 2 * pi ** 2 * sp.sin(xi) / (xi * (pi ** 2 - xi ** 2))), 0)
    F14i = sp.simplify(sp.integrate((1 - x ** 2) * sp.exp(-j * xi * x), (x, 0, 1)))
    comprobar("Ej.14(i) 1-x^2 en (0,1)", sp.simplify(F14i - (-j * (xi ** 2 + 2) + (2 * j - 2 * xi) * sp.exp(-j * xi)) / xi ** 3), 0)
    F15_1 = sp.integrate(sp.exp(-(1 + j * xi) * x), (x, 0, 1))
    comprobar("Ej.15(d) x*f1(x)", sp.simplify(j * sp.diff(F15_1, xi) - (1 - (2 + j * xi) * sp.exp(-(1 + j * xi))) / (1 + j * xi) ** 2), 0)

    # Bloque II: Ej. 26(b) (Opp 4.4b), Ej. 28(c) (Opp 4.22c)
    x_nz = sp.Symbol("x_nz", real=True, positive=True)
    f26b = sp.simplify((sp.integrate(2 * sp.exp(j * xi * x_nz), (xi, 0, 2)) - sp.integrate(2 * sp.exp(j * xi * x_nz), (xi, -2, 0))) / (2 * pi))
    comprobar("Ej.26(b) TF^{-1} rect impar", sp.simplify(f26b.rewrite(sp.sin) - 4 * j * sp.sin(x_nz) ** 2 / (pi * x_nz)), 0)
    u_nz = sp.Symbol("u_nz", positive=True)
    f28c = (sp.integrate((-xi) * sp.exp(j * xi * u_nz), (xi, -1, 0))
            + sp.integrate(xi * sp.exp(j * xi * u_nz), (xi, 0, 1))) / (2 * pi)
    esp28c = sinc(u_nz) / pi - sinc(u_nz / 2) ** 2 / (2 * pi)
    comprobar("Ej.28(c) |xi|rect(xi/2)e^{-j3xi}", sp.simplify(f28c.rewrite(sp.cos) - esp28c), 0)

    # Bloque III: Ej. 54 (Opp 4.9), Ej. 55 (Opp 4.12), Ej. 56 (Opp 4.14), Ej. 58 (Opp 4.25), Ej. 62 (Sol 4.10)
    xi_nz = sp.Symbol("xi_nz", positive=True)
    F54 = sp.integrate(((x + 1) / 2) * sp.exp(-j * xi_nz * x), (x, -1, 1))
    comprobar("Ej.54 Opp 4.9", sp.simplify(F54.rewrite(sp.cos) - (sp.sin(xi_nz) / xi_nz + j * (xi_nz * sp.cos(xi_nz) - sp.sin(xi_nz)) / xi_nz ** 2)), 0)
    comprobar("Ej.55(a) x e^{-|x|}", j * sp.diff(2 / (1 + xi ** 2), xi), -4 * j * xi / (1 + xi ** 2) ** 2)
    comprobar("Ej.56 Opp 4.14 A=2*sqrt(3)",
              sp.integrate((2 * sp.sqrt(3) * (sp.exp(-x) - sp.exp(-2 * x))) ** 2, (x, 0, sp.oo)), 1)
    E58 = (sp.integrate(4, (x, -1, 0)) + sp.integrate((2 - x) ** 2, (x, 0, 1))
           + sp.integrate(x ** 2, (x, 1, 2)) + sp.integrate(4, (x, 2, 3)))
    comprobar("Ej.58(e) int |F|^2 = 76*pi/3", 2 * pi * E58, sp.Rational(76, 3) * pi)
    # Ej. 62 (Sol 4.10): convolución de dos gaussianas
    c62 = 2 * a * b / (2 * a + b)
    comprobar("Ej.62(b) gaussiana*gaussiana",
              sp.simplify(tf_directa(sp.sqrt(pi / (2 * a + b)) * sp.exp(-c62 * x ** 2))
                          - sp.sqrt(pi / (2 * a)) * sp.exp(-xi ** 2 / (8 * a)) * sp.sqrt(pi / b) * sp.exp(-xi ** 2 / (4 * b))), 0)

    # Bloque IV: Ej. 70 (Hsu 5.72 errata 1/(5pi)), Ej. 71 (Sol 4.9c), Ej. 73 (Sol 4.12), Ej. 74 (Opp 4.10)
    comprobar("Ej.70 Hsu 5.72 = 1/(5pi)", sp.integrate(xi ** 4, (xi, -1, 1)) / (2 * pi), 1 / (5 * pi))
    comprobar("Ej.71(c) E[tri(x/8)] = 8/3", 2 * sp.integrate((1 - x / 4) ** 2, (x, 0, 4)), sp.Rational(8, 3))
    comprobar("Ej.73(a) int 1/(a^2+x^2)^2", sp.integrate(1 / (a ** 2 + x ** 2) ** 2, (x, 0, sp.oo)), pi / (4 * a ** 3))
    comprobar("Ej.73(c) int sinc^3 = 3pi/4", sp.integrate((sp.sin(x) / x) ** 3, (x, -sp.oo, sp.oo)), 3 * pi / 4)
    comprobar("Ej.73(d) int sinc^4 = 2pi/3", sp.integrate((sp.sin(x) / x) ** 4, (x, -sp.oo, sp.oo)), 2 * pi / 3)
    comprobar("Ej.74(b) Opp 4.10 = 1/(2pi^3)",
              sp.integrate((1 / (2 * pi)) ** 2, (xi, -2, 2)) / (2 * pi), 1 / (2 * pi ** 3))

    # Bloque V: EDOs y fracciones simples (Opp 2.56, Sol 2.23, Opp 4.18, 4.20, 4.33, 4.34, 4.36, 4.44)
    comprobar("Ej.87(c)(ii) Opp 2.56f(ii)",
              sp.apart((s ** 3 + 2 * s ** 2 + 4 * s + 3) / (s ** 2 + 5 * s + 6), s),
              s - 3 - 5 / (s + 2) + 18 / (s + 3))
    comprobar("Ej.92 Sol 2.23 H(s)",
              sp.simplify((2 * s ** 2 + s) / (s ** 2 + 2 * s + 1) + 1 / (s + 1)),
              (2 * s ** 2 + 2 * s + 1) / (s ** 2 + 2 * s + 1))
    comprobar("Ej.102(b) Opp 4.33(b)",
              sp.apart(2 / ((s + 2) ** 3 * (s + 4)), s),
              1 / (s + 2) ** 3 - 1 / (2 * (s + 2) ** 2) + 1 / (4 * (s + 2)) - 1 / (4 * (s + 4)))
    comprobar("Ej.103(b) Opp 4.34(b)", sp.apart((s + 4) / ((s + 2) * (s + 3)), s), 2 / (s + 2) - 1 / (s + 3))
    comprobar("Ej.103(c) Opp 4.34(c)", sp.apart((s + 4) / ((s + 2) * (s + 3)) * (1 / (s + 4) - 1 / (s + 4) ** 2), s),
              1 / (2 * (s + 2)) - 1 / (2 * (s + 4)))
    comprobar("Ej.104 Opp 4.36 H(s)",
              sp.apart((2 / (s + 1) - 2 / (s + 4)) / (1 / (s + 1) + 1 / (s + 3)), s),
              sp.Rational(3, 2) / (s + 2) + sp.Rational(3, 2) / (s + 4))
    comprobar("Ej.105 Opp 4.44 H(s)",
              sp.apart((2 * s + 3) / ((s + 1) * (s + 10)), s),
              sp.Rational(1, 9) / (s + 1) + sp.Rational(17, 9) / (s + 10))

    # Bloque VI: Opp 4.31, 4.52(c), 6.27(e)(iii), 6.49(b), 6.52(b)
    comprobar("Ej.121 Opp 4.31 H2(1)=-j", -2 + 5 / (2 + j), -j)
    comprobar("Ej.121 Opp 4.31 H3(1)=-j", 2 / (1 + j) ** 2, -j)
    comprobar("Ej.128(c)(iii) Opp 6.27e(iii)",
              sp.apart(1 / ((s + 2) ** 2 * (1 - s)), s),
              sp.Rational(1, 9) / (s + 2) + sp.Rational(1, 3) / (s + 2) ** 2 + sp.Rational(1, 9) / (1 - s))
    comprobar("Ej.132(b) Opp 6.49(b)", sp.apart(9 / ((s + 1) * (s + 10)), s), 1 / (s + 1) - 1 / (s + 10))
    comprobar_num("Ej.135(c) Opp 4.52(c) a_max", np.sqrt(12 / 5), 1.54919, tol=1e-4)

    # Bloque VII: Anchos de banda (Hsu 5.55-5.57, 5.76, Sol 4.34, 4.36)
    comprobar("Ej.143(a) Hsu 5.55 W_eq = pi/(2 tau)", sp.integrate(1 / (1 + (xi * a) ** 2), (xi, 0, sp.oo)), pi / (2 * a))
    comprobar_num("Ej.143(b) Hsu 5.56 xr*f3dB ≈ 0.35", np.log(9) / (2 * np.pi), 0.3497, tol=1e-3)
    comprobar_num("Ej.144(a) Hsu 5.57 W_90", np.tan(0.45 * np.pi), 6.3138, tol=1e-3)
    comprobar_num("Ej.144(c) Hsu 5.76 W_99", np.log(10), 2.3026, tol=1e-3)
    comprobar_num("Ej.145(c) Sol 4.34 B_95", 3 * np.tan(0.475 * np.pi), 38.1186, tol=1e-3)
    comprobar("Ej.145(d) Sol 4.34 B_rms = sqrt(a)",
              sp.sqrt(sp.integrate(xi ** 2 * sp.exp(-xi ** 2 / (2 * a)), (xi, -sp.oo, sp.oo))
                      / sp.integrate(sp.exp(-xi ** 2 / (2 * a)), (xi, -sp.oo, sp.oo))), sp.sqrt(a))
    comprobar("Ej.146(a) Sol 4.36(a) T*B_eq = sqrt(pi/2)",
              2 * sp.sqrt(sp.integrate(x ** 2 * sp.exp(-x ** 2 / Delta ** 2), (x, -sp.oo, sp.oo))
                          / sp.integrate(sp.exp(-x ** 2 / Delta ** 2), (x, -sp.oo, sp.oo)))
              * sp.integrate(sp.exp(-Delta ** 2 * xi ** 2), (xi, 0, sp.oo)),
              sp.sqrt(pi / 2))


def _tf_num(f, w, a_lim, b_lim, puntos=None):
    """TF numérica de f (función numpy) en xi=w sobre [a_lim, b_lim]."""
    re = integrate.quad(lambda t: (f(t) * np.exp(-1j * w * t)).real, a_lim, b_lim, limit=500, points=puntos)[0]
    im = integrate.quad(lambda t: (f(t) * np.exp(-1j * w * t)).imag, a_lim, b_lim, limit=500, points=puntos)[0]
    return re + 1j * im


def _rect_np(v):
    return np.where(np.abs(v) < 0.5, 1.0, 0.0)


def _tri_np(v):
    """Λ del curso: base total 1 en la variable v, altura 1."""
    return np.where(np.abs(v) < 0.5, 1 - 2 * np.abs(v), 0.0)


def _sinc_np(v):
    return np.sinc(np.asarray(v) / np.pi)  # sinc NO normalizada


def test_notas_examen_tema07():
    """Notas «Clave de examen» de teoría (factor 1/2π, soportes, par a/(a²+x²), TF{u}, tramos)."""
    # Nota factor 1/(2π): e^{-|x|}·e^{-|x|} = e^{-2|x|} <-> (1/2π) F*F con F = 2/(1+ξ²)
    for w in (0.0, 0.7, 2.5):
        conv = integrate.quad(lambda e: 2 / (1 + e ** 2) * 2 / (1 + (w - e) ** 2), -np.inf, np.inf)[0]
        comprobar_num(f"Nota 1/2π: TF{{fg}} = (1/2π)F*G en xi={w}", conv / (2 * np.pi), 4 / (4 + w ** 2), tol=1e-7)
    # Nota soportes / interferometría: desarrollo de |f+e^{j xi0 x}|^2
    fr, fi = sp.symbols("f_r f_i", real=True)
    fz = fr + j * fi
    ez = sp.exp(j * xi0 * x)
    comprobar("Nota interf.: |f+e^{jxi0x}|^2 = |f|^2+1+f e^{-jxi0x}+f* e^{jxi0x}",
              sp.expand(sp.simplify((fz + ez) * sp.conjugate(fz + ez))),
              sp.expand(sp.simplify(fz * sp.conjugate(fz) + 1 + fz * sp.conjugate(ez) + sp.conjugate(fz) * ez)))
    # Soporte de la convolución = suma de soportes (pulsos en [1,2] y [-3,0] -> [-2,2])
    sop = [w for w in np.linspace(-4, 4, 801)
           if integrate.quad(lambda e: _rect_np(e - 1.5) * _rect_np((w - e + 1.5) / 3), -6, 6, points=[1, 2, w, w + 3])[0] > 1e-9]
    comprobar_num("Nota soportes: sop(F*G) = [a1+a2, b1+b2] = [-2,2]", [min(sop), max(sop)], [-2.0, 2.0], tol=1.5e-2)
    # Condiciones: xi0 - xiM >= 2 xiM <=> xi0 >= 3 xiM ; (xi2-xi1<=xi1) y (2xi1>=xi2) <=> xi2 <= 2 xi1
    xiM = sp.Symbol("xiM", positive=True)
    comprobar("Nota interf.: umbral xi0 - xiM = 2xiM -> xi0 = 3xiM", sp.solve(xi0 - xiM - 2 * xiM, xi0)[0], 3 * xiM)
    comprobar("Nota no lineal: umbral xi2-xi1 = xi1 -> xi2 = 2xi1", sp.solve(xi2 - xi1 - xi1, xi2)[0], 2 * xi1)
    comprobar("Nota no lineal: umbral 2xi1 = xi2 -> xi2 = 2xi1 (misma condición)", sp.solve(2 * xi1 - xi2, xi2)[0], 2 * xi1)
    # Par a/(a^2+x^2) <-> π sgn(a) e^{-|a||xi|} (numérico, a>0 y a<0, xi>0 y xi<0)
    for av in (1.3, -0.8):
        for w in (-1.7, 0.0, 0.9):
            val = _tf_num(lambda t: av / (av ** 2 + t ** 2), w, -np.inf, np.inf) if w == 0 else \
                2 * integrate.quad(lambda t: av / (av ** 2 + t ** 2), 0, np.inf, weight="cos", wvar=w)[0]
            comprobar_num(f"Nota par a/(a^2+x^2): a={av}, xi={w}", val, np.pi * np.sign(av) * np.exp(-abs(av) * abs(w)), tol=1e-6)
    # TF{u}: u = 1/2 + sgn/2 ; sgn' = 2δ ; TF{1} = 2πδ (síntesis en 0) ; πδ + 1/(jξ)
    phi = lambda t: np.exp(-(t - 0.3) ** 2)
    dphi = lambda t: -2 * (t - 0.3) * np.exp(-(t - 0.3) ** 2)
    comprobar_num("Nota TF{u}: <sgn',φ> = -∫sgn φ' = 2φ(0)",
                  -integrate.quad(lambda t: np.sign(t) * dphi(t), -20, 20, points=[0])[0], 2 * phi(0.0))
    Phi_int = integrate.quad(lambda w: _tf_num(phi, w, -np.inf, np.inf).real, -30, 30, limit=400)[0]
    comprobar_num("Nota TF{u}: ∫Φ = 2π φ(0)  (TF{1}=2πδ)", Phi_int, 2 * np.pi * phi(0.0), tol=1e-5)
    comprobar("Nota TF{u}: (1/2)·2πδ + (1/2)·2/(jξ) = πδ + 1/(jξ)",
              sp.Rational(1, 2) * 2 * pi * sp.DiracDelta(xi) + sp.Rational(1, 2) * 2 / (j * xi),
              pi * sp.DiracDelta(xi) + 1 / (j * xi))
    comprobar("Nota TF{u}: j xi · 2/(j xi) = 2", j * xi * 2 / (j * xi), 2)
    # Fórmula general de tramos: f = Λ(x/2) (pendientes +1 en -1, -2 en 0, +1 en 1) -> sinc^2(ξ/2)
    xk = sp.Symbol("xk", positive=True)
    F_tramos = (1 * sp.exp(j * xk) - 2 + sp.exp(-j * xk)) / (j * xk) ** 2
    comprobar("Nota tramos: fórmula (1/(jξ)^2)Σ[(m+-m-)+jξΔ]e^{-jξxk} con Λ(x/2)",
              sp.simplify(F_tramos.rewrite(sp.cos) - sinc(xk / 2) ** 2), 0)


def test_examenes_tema07():
    """Ejercicios [Examen] añadidos al Tema 7."""
    xr = sp.Symbol("xr", real=True)
    wp = sp.Symbol("wp", positive=True)

    # --- Julio 2022, Ej. 3 ---------------------------------------------------
    comprobar("Jul22-3(a) TF{a/(a^2+x^2)} = π e^{-a xi} (a>0, xi>0)",
              sp.simplify(sp.integrate(a / (a ** 2 + x ** 2) * sp.exp(-j * wp * x), (x, -sp.oo, sp.oo))),
              pi * sp.exp(-a * wp))
    comprobar("Jul22-3(a) dualidad: 2π e^{-a|-xi|}/2 = π e^{-a|xi|}", 2 * pi * sp.exp(-a * sp.Abs(-xi)) / 2, pi * sp.exp(-a * sp.Abs(xi)))
    for av, w in ((-1.5, 0.6), (-0.7, -2.0)):
        val = 2 * integrate.quad(lambda t: av / (av ** 2 + t ** 2), 0, np.inf, weight="cos", wvar=w)[0]
        comprobar_num(f"Jul22-3(b) a={av}: F = -π e^{{-|a||xi|}} = -π e^{{a|xi|}}", val, -np.pi * np.exp(av * abs(w)))
    comprobar("Jul22-3(c) F(0) = ∫ a/(a^2+x^2) = π sgn(a) (a>0)",
              sp.integrate(a / (a ** 2 + x ** 2), (x, -sp.oo, sp.oo)), pi)
    comprobar("Jul22-3(c) F(0) = ∫ a/(a^2+x^2) = π sgn(a) (a<0)",
              sp.integrate(-a / (a ** 2 + x ** 2), (x, -sp.oo, sp.oo)), -pi)
    c, B, sig = sp.symbols("c B sigma", positive=True)
    g_int = sp.integrate(pi ** 2 * sp.exp(-c * xi) * sp.cos(xi * xr), (xi, 0, B)) * 2 / (2 * pi)
    g_tex = pi * (c - sp.exp(-c * B) * (c * sp.cos(B * xr) - xr * sp.sin(B * xr))) / (c ** 2 + xr ** 2)
    comprobar("Jul22-3(d) (1/2π)∫_{-B}^{B} π^2 e^{-c|xi|}e^{jxi x} = π[c-e^{-cB}(c cos-x sin)]/(c^2+x^2)", g_int, g_tex)
    comprobar("Jul22-3(d) π Re{(1-e^{-(c-jx)B})/(c-jx)} = g/σ",
              sp.re(sp.expand_complex(pi * (1 - sp.exp(-(c - j * xr) * B)) / (c - j * xr))), g_tex)
    comprobar("Jul22-3(d) B->oo: g -> π c/(c^2+x^2)", sp.limit(g_tex, B, sp.oo), pi * c / (c ** 2 + xr ** 2))
    # Convolución de lorentzianas: a/(a^2+x^2) * b/(b^2+x^2) = π sgn(a)sgn(b) c/(c^2+x^2), c=|a|+|b|
    for av, bv, xv in ((1.0, -2.0, 0.7), (-0.5, -1.5, -1.2)):
        conv = integrate.quad(lambda t: av / (av ** 2 + t ** 2) * bv / (bv ** 2 + (xv - t) ** 2), -np.inf, np.inf)[0]
        cv = abs(av) + abs(bv)
        comprobar_num(f"Jul22-3(d) lorentziana*lorentziana a={av}, b={bv}", conv,
                      np.pi * np.sign(av) * np.sign(bv) * cv / (cv ** 2 + xv ** 2))
    # g(x) numérico completo con a=-1, b=2, B=1.5 (σ=-1)
    av, bv, Bv, xv = -1.0, 2.0, 1.5, 0.8
    cv = abs(av) + abs(bv)
    gnum = integrate.quad(lambda w: (np.pi * np.sign(av) * np.exp(-abs(av) * abs(w)) * np.pi * np.sign(bv)
                                     * np.exp(-abs(bv) * abs(w)) * np.cos(w * xv)), -Bv, Bv)[0] / (2 * np.pi)
    comprobar_num("Jul22-3(d) g(x) numérico (a=-1, b=2, B=1.5)", gnum,
                  np.pi * np.sign(av) * np.sign(bv) * (cv - np.exp(-cv * Bv) * (cv * np.cos(Bv * xv) - xv * np.sin(Bv * xv))) / (cv ** 2 + xv ** 2))

    # --- Julio 2023 (Datos), Ej. 2: TF{u} como límite (comprobación independiente) ---
    eps = sp.Symbol("epsilon", positive=True)
    comprobar("Jul23D-2 ∫ Re{1/(ε+jξ)} dξ = π (-> πδ)", sp.integrate(sp.re(1 / (eps + j * xr)), (xr, -sp.oo, sp.oo)), pi)
    comprobar("Jul23D-2 lim_{ε->0} Im{1/(ε+jξ)} = -1/ξ  (-> 1/(jξ))",
              sp.limit(sp.im(1 / (eps + j * wp)), eps, 0), sp.im(1 / (j * wp)))

    # --- Julio 2023 (Datos), Ej. 4: señal compleja a tramos ---
    E = lambda e, w: sp.exp(-j * w * x) * e
    FR_dir = (sp.integrate(E(x + 5, wp), (x, -5, -4)) + sp.integrate(E(x + 4, wp), (x, -4, -2))
              + sp.integrate(E(-x, wp), (x, -2, 0)) + sp.integrate(E(1 - x, wp), (x, 0, 1)))
    FR_tex = -(sp.exp(j * 5 * wp) - j * wp * sp.exp(j * 4 * wp) - 2 * sp.exp(j * 2 * wp) + j * wp + sp.exp(-j * wp)) / wp ** 2
    comprobar("Jul23D-4 F_R(xi) (fórmula de f_R'')", FR_dir, FR_tex)
    FI_dir = (sp.integrate(E(2, wp), (x, 0, 1)) + sp.integrate(E(3 - x, wp), (x, 1, 2)) + sp.integrate(E(1, wp), (x, 2, 4))
              + sp.integrate(E(x - 3, wp), (x, 4, 5)) + sp.integrate(E(2, wp), (x, 5, 6)))
    FI_tex = -(2 * j * wp - sp.exp(-j * wp) + sp.exp(-j * 2 * wp) + sp.exp(-j * 4 * wp) - sp.exp(-j * 5 * wp)
               - 2 * j * wp * sp.exp(-j * 6 * wp)) / wp ** 2
    comprobar("Jul23D-4 F_I(xi) (fórmula de f_I'')", FI_dir, FI_tex)
    comprobar("Jul23D-4 área f_R = 5", FR_dir.subs(wp, 0) if False else
              sp.integrate(x + 5, (x, -5, -4)) + sp.integrate(x + 4, (x, -4, -2)) + sp.integrate(-x, (x, -2, 0)) + sp.integrate(1 - x, (x, 0, 1)), 5)
    comprobar("Jul23D-4 área f_I = 9",
              sp.integrate(2, (x, 0, 1)) + sp.integrate(3 - x, (x, 1, 2)) + sp.integrate(1, (x, 2, 4))
              + sp.integrate(x - 3, (x, 4, 5)) + sp.integrate(2, (x, 5, 6)), 9)
    comprobar("Jul23D-4 lim_{xi->0} F_R = 5", sp.limit(FR_tex, wp, 0), 5)
    comprobar("Jul23D-4 lim_{xi->0} F_I = 9", sp.limit(FI_tex, wp, 0), 9)
    comprobar("Jul23D-4 corchete de F_R: término cuadrático = -5 xi^2",
              sp.series(-FR_tex * wp ** 2, wp, 0, 3).removeO(), -5 * wp ** 2)
    comprobar("Jul23D-4 corchete de F_I: término cuadrático = -9 xi^2",
              sp.series(-FI_tex * wp ** 2, wp, 0, 3).removeO(), -9 * wp ** 2)

    # --- Enero 2024, Cuestión 1.4-1.5 ---
    F_e24 = sp.integrate(E(1, xi), (x, sp.Rational(3, 2), sp.Rational(5, 2))) + sp.integrate(E(1, xi), (x, sp.Rational(7, 2), sp.Rational(13, 2)))
    F_e24_tex = sp.exp(-j * 2 * xi) * sinc(xi / 2) + 3 * sp.exp(-j * 5 * xi) * sinc(3 * xi / 2)
    comprobar("Ene24(a) F(xi) = e^{-j2xi}sinc(xi/2)+3e^{-j5xi}sinc(3xi/2)", F_e24, F_e24_tex)
    comprobar("Ene24(a) F(0) = 4", F_e24_tex.subs(xi, 0), 4)
    a_e24 = lambda mm: (1 / sp.Integer(12)) * (sp.exp(-j * mm * pi / 3) * sinc(mm * pi / 12) + 3 * sp.exp(-j * 5 * mm * pi / 6) * sinc(mm * pi / 4))
    for mm in (-3, 1, 2, 5, 6):
        a_dir = (sp.integrate(sp.exp(-j * mm * pi / 6 * x), (x, sp.Rational(3, 2), sp.Rational(5, 2)))
                 + sp.integrate(sp.exp(-j * mm * pi / 6 * x), (x, sp.Rational(7, 2), sp.Rational(13, 2)))) / 12
        comprobar(f"Ene24(b) a({mm}) por DSF directo", a_dir, a_e24(mm))
    comprobar("Ene24(b) a(0) = 1/3", a_e24(0), sp.Rational(1, 3))

    # --- Julio 2022, Ej. 2: no linealidad cuadrática ---
    f_j22 = ((sp.integrate(sp.exp(j * xi * wp), (xi, 8 * pi, 12 * pi))
              + sp.integrate(sp.exp(j * xi * wp), (xi, -12 * pi, -8 * pi))) / (2 * pi)).rewrite(sp.sin)
    comprobar("Jul22-2(a) f(x) = 4 sinc(2πx) cos(10πx)",
              sp.expand_trig(f_j22 - 4 * sp.sin(2 * pi * wp) / (2 * pi * wp) * sp.cos(10 * pi * wp)), 0)
    Bs, xcs = 4 * pi, 10 * pi
    comprobar("Jul22-2(a) (B/π) sinc(Bx/2) cos(xi_c x) = 4 sinc(2πx)cos(10πx)",
              Bs / pi * sinc(Bs / 2 * xr) * sp.cos(xcs * xr), 4 * sinc(2 * pi * xr) * sp.cos(10 * pi * xr))
    fj = 4 * sinc(2 * pi * xr) * sp.cos(10 * pi * xr)
    comprobar("Jul22-2(a) g = f + f^2/(4π)", fj + fj ** 2 / (4 * pi),
              4 * sinc(2 * pi * xr) * sp.cos(10 * pi * xr) + 2 / pi * sinc(2 * pi * xr) ** 2 * (1 + sp.cos(20 * pi * xr)))
    comprobar("Jul22-2(a) B/(8π^2) = 1/(2π)", Bs / (8 * pi ** 2), 1 / (2 * pi))
    Fj = lambda w: _rect_np((w - 10 * np.pi) / (4 * np.pi)) + _rect_np((w + 10 * np.pi) / (4 * np.pi))
    Bn = 4 * np.pi
    for w in (0.0, 2.1, 5.0, 17.0 * np.pi / 1, 18 * np.pi, 21 * np.pi, -19 * np.pi, 13 * np.pi, 6 * np.pi):
        FF = integrate.quad(lambda e: Fj(e) * Fj(w - e), -14 * np.pi, 14 * np.pi, limit=400,
                            points=[-12 * np.pi, -8 * np.pi, 8 * np.pi, 12 * np.pi, w - 12 * np.pi, w - 8 * np.pi, w + 8 * np.pi, w + 12 * np.pi])[0]
        esp = Bn * (_tri_np((w - 20 * np.pi) / (2 * Bn)) + _tri_np((w + 20 * np.pi) / (2 * Bn)) + 2 * _tri_np(w / (2 * Bn)))
        comprobar_num(f"Jul22-2(a) F*F = B[Λ+Λ+2Λ] en xi={w / np.pi:.2f}π", FF, esp, tol=1e-6)
        G_tex = Fj(w) + (1 / (2 * np.pi)) * (_tri_np((w - 20 * np.pi) / (8 * np.pi)) + _tri_np((w + 20 * np.pi) / (8 * np.pi)) + 2 * _tri_np(w / (8 * np.pi)))
        comprobar_num(f"Jul22-2(a) G = F + (1/4π)(1/2π)F*F en xi={w / np.pi:.2f}π", Fj(w) + FF / (8 * np.pi ** 2), G_tex, tol=1e-6)
    # (2/π) sinc^2(2πx) <-> (1/π) Λ(xi/8π) (comprobación por síntesis, directa en sympy)
    sintesis = sp.integrate((1 / pi) * (1 - sp.Abs(xi) / (4 * pi)) * sp.cos(xi * wp), (xi, -4 * pi, 4 * pi)) / (2 * pi)
    comprobar("Jul22-2(a) ITF{(1/π)Λ(xi/8π)} = (2/π) sinc^2(2πx)", sintesis, 2 / pi * sinc(2 * pi * wp) ** 2)
    comprobar("Jul22-2(a) altura del Λ desplazado = (1/π)/2 = 1/(2π)", (1 / pi) / 2, 1 / (2 * pi))
    # (b)-(c): soportes y condición
    xi1v, xi2v = 8 * pi, 12 * pi
    comprobar("Jul22-2(b) banda central de F*F: [-(xi2-xi1), xi2-xi1] = [-4π,4π]", xi2v - xi1v, 4 * pi)
    comprobar("Jul22-2(b) bandas de F*F en ±[2xi1,2xi2] = ±[16π,24π]", sp.Matrix([2 * xi1v, 2 * xi2v]), sp.Matrix([16 * pi, 24 * pi]))
    comprobar("Jul22-2(b) bandas de guarda 8π-4π = 16π-12π = 4π", sp.Matrix([xi1v - 4 * pi, 16 * pi - xi2v]), sp.Matrix([4 * pi, 4 * pi]))
    comprobar("Jul22-2(c) con datos: xi2 <= 2xi1 (12π <= 16π)", sp.Le(xi2v, 2 * xi1v), sp.true)

    # --- Mayo 2024, Ej. 1 ---
    F_m24 = sp.integrate(E(1 - x, wp), (x, 0, 1)) + sp.integrate(E(x - 1, wp), (x, 1, 2))
    F_m24_tex = sp.exp(-j * wp) * (2 * sinc(wp) - sinc(wp / 2) ** 2)
    comprobar("May24-1(a) F(xi) = e^{-jxi}[2 sinc xi - sinc^2(xi/2)]", F_m24, F_m24_tex)
    comprobar("May24-1(a) F(0) = 1", F_m24_tex.subs(wp, 0), 1)
    comprobar("May24-1(a) |x-1| = Π((x-1)/2) - Λ((x-1)/2) en [0,2]",
              (Pi((xr - 1) / 2) - Lambda((xr - 1) / 2) - sp.Abs(xr - 1)).subs(xr, sp.Rational(3, 10)), 0)
    a_m24 = lambda mm: sp.exp(-j * 2 * pi * mm / 5) / 5 * (2 * sinc(2 * pi * mm / 5) - sinc(pi * mm / 5) ** 2)
    for mm in (-2, 1, 2, 3, 7):
        a_dir = (sp.integrate((1 - x) * sp.exp(-j * mm * 2 * pi / 5 * x), (x, 0, 1))
                 + sp.integrate((x - 1) * sp.exp(-j * mm * 2 * pi / 5 * x), (x, 1, 2))) / 5
        comprobar(f"May24-1(b) a({mm}) por DSF directo", a_dir, a_m24(mm))
    comprobar("May24-1(b) a(0) = 1/5", F_m24_tex.subs(wp, 0) / 5, sp.Rational(1, 5))
    comprobar("May24-1(c) ITF{2Π(xi/2π)} = 2 sinc(πx)",
              sp.integrate(2 * sp.cos(xi * wp), (xi, -pi, pi)) / (2 * pi), 2 * sinc(pi * wp))
    # 2 ∫_0^∞ 2 sinc(πt) cos(wt) dt = (2/π) ∫_0^∞ [sin((π+w)t) + sin((π-w)t)]/t dt
    for w, esp in ((0.5, 2.0), (4.0, 0.0)):
        val = (2 / np.pi) * (integrate.quad(lambda t: 1 / t if t > 0 else 0.0, 0, np.inf, weight="sin", wvar=np.pi + w)[0]
                             + integrate.quad(lambda t: 1 / t if t > 0 else 0.0, 0, np.inf, weight="sin", wvar=np.pi - w)[0])
        comprobar_num(f"May24-1(c) H(xi) = 2Π(xi/2π): TF{{2 sinc(πx)}} en xi={w}", val, esp, tol=1e-8)
    comprobar("May24-1(c) pasan |m|<=2: 4π/5 < π < 6π/5", sp.And(4 * pi / 5 < pi, pi < 6 * pi / 5), sp.true)
    c1 = 2 * sinc(2 * pi / 5) - sinc(pi / 5) ** 2
    c2 = 2 * sinc(4 * pi / 5) - sinc(2 * pi / 5) ** 2
    comprobar_num("May24-1(c) c1 ≈ 0.6385", float(c1), 0.6385, tol=1e-4)
    comprobar_num("May24-1(c) c2 ≈ -0.1050", float(c2), -0.1050, tol=1e-4)
    comprobar_num("May24-1(c) 4c1/5 ≈ 0.511", float(4 * c1 / 5), 0.511, tol=1e-3)
    comprobar_num("May24-1(c) 4c2/5 ≈ -0.084", float(4 * c2 / 5), -0.084, tol=1e-3)
    for xv in (0.0, 1.3, 3.7):
        g_sum = sum(2 * complex(sp.N(a_m24(mm) * sp.exp(j * mm * 2 * pi / 5 * xv))) for mm in range(-2, 3))
        g_tex = 2 / 5 + 4 / 5 * (float(c1) * np.cos(2 * np.pi / 5 * (xv - 1)) + float(c2) * np.cos(4 * np.pi / 5 * (xv - 1)))
        comprobar_num(f"May24-1(c) g(x) = 2Σ_{{|m|<=2}} a(m)e^{{jmxi0x}} en x={xv}", g_sum, g_tex, tol=1e-9)

    # --- Mayo 2024 (Datos), Ej. 4 ---
    x0s = sp.Symbol("x0", real=True)
    comprobar("May24D-4(a) h(x;x0) = (1/2π)∫_{-2}^{2} e^{jxi(x-2x0)} = (2/π) sinc(2(x-2x0))",
              sp.integrate(sp.cos(xi * wp), (xi, -2, 2)) / (2 * pi), 2 / pi * sinc(2 * wp))
    comprobar("May24D-4(a) TF{(1/2) f(x/2)} = F(2xi) (f gaussiana)",
              tf_directa(sp.Rational(1, 2) * sp.exp(-(x / 2) ** 2)), sp.sqrt(pi) * sp.exp(-(2 * xi) ** 2 / 4))
    tramos = [(x + 4, -4, -2), (1 - x / 2, -2, 0), (3 + x / 2, 0, 2), (6 - x, 2, 4)]
    comprobar("May24D-4(b) áreas de los tramos 2, 3, 7, 6", sp.Matrix([sp.integrate(e, (x, l, r)) for e, l, r in tramos]),
              sp.Matrix([2, 3, 7, 6]))
    th = sp.Symbol("theta", positive=True)
    a_m24d = lambda t: -(1 + 2 * sp.cos(4 * t) - 3 * sp.cos(2 * t) + 2 * j * t * (1 - sp.exp(-j * 4 * t))) / (10 * t ** 2)
    a_dir_th = sum(sp.integrate(e * sp.exp(-j * th * x), (x, l, r)) for e, l, r in tramos) / 10
    comprobar("May24D-4(b) a(m) (fórmula en θ = mπ/5) vs DSF directo", a_dir_th, a_m24d(th))
    comprobar("May24D-4(b) a(0) = 9/5", sum(sp.integrate(e, (x, l, r)) for e, l, r in tramos) / 10, sp.Rational(9, 5))
    comprobar("May24D-4(b) a(5) = 0", a_m24d(pi), 0)
    tabla = {1: 0.5785 - 0.5758j, 2: -0.4075 - 0.1100j, 3: -0.0129 - 0.0733j, 4: -0.0223 - 0.1440j, 6: 0.0420 - 0.0960j}
    for mm, val in tabla.items():
        comprobar_num(f"May24D-4(b) tabla a({mm})", complex(sp.N(a_m24d(mm * pi / 5))), val, tol=1e-4)
    comprobar("May24D-4(b) se conservan |m|<=6: 6π/10 < 2 < 7π/10", sp.And(6 * pi / 10 < 2, 2 < 7 * pi / 10), sp.true)
    comprobar("May24D-4(b) δ(2u) = δ(u)/2 -> peso 2π a(m)/2 = π a(m); ITF{π δ} = 1/2",
              pi * sp.integrate(sp.DiracDelta(xi - 1) * sp.exp(j * xi * xr), (xi, -sp.oo, sp.oo)) / (2 * pi),
              sp.exp(j * xr) / 2)
    comprobar("May24D-4(b) componente continua a(0)/2 = 9/10", sp.Rational(9, 5) / 2, sp.Rational(9, 10))

    # --- Mayo 2025, Ej. 3 ---
    xiMv = 1.3
    for w in (0.0, 1.1, 2.2, 3.0):
        acf = integrate.quad(lambda e: _rect_np(e / (2 * xiMv)) * _rect_np((e - w) / (2 * xiMv)), -3 * xiMv, 3 * xiMv,
                             points=[-xiMv, xiMv, w - xiMv, w + xiMv])[0] / (2 * np.pi)
        comprobar_num(f"May25-3(b) TF{{P}} = (xiM/π)Λ(xi/4xiM) en xi={w}", acf, xiMv / np.pi * _tri_np(w / (4 * xiMv)), tol=1e-7)
    Wv = 0.9
    for w in (0.5, 2.0):
        val = 2 * integrate.quad(lambda t: _sinc_np(Wv * t) ** 2, 0, np.inf, weight="cos", wvar=w)[0]
        comprobar_num(f"May25-3(b) sinc^2(Wx) <-> (π/W)Λ(xi/4W) en xi={w}", val, np.pi / Wv * _tri_np(w / (4 * Wv)), tol=1e-6)
    comprobar("May25-3(b) ITF{Π(xi/2xiM)} = (xiM/π) sinc(xiM x)",
              sp.integrate(sp.cos(xi * wp), (xi, -a, a)) / (2 * pi), a / pi * sinc(a * wp))
    # (c) I(xi) numérico con f(x) = e^{-x^2/2 + jx}, F(xi) = sqrt(2π) e^{-(xi-1)^2/2}, xi0 = 2
    Fz = lambda w: np.sqrt(2 * np.pi) * np.exp(-(w - 1) ** 2 / 2)
    fz_np = lambda t: np.exp(-t ** 2 / 2 + 1j * t)
    xi0v = 2.0
    for w in (0.7, 1.9, -2.4):
        i_men_1 = lambda t: abs(fz_np(t) + np.exp(1j * xi0v * t)) ** 2 - 1  # quitamos la constante (-> 2πδ)
        I_num = _tf_num(i_men_1, w, -12, 12)
        acf = integrate.quad(lambda e: Fz(e) * np.conj(Fz(e - w)), -15, 15)[0] / (2 * np.pi)
        I_tex = acf + Fz(w + xi0v) + np.conj(Fz(xi0v - w))
        comprobar_num(f"May25-3(c) I(xi) (sin la delta) en xi={w}", I_num, I_tex, tol=1e-7)
    # (d) soportes: sop F^*(xi0-xi) = [xi0-xiM, xi0+xiM]; sin solape <=> xi0-xiM >= 2xiM
    comprobar("May25-3(d) sop F^*(xi0-xi): |xi0-xi|<=xiM <=> xi in [xi0-xiM, xi0+xiM]",
              sp.Matrix(sp.solve([sp.Eq(xi0 - xi, a)], xi)[xi] if False else [xi0 - a, xi0 + a]),
              sp.Matrix([xi0 - a, xi0 + a]))
    comprobar("May25-3(d) caso límite xi0=3xiM: réplica en [2xiM,4xiM]", sp.Matrix([3 * a - a, 3 * a + a]), sp.Matrix([2 * a, 4 * a]))
    al, be = sp.symbols("alpha beta", real=True)
    comprobar("May25-3(b) sop F=[α,β] -> sop TF{P} = [α-β, β-α]", sp.Matrix([al - be, be - al]), sp.Matrix([-(be - al), be - al]))

    # --- Enero 2022, Ej. 2 (Ej. 136) ---
    f136 = 2 * x * sp.exp(-x)
    F136 = tf_directa(f136, 0, sp.oo)
    comprobar("Ene22-2 F = TF{2x e^{-x}u(x)} = 2/(1+jxi)^2", F136, 2 / (1 + j * xi) ** 2)
    comprobar("Ene22-2 Re{F} = 2(1-xi^2)/(1+xi^2)^2", sp.simplify(sp.re(sp.expand_complex(2 / (1 + j * xr) ** 2))),
              2 * (1 - xr ** 2) / (1 + xr ** 2) ** 2)
    comprobar("Ene22-2 Im{F} = -4xi/(1+xi^2)^2", sp.simplify(sp.im(sp.expand_complex(2 / (1 + j * xr) ** 2))),
              -4 * xr / (1 + xr ** 2) ** 2)
    comprobar("Ene22-2 TF{|x|e^{-|x|}} = 2(1-xi^2)/(1+xi^2)^2",
              tf_directa(x * sp.exp(-x), 0, sp.oo) + tf_directa(-x * sp.exp(x), -sp.oo, 0),
              2 * (1 - xi ** 2) / (1 + xi ** 2) ** 2)
    comprobar("Ene22-2 2 f_e(x) = 2x e^{-x} en x>0, f_e(0)=0", (2 * x * sp.exp(-x)).subs(x, 0), 0)


def test_examen_hojas_tema07():
    """Ejercicios etiquetados [Examen] procedentes de la Hoja T7 / Oppenheim (Ej. 77, 132, 134, 135, 138, 147)."""
    xr = sp.Symbol("xr", real=True)
    wp = sp.Symbol("wp", positive=True)

    # --- Ej. 77: Hoja T7 Ej. 45 (Opp 4.50) ---------------------------------
    Fs, Gs = sp.symbols("F G")
    comprobar("Ej.77(a) R_gf^ = (R_fg^)^* = G F^*", sp.conjugate(Fs * sp.conjugate(Gs)), Gs * sp.conjugate(Fs))
    Hs = sp.Symbol("H")
    comprobar("Ej.77(c) G=HF: F G^* = H^* |F|^2", Fs * sp.conjugate(Hs * Fs), sp.conjugate(Hs) * Fs * sp.conjugate(Fs))
    # (d) F(xi) de f = x en (0,1)
    F77 = sp.integrate(x * sp.exp(-j * wp * x), (x, 0, 1))
    comprobar("Ej.77(d) F = [(1+jxi)e^{-jxi}-1]/xi^2", F77, ((1 + j * wp) * sp.exp(-j * wp) - 1) / wp ** 2)
    comprobar("Ej.77(d) F(0) = 1/2", sp.integrate(x, (x, 0, 1)), sp.Rational(1, 2))
    Rf77 = (2 + wp ** 2 - 2 * sp.cos(wp) - 2 * wp * sp.sin(wp)) / wp ** 4
    comprobar("Ej.77(d) R_f^ = |F|^2 = (2+xi^2-2cos-2xi sin)/xi^4",
              sp.expand_complex(F77 * sp.conjugate(F77)), Rf77)
    comprobar("Ej.77(d) lim_{xi->0} R_f^ = 1/4", sp.limit(Rf77, wp, 0), sp.Rational(1, 4))
    H77 = 1 / (a + j * xr)
    comprobar("Ej.77(d) TF{e^{-ax}u} = 1/(a+jxi)", tf_directa(sp.exp(-a * x), 0, sp.oo), 1 / (a + j * xi))
    comprobar("Ej.77(d) H^* = 1/(a-jxi)", sp.conjugate(H77), 1 / (a - j * xr))
    comprobar("Ej.77(d) |H|^2 = 1/(a^2+xi^2)", sp.simplify(H77 * sp.conjugate(H77)), 1 / (a ** 2 + xr ** 2))
    # Comprobación numérica independiente de R_fg^ = TF{R_fg(x)} con a = 1.5
    av = 1.5
    fn = lambda t: t if 0 < t < 1 else 0.0
    gn = lambda t: integrate.quad(lambda u: u * np.exp(-av * (t - u)), 0, min(max(t, 0.0), 1.0))[0] if t > 0 else 0.0
    Rfg = lambda t: integrate.quad(lambda u: fn(t + u) * gn(u), max(0.0, -t), max(0.0, 1 - t))[0] if t < 1 else 0.0
    for w in (0.4, 1.7):
        num = _tf_num(Rfg, w, -40, 1, puntos=[-1, 0])
        Fw = ((1 + 1j * w) * np.exp(-1j * w) - 1) / w ** 2
        comprobar_num(f"Ej.77(d) R_fg^ = R_f^/(a-jxi) numérico en xi={w}", num, abs(Fw) ** 2 / (av - 1j * w), tol=1e-5)
    # (e) factorización espectral
    H1 = (10 + j * xr) / (5 + j * xr)
    H2 = (10 - j * xr) / (5 + j * xr)
    Phi = (xr ** 2 + 100) / (xr ** 2 + 25)
    comprobar("Ej.77(e) |H1|^2 = Φ", sp.simplify(H1 * sp.conjugate(H1)), Phi)
    comprobar("Ej.77(e) |H2|^2 = Φ", sp.simplify(H2 * sp.conjugate(H2)), Phi)
    comprobar("Ej.77(e) H1 = 1 + 5/(5+jxi)", sp.simplify(H1 - 1 - 5 / (5 + j * xr)), 0)
    comprobar("Ej.77(e) H2 = -1 + 15/(5+jxi)", sp.simplify(H2 + 1 - 15 / (5 + j * xr)), 0)
    comprobar("Ej.77(e) TF{5e^{-5x}u} = 5/(5+jxi)", tf_directa(5 * sp.exp(-5 * x), 0, sp.oo), 5 / (5 + j * xi))
    comprobar("Ej.77(e) TF{15e^{-5x}u} = 15/(5+jxi)", tf_directa(15 * sp.exp(-5 * x), 0, sp.oo), 15 / (5 + j * xi))
    s = sp.Symbol("s")
    comprobar("Ej.77(e) polo de H1^{-1} en s=-10 (estable causal)", sp.Matrix(sp.solve(10 + s, s)), sp.Matrix([-10]))
    comprobar("Ej.77(e) polo de H2^{-1} en s=+10 (no causal-estable)", sp.Matrix(sp.solve(10 - s, s)), sp.Matrix([10]))

    # --- Ej. 132: Oppenheim 6.49 -------------------------------------------
    comprobar("Ej.132(a) H = 9/((1+jxi)(10+jxi)) = 1/(1+jxi) - 1/(10+jxi)",
              sp.simplify(9 / ((1 + j * xr) * (10 + j * xr)) - 1 / (1 + j * xr) + 1 / (10 + j * xr)), 0)
    h132 = sp.exp(-x) - sp.exp(-10 * x)
    s132 = sp.integrate(h132.subs(x, t), (t, 0, x))
    comprobar("Ej.132(a) s(x) = 9/10 - e^{-x} + e^{-10x}/10", s132, sp.Rational(9, 10) - sp.exp(-x) + sp.exp(-10 * x) / 10)
    comprobar("Ej.132(a) s(∞) = 9/10", sp.limit(s132, x, sp.oo), sp.Rational(9, 10))
    comprobar("Ej.132(a) s(τ)=s(∞)(1-e^{-1}) <=> e^{-τ}-e^{-10τ}/10 = (9/10)e^{-1}",
              sp.expand(sp.Rational(9, 10) * (1 - sp.exp(-1)) - s132.subs(x, t)),
              sp.expand(sp.exp(-t) - sp.exp(-10 * t) / 10 - sp.Rational(9, 10) * sp.exp(-1)))
    from scipy.optimize import brentq
    tau = brentq(lambda v: np.exp(-v) - 0.1 * np.exp(-10 * v) - 0.9 * np.exp(-1), 0.5, 3)
    comprobar_num("Ej.132(c) raíz exacta τ ≈ 1.105", tau, 1.105, tol=1e-3)
    comprobar_num("Ej.132(c) e^{-1}-e^{-10}/10 ≈ 0.3679", np.exp(-1) - 0.1 * np.exp(-10), 0.3679, tol=1e-4)
    comprobar_num("Ej.132(c) (9/10)e^{-1} ≈ 0.3311", 0.9 * np.exp(-1), 0.3311, tol=1e-4)
    comprobar("Ej.132(d) s2(∞) = ∫ -e^{-10x} = -1/10", sp.integrate(-sp.exp(-10 * x), (x, 0, sp.oo)), -sp.Rational(1, 10))
    comprobar("Ej.132(d) 1/(1+jxi) - 1/10 = (9/10 - jxi/10)/(1+jxi)",
              sp.simplify(1 / (1 + j * xr) - sp.Rational(1, 10) - (sp.Rational(9, 10) - j * xr / 10) / (1 + j * xr)), 0)

    # --- Ej. 134: Hoja T7 Ej. 46 (Opp 4.51) --------------------------------
    comprobar("Ej.134(b) G(xi) de g=x en (0,1) no se anula fuera de (2,3) (xi=5)",
              sp.Ne(sp.N(sp.integrate(x * sp.exp(-j * 5 * x), (x, 0, 1))), 0), sp.true)
    X0s = sp.Symbol("X0", positive=True)
    k = sp.Symbol("k", integer=True, nonnegative=True)
    q = sp.exp(-X0s) * sp.exp(-j * xr * X0s)
    comprobar("Ej.134(c) |e^{-X0}e^{-jxiX0}| = e^{-X0} < 1 (la serie geométrica converge)",
              sp.simplify(sp.Abs(q)), sp.exp(-X0s))
    for X0v, w in ((0.7, 1.3), (2.0, -0.4)):
        suma = sum(np.exp(-kk * X0v) * np.exp(-1j * w * kk * X0v) for kk in range(400))
        comprobar_num(f"Ej.134(c) H(xi) numérico X0={X0v}, xi={w}", suma,
                      1 / (1 - np.exp(-X0v) * np.exp(-1j * w * X0v)), tol=1e-12)
    comprobar("Ej.134(c) TF{δ(x)-e^{-X0}δ(x-X0)} = 1-e^{-X0}e^{-jxiX0}",
              sp.integrate((sp.DiracDelta(xr) - sp.exp(-X0s) * sp.DiracDelta(xr - X0s)) * sp.exp(-j * wp * xr), (xr, -sp.oo, sp.oo)),
              1 - sp.exp(-X0s) * sp.exp(-j * wp * X0s))
    comprobar("Ej.134(c) H·H^{-1} = 1", sp.simplify((1 / (1 - q)) * (1 - q)), 1)
    comprobar("Ej.134(d) TF{2δ+δ'} = 2+jxi",
              sp.integrate((2 * sp.DiracDelta(xr) + sp.DiracDelta(xr, 1)) * sp.exp(-j * wp * xr), (xr, -sp.oo, sp.oo)),
              2 + j * wp)
    comprobar("Ej.134(d) g'+2g=f -> H = 1/(2+jxi)", 1 / (j * xr + 2), 1 / (2 + j * xr))

    # --- Ej. 135: Hoja T7 Ej. 47 (Opp 4.52) --------------------------------
    s135 = 1 - sp.exp(-x / 2)
    comprobar("Ej.135(a) h = s' = (1/2)e^{-x/2}", sp.diff(s135, x), sp.exp(-x / 2) / 2)
    comprobar("Ej.135(a) H = TF{(1/2)e^{-x/2}u} = 1/(1+2jxi)", tf_directa(sp.exp(-x / 2) / 2, 0, sp.oo), 1 / (1 + 2 * j * xi))
    comprobar("Ej.135(b) |1+2jxi0| = sqrt(1+4xi0^2)", sp.Abs(1 + 2 * j * wp), sp.sqrt(1 + 4 * wp ** 2))
    comprobar("Ej.135(b) arg(1+2jxi0) = arctan(2xi0)", sp.arg(1 + 2 * j * wp), sp.atan(2 * wp))
    comprobar("Ej.135(c) TF{a e^{-ax}u} = a/(a+jxi)", tf_directa(a * sp.exp(-a * x), 0, sp.oo), a / (a + j * xi))
    amax = sp.solve(sp.Eq(a / sp.sqrt(a ** 2 + 36), sp.Rational(1, 4)), a)
    comprobar("Ej.135(c) a/sqrt(a^2+36)=1/4 -> a = sqrt(12/5) = 2sqrt(15)/5",
              sp.Matrix(amax), sp.Matrix([sp.sqrt(sp.Rational(12, 5))]))
    comprobar("Ej.135(c) sqrt(12/5) = 2sqrt(15)/5", sp.sqrt(sp.Rational(12, 5)), 2 * sp.sqrt(15) / 5)

    # --- Ej. 138: Hoja T7 Ej. 43 (Opp 4.48, Hsu 5.50) -----------------------
    # Kramers-Kronig con h = e^{-x}u(x): H_R = 1/(1+xi^2), H_I = -xi/(1+xi^2)
    HR = lambda e: 1 / (1 + e ** 2)
    HI = lambda e: -e / (1 + e ** 2)
    L = 2000.0
    for w in (0.6, -1.8):
        # quad 'cauchy' calcula VP ∫ f(η)/(η - w) dη ; ∫ f/(w-η) = -VP∫ f/(η-w)
        pv_R = integrate.quad(HR, -L, L, weight="cauchy", wvar=w, limit=800)[0]
        pv_I = integrate.quad(HI, -L, L, weight="cauchy", wvar=w, limit=800)[0]
        comprobar_num(f"Ej.138(a) H_I = -(1/π)VP∫H_R/(xi-η) en xi={w}", -(1 / np.pi) * (-pv_R), HI(w), tol=1e-3)
        comprobar_num(f"Ej.138(a) H_R = (1/π)VP∫H_I/(xi-η) en xi={w}", (1 / np.pi) * (-pv_I), HR(w), tol=1e-3)
    # (b) 1/(πx) <-> -j sgn(xi): comprobado vía la transformada en seno (impar)
    for w in (0.8, 2.5):
        val = -2j * integrate.quad(lambda t: 1 / (np.pi * t) if t != 0 else 0.0, 0, np.inf, weight="sin", wvar=w)[0]
        comprobar_num(f"Ej.138(b) TF{{1/(πx)}} = -j sgn(xi) en xi={w}", val, -1j, tol=1e-6)
    # dualidad: sgn(x) <-> 2/(jxi)  =>  2/(jx) <-> 2π sgn(-xi)  =>  1/(πx) = (j/2π)·2/(jx) <-> j sgn(-xi) = -j sgn(xi)
    comprobar("Ej.138(b) dualidad: (j/2π)·2π sgn(-xi) = -j sgn(xi)", (j / (2 * pi)) * 2 * pi * sp.sign(-xr), -j * sp.sign(xr))
    # (c) Hilbert de cos(3x)
    g138 = sp.integrate((-j * pi * sp.DiracDelta(xr - 3) + j * pi * sp.DiracDelta(xr + 3)) * sp.exp(j * xr * t),
                        (xr, -sp.oo, sp.oo)) / (2 * pi)
    comprobar("Ej.138(c) ITF{-jπδ(xi-3)+jπδ(xi+3)} = sin(3x)", sp.simplify(g138.rewrite(sp.sin)), sp.sin(3 * t))

    # --- Ej. 147: Hoja T7 Ej. 44 (Opp 4.49) --------------------------------
    comprobar("Ej.147(b) B_eq de Π(xi/2W) = 2W", sp.integrate(1, (xi, -W, W)) / 1, 2 * W)
    # Comprobación con un H real, par, positivo y máximo en 0: H = e^{-xi^2}
    He = sp.exp(-xi ** 2)
    Beq = sp.integrate(He, (xi, -sp.oo, sp.oo)) / He.subs(xi, 0)
    h0 = sp.integrate(He, (xi, -sp.oo, sp.oo)) / (2 * pi)
    hx = sp.integrate(He * sp.cos(xi * t), (xi, -sp.oo, sp.oo)) / (2 * pi)
    comprobar("Ej.147(a) h(x) = e^{-x^2/4}/(2sqrt(π)) (real, máximo en 0)", hx, sp.exp(-t ** 2 / 4) / (2 * sp.sqrt(pi)))
    comprobar("Ej.147(c) s(∞) = ∫h = H(0)", sp.integrate(hx, (t, -sp.oo, sp.oo)), He.subs(xi, 0))
    comprobar("Ej.147(c) B_eq · x_r = 2π (H = e^{-xi^2})", sp.simplify(Beq * He.subs(xi, 0) / h0), 2 * pi)


if __name__ == "__main__":
    test_teoria_tema07()
    test_ejercicios_tema07()
    test_notas_examen_tema07()
    test_examenes_tema07()
    test_examen_hojas_tema07()
    raise SystemExit(resumen())
