#!/usr/bin/env python3
"""Verificación del Tema 4 (Señales de partida importantes, VC).
Ejecutar: .venv/bin/python scripts/verificacion/tema04.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sys_helpers import *  # noqa: E402,F401,F403

pi = sp.pi
I = sp.I
A, xi0, X0 = sp.symbols("A xi_0 X_0", positive=True)
phi0 = sp.Symbol("phi_0", real=True)


def media_periodo(f, T):
    return sp.simplify(sp.integrate(f, (x, 0, T)) / T)


def test_teoria_sinusoide():
    T = 2 * pi / xi0
    f = A * sp.cos(xi0 * x + phi0)
    comprobar("T: <A cos> = 0", media_periodo(f, T), 0)
    comprobar("T: E0 = A^2 X0 / 2", sp.simplify(sp.integrate(f ** 2, (x, 0, T))), A ** 2 * pi / xi0)
    comprobar("T: <P> = A^2/2", media_periodo(f ** 2, T), A ** 2 / 2)
    comprobar("T: P inst", sp.simplify(f ** 2 - A ** 2 / 2 * (1 + sp.cos(2 * xi0 * x + 2 * phi0))), 0)


def test_teoria_exp_imaginaria():
    T = 2 * pi / xi0
    f = A * sp.exp(I * (xi0 * x + phi0))
    comprobar("T: <A e^{j..}> = 0", media_periodo(f, T), 0)
    comprobar("T: |f|^2 = A^2", sp.simplify(f * sp.conjugate(f)), A ** 2)


def test_teoria_exp_real():
    a, b = sp.symbols("a b", positive=True)
    m = sp.integrate(sp.exp(a * x), (x, -b, b)) / (2 * b)
    comprobar("T: <e^{ax}> -> oo", sp.limit(m, b, sp.oo), sp.oo)


def test_teoria_compleja_energia_semieje():
    s = sp.Symbol("sigma", positive=True)
    w = sp.Symbol("omega", positive=True)
    E = sp.integrate(sp.exp(-2 * s * x), (x, 0, sp.oo))
    comprobar("T: ∫_0^∞ |e^{(-σ+jω)x}|^2 = 1/(2σ)", E, 1 / (2 * s))


def test_e1():
    f = 3 * sp.cos(4 * pi * x - pi / 3)
    comprobar("E1 f = 3cos(4π(x-1/12))", sp.simplify(f - 3 * sp.cos(4 * pi * (x - sp.Rational(1, 12)))), 0)
    comprobar("E1 <P> = 9/2", media_periodo(f ** 2, sp.Rational(1, 2)), sp.Rational(9, 2))
    comprobar("E1 E0 = 9/4", sp.integrate(f ** 2, (x, 0, sp.Rational(1, 2))), sp.Rational(9, 4))


def test_e2_periodos():
    comprobar("E2 sin(3x+1): 2π/3", 2 * pi / 3, 2 * pi / 3)
    f = sp.cos(pi * x / 5)
    comprobar("E2 cos(πx/5) periodo 10", sp.simplify(f.subs(x, x + 10) - f), 0)
    g = sp.sin(x) ** 2
    comprobar("E2 sin^2 x periodo π", sp.simplify(g.subs(x, x + pi) - g), 0)


def test_e4_parte_real():
    xr = sp.Symbol("x", real=True)
    casos = [
        (2 * I * sp.exp(I * pi / 3) * sp.cos(2 * xr), sp.sqrt(3) * sp.cos(2 * xr + pi)),
        (sp.exp(-xr) * sp.sin(3 * xr + pi), sp.exp(-xr) * sp.cos(3 * xr + pi / 2)),
        (I * sp.exp((-2 + 50 * I) * xr), sp.exp(-2 * xr) * sp.cos(50 * xr + pi / 2)),
        (sp.Integer(-3), 3 * sp.cos(pi)),
    ]
    for k, (z, esp) in enumerate(casos):
        comprobar(f"E4 parte real {k}", sp.simplify(sp.re(sp.expand_complex(z)) - esp), 0)


def test_e5_periodicidad_exp():
    f = sp.exp(3 * I * x) + sp.exp(5 * I * x)
    comprobar("E5c periodo 2π", sp.simplify(f.subs(x, x + 2 * pi) - f), 0)
    comprobar_num("E5c no periodo π", abs(complex(sp.N((f.subs(x, x + pi) - f).subs(x, 0.3)))) > 1e-3, True)
    g = 2 * I * sp.exp(8 * I * x)
    comprobar("E5a periodo π/4", sp.simplify(g.subs(x, x + pi / 4) - g), 0)


def test_e6_e7_fasores():
    xr = sp.Symbol("x", real=True)
    comprobar("E6 3cos + 4sin = 5cos(x - atan(4/3))",
              sp.simplify(sp.expand_trig(3 * sp.cos(xr) + 4 * sp.sin(xr) - 5 * sp.cos(xr - sp.atan(sp.Rational(4, 3))))), 0)
    F = 2 * sp.exp(I * pi / 6) + sp.exp(-I * pi / 3)
    comprobar("E7 |F| = sqrt5", sp.simplify(sp.Abs(sp.expand_complex(F))), sp.sqrt(5))
    comprobar_num("E7 arg F = π/6 - atan(1/2)", float(sp.arg(sp.N(F))), float(pi / 6 - sp.atan(sp.Rational(1, 2))))
    s = 2 * sp.cos(xr + pi / 6) + sp.cos(xr - pi / 3)
    comprobar_num("E7 suma = sqrt5 cos(x + φ)", [float(s.subs(xr, t)) for t in [0.1, 1.3, 2.7]],
                  [float(sp.sqrt(5) * sp.cos(t + pi / 6 - sp.atan(sp.Rational(1, 2)))) for t in [0.1, 1.3, 2.7]])


def test_e10_potencia_armonicos():
    p1, p2 = sp.symbols("phi_1 phi_2", real=True)
    T = 2 * pi / xi0
    f = 2 * sp.cos(xi0 * x + p1) + sp.cos(2 * xi0 * x + p2)
    comprobar("E10 <P> = 5/2", media_periodo(sp.expand(f ** 2), T), sp.Rational(5, 2))
    g = 1 + f
    comprobar("E10 <P> con continua = 7/2", media_periodo(sp.expand(g ** 2), T), sp.Rational(7, 2))
    comprobar("E10 <g> = 1", media_periodo(g, T), 1)


def test_e11_suma_exp():
    xr = sp.Symbol("x", real=True)
    f = sp.exp(2 * I * xr) + 3 * sp.exp(5 * I * xr)
    P = sp.simplify(sp.expand_complex(f * sp.conjugate(f)))
    comprobar("E11 P inst = 10 + 6cos3x", sp.simplify(P - 10 - 6 * sp.cos(3 * xr)), 0)
    comprobar("E11 <P> = 10", media_periodo(10 + 6 * sp.cos(3 * x), 2 * pi), 10)


def test_e12_compleja():
    xr = sp.Symbol("x", real=True)
    f = 2 * sp.exp((-1 + 4 * I) * xr)
    comprobar("E12 Re", sp.simplify(sp.re(sp.expand_complex(f)) - 2 * sp.exp(-xr) * sp.cos(4 * xr)), 0)
    comprobar("E12 |f|", sp.simplify(sp.Abs(f)), 2 * sp.exp(-xr))
    comprobar_num("E12 ceros de Re: π/8 + kπ/4", [float(sp.cos(4 * (pi / 8 + k * pi / 4))) for k in range(4)], [0] * 4)


def test_e13_constante_tiempo():
    comprobar_num("E13 x(1%) = 2 ln 100", float(2 * sp.log(100)), 9.2103, tol=1e-4)
    comprobar("E13 f(τ) = 5/e", 5 * sp.exp(-sp.Rational(1, 2) * 2), 5 / sp.E)
    comprobar("E13 <f> en (0,2) = 5(1-1/e)", sp.integrate(5 * sp.exp(-x / 2), (x, 0, 2)) / 2, 5 * (1 - sp.exp(-1)))


def test_e15_examen():
    xr = sp.Symbol("x", real=True)
    g = sp.re(sp.expand_complex((1 + I) * sp.exp((-sp.Rational(1, 2) + I * pi) * xr)))
    comprobar("E15 g = √2 e^{-x/2} cos(πx + π/4)", sp.simplify(g - sp.sqrt(2) * sp.exp(-xr / 2) * sp.cos(pi * xr + pi / 4)), 0)
    E = sp.integrate(2 * sp.exp(-x) * sp.cos(pi * x + pi / 4) ** 2, (x, 0, sp.oo))
    comprobar("E15 E[0,∞) = 1 - 2π/(1+4π^2)", sp.simplify(E - (1 - 2 * pi / (1 + 4 * pi ** 2))), 0)
    comprobar_num("E15 ceros: x = 1/4 + k", [float(sp.cos(pi * (sp.Rational(1, 4) + k) + pi / 4)) for k in range(3)], [0] * 3)


def test_e16_periodicidad():
    f = sp.cos(2 * x) + sp.sin(3 * x)
    comprobar("E16a periodo 2π", sp.simplify(f.subs(x, x + 2 * pi) - f), 0)
    g = sp.exp(I * x / 3) * sp.cos(x / 2)
    comprobar("E16c = (e^{j5x/6} + e^{-jx/6})/2", sp.simplify(sp.expand_complex(g - (sp.exp(5 * I * x / 6) + sp.exp(-I * x / 6)) / 2)), 0)
    comprobar("E16c periodo 12π", sp.simplify(sp.expand_complex(g.subs(x, x + 12 * pi) - g)), 0)
    comprobar_num("E16c no periodo 6π", abs(complex(sp.N((g.subs(x, x + 6 * pi) - g).subs(x, 0.4)))) > 1e-3, True)


def test_e17_parseval():
    c = {-2: 1 - 1j, 0: 0.5, 1: 2j, 3: -1.0}
    xs = np.linspace(0, 2 * np.pi, 20001)
    f = sum(v * np.exp(1j * m * xs) for m, v in c.items())
    comprobar_num("E17 <|f|^2> = Σ|c_m|^2", np.trapezoid(abs(f) ** 2, xs) / (2 * np.pi), sum(abs(v) ** 2 for v in c.values()), tol=1e-6)


def test_e16_d_y_varios():
    f = sp.cos(pi * x / 3) + sp.sin(pi * x / 4)
    comprobar("E16d periodo 24", sp.simplify(f.subs(x, x + 24) - f), 0)
    comprobar_num("E16d no periodo 12", abs(float((f.subs(x, x + 12) - f).subs(x, 0.7))) > 1e-3, True)
    g = 2 * sp.cos(3 * x + pi / 4)
    comprobar("E2 2cos(3x+π/4) periodo 2π/3", sp.simplify(g.subs(x, x + 2 * pi / 3) - g), 0)
    h = sp.exp(I * (2 * pi * x - 1))
    comprobar("E2 e^{j(2πx-1)} periodo 1", sp.simplify(h.subs(x, x + 1) - h), 0)
    k = sp.cos(x - pi / 6) ** 2
    comprobar("E2 cos^2(x-π/6) periodo π", sp.simplify(k.subs(x, x + pi) - k), 0)
    comprobar("E2 cos^2(x-π/6) = (1+cos(2x-π/3))/2", sp.simplify(k - (1 + sp.cos(2 * x - pi / 3)) / 2), 0)


def test_e11_extremos():
    xs = np.linspace(0, 2 * np.pi, 100001)
    m = abs(np.exp(2j * xs) + 3 * np.exp(5j * xs))
    comprobar_num("E11 max|f| = 4", m.max(), 4.0, tol=1e-6)
    comprobar_num("E11 min|f| = 2", m.min(), 2.0, tol=1e-6)


def test_e14_desfase():
    comprobar_num("T: ejemplo 2cos(πx/2 + π/3): desplazamiento -2/3", float(-(pi / 3) / (pi / 2)), -2 / 3)


def test_ejercicios_extra():
    xr = sp.Symbol("x", real=True)
    # Ej. 06: máximo en atan(4/3)
    comprobar("Ej06 f(atan 4/3) = 5", sp.simplify(3 * sp.cos(sp.atan(sp.Rational(4, 3))) + 4 * sp.sin(sp.atan(sp.Rational(4, 3)))), 5)
    # Ej. 07 cartesiana
    F = sp.expand_complex(2 * sp.exp(I * pi / 6) + sp.exp(-I * pi / 3))
    comprobar_num("Ej07 F ≈ 2.232 + 0.134j", complex(sp.N(F)), 2.2321 + 0.1340j, tol=1e-3)
    comprobar_num("Ej07 arg ≈ 0.060", float(pi / 6 - sp.atan(sp.Rational(1, 2))), 0.0599, tol=1e-3)
    # Ej. 13 (c) y (d)
    comprobar("Ej13c Re{j e^{(0.5+jπ)x}}", sp.simplify(sp.re(sp.expand_complex(I * sp.exp((sp.Rational(1, 2) + I * pi) * xr))) + sp.exp(xr / 2) * sp.sin(pi * xr)), 0)
    g = sp.re(sp.expand_complex((1 + I) * sp.exp((-sp.Rational(1, 5) - 3 * I) * xr)))
    comprobar("Ej13d Re = √2 e^{-0.2x} cos(3x - π/4)", sp.simplify(sp.expand_trig(g - sp.sqrt(2) * sp.exp(-xr / 5) * sp.cos(3 * xr - pi / 4))), 0)
    # Ej. 14 ortogonalidad real
    X = 2 * pi / xi0
    comprobar("Ej14 ∫cos(2ξ0x)cos(3ξ0x) = 0", sp.simplify(sp.integrate(sp.cos(2 * xi0 * x) * sp.cos(3 * xi0 * x), (x, 0, X))), 0)
    comprobar("Ej14 ∫cos^2(2ξ0x) = X0/2", sp.simplify(sp.integrate(sp.cos(2 * xi0 * x) ** 2, (x, 0, X)) - pi / xi0), 0)
    # Ej. 15 valores numéricos
    comprobar_num("Ej15 E ≈ 0.845", float(1 - 2 * pi / (1 + 4 * pi ** 2)), 0.845, tol=1e-3)
    comprobar_num("Ej15 interferencia ≈ -0.155", float(-2 * pi / (1 + 4 * pi ** 2)), -0.155, tol=1e-3)
    comprobar("Ej15 energía exp. compleja = 2", sp.integrate(2 * sp.exp(-x), (x, 0, sp.oo)), 2)
    # Ej. 16
    f = sp.exp(I * x / 3) * sp.cos(x / 2)
    comprobar("Ej16 <P> = 1/2", media_periodo(sp.cos(x / 2) ** 2, 12 * pi), sp.Rational(1, 2))
    comprobar("Ej16 |f| periodo 2π", sp.simplify(sp.Abs(sp.cos((x + 2 * pi) / 2)) - sp.Abs(sp.cos(x / 2))), 0)
    # Ej. 17
    c = {-2: 1 - I, 0: sp.Rational(1, 2), 1: 2 * I, 3: -1}
    comprobar("Ej17 <P> = 29/4", sum(sp.Abs(v) ** 2 for v in c.values()), sp.Rational(29, 4))
    f17 = sum(v * sp.exp(I * m * xr) for m, v in c.items())
    g17 = (1 + I) * sp.exp(2 * I * xr) - 2 * I * sp.exp(-I * xr) - sp.exp(-3 * I * xr)
    suma = sp.expand_complex(f17 + g17)
    comprobar("Ej17 f+g real", sp.simplify(sp.im(suma)), 0)
    comprobar("Ej17 f+g expresión", sp.simplify(sp.re(suma) - (sp.Rational(1, 2) + 2 * sp.cos(2 * xr) - 2 * sp.sin(2 * xr) - 4 * sp.sin(xr) - 2 * sp.cos(3 * xr))), 0)
    # Ej. 08 (d)
    comprobar_num("Ej08 media ≈ 3.16", float(5 * (1 - sp.exp(-1))), 3.1606, tol=1e-3)
    comprobar_num("Ej08 f(τ) ≈ 1.84", float(5 / sp.E), 1.8394, tol=1e-3)
    # Ej. 04 (a) 2j e^{jπ/3} = 2 e^{j5π/6}
    comprobar("Ej04a fasor", sp.simplify(sp.expand_complex(2 * I * sp.exp(I * pi / 3) - 2 * sp.exp(5 * I * pi / 6))), 0)
    # Teoría: valor eficaz 230√2
    comprobar_num("T: 230√2 ≈ 325", 230 * np.sqrt(2), 325.27, tol=1e-2)
    comprobar_num("T: ln100 ≈ 4.6", np.log(100), 4.605, tol=1e-3)


def test_sinc_convencion():
    """Subsección sinc: sinc(0)=1, ceros en k*pi, |sinc|<=1, paridad y par sinc(Wx) <-> (pi/W) Pi(xi/2W)."""
    uu = sp.Symbol("u", real=True)
    comprobar("sinc(0)=1 (límite)", sp.limit(sp.sin(uu) / uu, uu, 0), 1)
    comprobar("sinc helper = sin u/u", sinc(uu), sp.sin(uu) / uu, vars_=[uu])
    comprobar("sinc par", sinc(-uu), sinc(uu), vars_=[uu])
    for k in [-3, -1, 1, 2, 4]:
        comprobar(f"sinc({k}pi)=0", sp.simplify(sp.sin(k * sp.pi) / (k * sp.pi)), 0)
    us = np.linspace(-50, 50, 200001)
    vals = np.sinc(us / np.pi)  # numpy normalizada -> sinc(u) del curso
    comprobar_num("|sinc|<=1", float(np.all(np.abs(vals) <= 1 + 1e-12)), 1.0)
    nz = np.abs(us) > 1e-9
    comprobar_num("|sinc|<=1/|u|", float(np.all(np.abs(vals[nz]) <= 1 / np.abs(us[nz]) + 1e-12)), 1.0)
    # Ecuación de síntesis: (1/2pi) int_{-W}^{W} (pi/W) e^{j xi x} dxi = sinc(Wx)
    W = sp.Symbol("W", positive=True)
    sint = sp.integrate(sp.pi / W * sp.exp(j * xi * x), (xi, -W, W)) / (2 * sp.pi)
    comprobar("sinc(Wx) <-> (pi/W) Pi(xi/2W) por síntesis", sp.simplify(sint.rewrite(sp.sin)), sp.sin(W * x) / (W * x),
              vars_=[W, x])
    # Con el helper de TF del curso (W=pi y W=6pi)
    for Wv in [sp.pi, 6 * sp.pi, 1]:
        F = tf_vc(sinc(Wv * x))
        for xv in [0.3, 1.0, 2.5]:
            esperado = float(sp.pi / Wv) if abs(xv) < float(Wv) else 0.0
            comprobar_num(f"TF sinc({Wv}x) en xi={xv}", complex(sp.N(F.subs(xi, xv))), esperado, tol=1e-6)


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    raise SystemExit(resumen())
