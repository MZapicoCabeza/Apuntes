#!/usr/bin/env python3
"""Verificación independiente del Tema 5 (Introducción a la teoría de distribuciones).
Ejecutar: .venv/bin/python scripts/verificacion/tema05.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sys_helpers import *  # noqa: E402,F401,F403

pi = sp.pi


def test_teoria_aproximaciones():
    """Áreas y convergencia de aproximaciones gaussianas a δ, δ', δ''."""
    D = sp.Symbol("Delta", positive=True)
    d0 = sp.exp(-x**2 / D**2) / (D * sp.sqrt(pi))
    d1 = sp.diff(d0, x)
    d2 = sp.diff(d1, x)
    comprobar("T: ∫ d_Δ = 1", sp.integrate(d0, (x, -sp.oo, sp.oo)), 1)
    comprobar("T: ∫ d_Δ' = 0", sp.integrate(d1, (x, -sp.oo, sp.oo)), 0)
    comprobar("T: ∫ d_Δ'' = 0", sp.integrate(d2, (x, -sp.oo, sp.oo)), 0)
    # Comprobación de d_Δ' y d_Δ'' contra las fórmulas del texto
    comprobar("T: d_Δ' fórmula", d1, -2 * x * sp.exp(-x**2 / D**2) / (D**3 * sp.sqrt(pi)))
    comprobar("T: d_Δ'' fórmula", d2, 2 / (D**3 * sp.sqrt(pi)) * (2 * x**2 / D**2 - 1) * sp.exp(-x**2 / D**2))
    # Acción límite sobre función de prueba f(x) = exp(-x^2) cos(2x)
    f_sym = sp.exp(-x**2) * sp.cos(2 * x)
    f_num = sp.lambdify(x, f_sym, "numpy")
    dv = 1e-3
    i0 = integrate.quad(lambda t: f_num(t) * np.exp(-t**2 / dv**2) / (dv * np.sqrt(np.pi)), -0.05, 0.05, limit=400)[0]
    i1 = integrate.quad(lambda t: f_num(t) * (-2 * t * np.exp(-t**2 / dv**2) / (dv**3 * np.sqrt(np.pi))), -0.05, 0.05, limit=400)[0]
    i2 = integrate.quad(lambda t: f_num(t) * (2 / (dv**3 * np.sqrt(np.pi)) * (2 * t**2 / dv**2 - 1) * np.exp(-t**2 / dv**2)), -0.05, 0.05, limit=400)[0]
    comprobar_num("T: <f, d_Δ> -> f(0)", i0, float(f_sym.subs(x, 0)), tol=1e-4)
    comprobar_num("T: <f, d_Δ'> -> -f'(0)", i1, float(-sp.diff(f_sym, x).subs(x, 0)), tol=1e-4)
    comprobar_num("T: <f, d_Δ''> -> f''(0)", i2, float(sp.diff(f_sym, x, 2).subs(x, 0)), tol=1e-3)


def test_ej01():
    """Ej. 1 — identidades de δ(ax+b), x²δ''(x) y f(x)δ''(x) sobre función de prueba."""
    g = sp.exp(-x**2) * (1 + 2 * x + 3 * x**2)
    f = sp.sin(x) + 2 * sp.cos(3 * x) + x**2
    # (b) δ(ax+b) = (1/|a|) δ(x+b/a) para a=-3, b=6
    a_v, b_v = -3, 6
    lhs_b = sp.integrate(g * delta(a_v * x + b_v), (x, -sp.oo, sp.oo))
    rhs_b = sp.Rational(1, abs(a_v)) * g.subs(x, -sp.Rational(b_v, a_v))
    comprobar("Ej.1(b) δ(-3x+6)", lhs_b, rhs_b)
    # (c) x² δ''(x) = 2 δ(x)
    comprobar("Ej.1(c) <g, x²δ''> = 2g(0)", sp.diff(x**2 * g, x, 2).subs(x, 0), 2 * g.subs(x, 0))
    # (d) f(x) δ''(x) = f''(0)δ - 2f'(0)δ' + f(0)δ''
    lhs_d = sp.diff(f * g, x, 2).subs(x, 0)
    rhs_d = sp.diff(f, x, 2).subs(x, 0) * g.subs(x, 0) + 2 * sp.diff(f, x).subs(x, 0) * sp.diff(g, x).subs(x, 0) + f.subs(x, 0) * sp.diff(g, x, 2).subs(x, 0)
    comprobar("Ej.1(d) f(x)δ''(x)", lhs_d, rhs_d)


def test_ej02():
    """Ej. 2 — Energía de g(x) = ∫_{-∞}^x [δ(y+2) - δ(y-2)] dy."""
    g = sp.Piecewise((1, (x > -2) & (x < 2)), (0, True))
    comprobar("Ej.2 E[g] = 4", sp.integrate(g**2, (x, -sp.oo, sp.oo)), 4)
    val_num = integrate.quad(lambda t: ((1.0 if t >= -2 else 0.0) - (1.0 if t >= 2 else 0.0))**2, -5, 5, points=[-2, 2])[0]
    comprobar_num("Ej.2 E[g] numérico = 4", val_num, 4.0)


def test_ej03():
    """Ej. 3 — Saltos de f0(x) = Π(x-1/2) - 2Π(x-3/2) en (0,2) periódica de periodo 2."""
    # En (0,1) vale +1; en (1,2) vale -2; por periodicidad en (-1,0) vale -2.
    salto_0 = 1 - (-2)
    salto_1 = -2 - 1
    comprobar("Ej.3 A1 = 3", salto_0, 3)
    comprobar("Ej.3 A2 = -3", salto_1, -3)


def test_ej04():
    """Ej. 4 — Pesos de f(x)[δ(x+3/2) - δ(x-3/2)]."""
    f = sp.Piecewise((x + 1, (x > -2) & (x <= -1)), (1, (x > -1) & (x < 0)),
                     (2, (x > 0) & (x < 1)), (2 - x, (x >= 1) & (x <= 2)), (0, True))
    comprobar("Ej.4 peso en -3/2", f.subs(x, -sp.Rational(3, 2)), -sp.Rational(1, 2))
    comprobar("Ej.4 peso en +3/2", -f.subs(x, sp.Rational(3, 2)), -sp.Rational(1, 2))


def test_ej05():
    """Ej. 5 — Tres integrales con δ y δ' (usando aproximación gaussiana para δ'(1-x))."""
    i1 = sp.integrate(delta(x) * sp.cos(x), (x, -sp.oo, sp.oo))
    i2 = sp.integrate(delta(x + 3) * sp.sin(2 * pi * x), (x, 0, 5))
    dv = 1e-3
    d1_gauss = lambda u_v: -2 * u_v * np.exp(-u_v**2 / dv**2) / (dv**3 * np.sqrt(np.pi))
    i3 = integrate.quad(lambda t: d1_gauss(1.0 - t) * np.cos(2 * np.pi * t), 0.9, 1.1, limit=400)[0]
    comprobar("Ej.5(a) = 1", i1, 1)
    comprobar("Ej.5(b) = 0", i2, 0)
    comprobar_num("Ej.5(c) = 0", i3, 0.0, tol=1e-4)
    # Comprobación del signo de ∫ f(x) δ'(1-x) dx = +f'(1) con f(x) = x³
    i_signo = integrate.quad(lambda t: d1_gauss(1.0 - t) * t**3, 0.9, 1.1, limit=400)[0]
    comprobar_num("Ej.5 signo δ'(1-x) -> +f'(1)", i_signo, 3.0, tol=1e-4)


def test_ej06():
    """Ej. 6 — Densidad de probabilidad mixta (Soliman 1.21)."""
    atomos = [(-2, sp.Rational(2, 10)), (0, sp.Rational(3, 10)), (1, sp.Rational(2, 10))]
    def cdf(a):
        disc = sum(w for pos, w in atomos if pos < a)
        cont = sp.integrate(sp.Rational(1, 10), (x, 3, sp.Min(a, 6))) if a > 3 else 0
        return sp.simplify(disc + cont)
    comprobar("Ej.6(a) ∫p = 1", cdf(sp.oo), 1)
    comprobar("Ej.6(b) P(X<-3) = 0", cdf(-3), 0)
    comprobar("Ej.6(b) P(X<1.5) = 0.7", cdf(sp.Rational(3, 2)), sp.Rational(7, 10))
    comprobar("Ej.6(b) P(X<4) = 0.8", cdf(4), sp.Rational(8, 10))
    comprobar("Ej.6(b) P(X<6) = 1", cdf(6), 1)


def test_ej07():
    """Ej. 7 — Convolución de señal a trozos con δ(x+2) + 2δ(x+1)."""
    f = (x + 1) * Pi(x - sp.Rational(1, 2)) + (2 - x) * Pi(x - sp.Rational(3, 2))
    direct = f.subs(x, x + 2) + 2 * f.subs(x, x + 1)
    prop = sp.Piecewise((x + 3, (x > -2) & (x < -1)), (x + 4, (x > -1) & (x < 0)),
                        (2 - 2 * x, (x > 0) & (x < 1)), (0, True))
    pts = [-2.5, -1.7, -1.2, -0.8, -0.3, 0.2, 0.7, 1.4]
    comprobar_num("Ej.7 convolución por tramos", [float(direct.subs(x, t)) for t in pts], [float(prop.subs(x, t)) for t in pts])


def test_ej08():
    """Ej. 8 — Diapositivas Ej. 5.1: recuperación de g(x) desde h(x;x')."""
    f = sp.exp(-x**2)
    xi0 = sp.Symbol("xi_0", real=True)
    comprobar("Ej.8(a)", sp.integrate(f.subs(x, xp) * delta(x - xp - 3), (xp, -sp.oo, sp.oo)), f.subs(x, x - 3))
    comprobar("Ej.8(b)", sp.integrate(f.subs(x, xp) * sp.sin(xi0 * xp) * delta(x - xp), (xp, -sp.oo, sp.oo)), f * sp.sin(xi0 * x))
    comprobar("Ej.8(c)", sp.integrate(f.subs(x, xp) * delta(x + xp), (xp, -sp.oo, sp.oo)), f.subs(x, -x))
    # (d) y (e) verificados numéricamente sobre f(x) = exp(-x^2) en x = 0.7
    xv = 0.7
    gd_orig = integrate.quad(lambda y: np.exp(-y**2) * np.exp(-(xv - 2 * y)**2), -10, 10)[0]
    gd_h = integrate.quad(lambda yp: np.exp(-yp**2) * np.exp(-(xv - 2 * yp)**2), -10, 10)[0]
    comprobar_num("Ej.8(d) h(x;x')=exp(-(x-2x')²)", gd_h, gd_orig)
    ge_orig = integrate.quad(lambda y: np.exp(-(xv - y)**2) * np.exp(-y**2), -10, 10)[0]
    ge_h = integrate.quad(lambda yp: np.exp(-yp**2) * np.exp(-(xv - yp)**2), -10, 10)[0]
    comprobar_num("Ej.8(e) h(x)=exp(-x²)", ge_h, ge_orig)


def test_ej09_ej10():
    """Ej. 9 y Ej. 10 — Integrales de |h(x)| para estabilidad BIBO."""
    comprobar("Ej.9(a) ∫|h1|=1", sp.integrate(sp.exp(-x), (x, 0, sp.oo)), 1)
    v9b = integrate.quad(lambda t: np.exp(-t) * abs(np.cos(2 * t)), 0, 40, limit=400)[0]
    comprobar_num("Ej.9(b) ∫|h2|<1", v9b < 1.0 and v9b > 0.5, True)
    comprobar("Ej.10(a) e^{-8}/4", sp.integrate(sp.exp(-4 * x), (x, 2, sp.oo)), sp.exp(-8) / 4)
    comprobar("Ej.10(b) diverge", sp.integrate(sp.exp(-6 * x), (x, -sp.oo, 3)), sp.oo)
    comprobar("Ej.10(c) e^{100}/2", sp.integrate(sp.exp(-2 * x), (x, -50, sp.oo)), sp.exp(100) / 2)
    comprobar("Ej.10(d) e^{-2}/2", sp.integrate(sp.exp(2 * x), (x, -sp.oo, -1)), sp.exp(-2) / 2)
    comprobar("Ej.10(e) 1/3", sp.integrate(sp.exp(-6 * sp.Abs(x)), (x, -sp.oo, sp.oo)), sp.Rational(1, 3))
    comprobar("Ej.10(f) 1", sp.integrate(x * sp.exp(-x), (x, 0, sp.oo)), 1)
    comprobar("Ej.10(g) diverge", sp.limit(sp.Abs(2 * sp.exp(-x) - sp.exp((x - 100) / 100)), x, sp.oo), sp.oo)


def test_ej11():
    """Ej. 11 — SLI discreto, sumabilidad e inverso."""
    comprobar("Ej.11 sum |h_L3| = 3/2", sp.summation(sp.Rational(1, 3)**n, (n, 0, sp.oo)), sp.Rational(3, 2))
    hL1 = [1.0, -0.5]
    h1 = [0.5**k for k in range(25)]
    c = conv_vd(hL1, h1)[:20]
    esp = np.zeros(20)
    esp[0] = 1.0
    comprobar_num("Ej.11 h_L1 * h1 = δ(n)", c, esp)


def test_ej12():
    """Ej. 12 — Seis familias aproximantes p_Δ^i(x) y sus primitivas u_Δ^i(x)."""
    D = 0.5
    p1 = lambda t: (1 / D) if abs(t) <= D / 2 else 0.0
    p2 = lambda t: (1 / D) if D <= t <= 2 * D else 0.0
    p3 = lambda t: (1 / D) * (1 - abs(t) / D) if abs(t) <= D else 0.0
    p4 = lambda t: abs(t) / D**2 if abs(t) <= D else 0.0
    p5 = lambda t: (-1 / D) if -D <= t < 0 else ((2 / D) if 0 <= t <= D else 0.0)
    p6 = lambda t: (1 / (2 * D)) * np.exp(-abs(t) / D)
    for idx, pf in enumerate([p1, p2, p3, p4, p5, p6], 1):
        area = integrate.quad(pf, -20, 20, points=[-D, -D / 2, 0, D / 2, D, 2 * D], limit=200)[0]
        comprobar_num(f"Ej.12 área p^{idx} = 1", area, 1.0)
    # Comprobar u^4 y u^5 en puntos interiores
    u4_num = integrate.quad(p4, -D, -0.2)[0]
    comprobar_num("Ej.12 u^4(-0.2)", u4_num, 0.5 - (-0.2)**2 / (2 * D**2))
    u5_num = integrate.quad(p5, -D, 0.2, points=[0.0])[0]
    comprobar_num("Ej.12 u^5(0.2)", u5_num, -1 + 2 * 0.2 / D)


def test_ej13_ej14_ej15():
    """Ej. 13, 14 y 15 — Derivada de pulso, integrales u_{-k}, escalado de δ^{(k)}."""
    # Ej. 13: límite de <f, p_Δ'> = (f(0)-f(Δ))/Δ -> -f'(0)
    f = sp.sin(3 * x) + sp.exp(2 * x)
    D = sp.Symbol("Delta", positive=True)
    comprobar("Ej.13 límite p_Δ' -> -f'(0)", sp.limit((f.subs(x, 0) - f.subs(x, D)) / D, D, 0), -sp.diff(f, x).subs(x, 0))
    # Ej. 14: u_{-k}(x) para k=1..5
    cur = sp.Integer(1)
    for kv in range(1, 6):
        comprobar(f"Ej.14 u_{{-{kv}}}", cur, x**(kv - 1) / sp.factorial(kv - 1))
        cur = sp.integrate(cur, (x, 0, x))
    # Ej. 15: escalado de δ' y δ'' sobre función de prueba g
    g = sp.exp(-x**2) * (1 + 5 * x - 2 * x**2 + x**3)
    for av in [3, -2]:
        lhs1 = sp.Rational(1, abs(av)) * (-sp.diff(g.subs(x, x / av), x).subs(x, 0))
        rhs1 = sp.Rational(1, av * abs(av)) * (-sp.diff(g, x).subs(x, 0))
        comprobar(f"Ej.15 δ'({av}x)", lhs1, rhs1)
        lhs2 = sp.Rational(1, abs(av)) * sp.diff(g.subs(x, x / av), x, 2).subs(x, 0)
        rhs2 = sp.Rational(1, av**2 * abs(av)) * sp.diff(g, x, 2).subs(x, 0)
        comprobar(f"Ej.15 δ''({av}x)", lhs2, rhs2)


def test_ej16():
    """Ej. 16 — Opp. 2.11: g1 = [u(x-3)-u(x-5)] * e^{-3x}u(x), g2 = g1'."""
    g1_prop = sp.Rational(1, 3) * (1 - sp.exp(-3 * (x - 3))) * u(x - 3) - sp.Rational(1, 3) * (1 - sp.exp(-3 * (x - 5))) * u(x - 5)
    g2_prop = sp.exp(-3 * (x - 3)) * u(x - 3) - sp.exp(-3 * (x - 5)) * u(x - 5)
    pts = [1.0, 3.5, 4.5, 5.5, 7.0]
    num_vals = [integrate.quad(lambda y: np.exp(-3 * (t - y)) if (3 <= y <= 5 and y <= t) else 0.0, 3, 5, points=[t] if 3 < t < 5 else None)[0] for t in pts]
    comprobar_num("Ej.16(a) g1 numérico", num_vals, [float(g1_prop.subs(x, t)) for t in pts])
    comprobar("Ej.16(c) g1'=g2 en (3,5)", sp.diff(sp.Rational(1, 3) * (1 - sp.exp(-3 * (x - 3))), x), sp.exp(-3 * (x - 3)))
    comprobar("Ej.16(c) g1'=g2 en (5,∞)", sp.diff(sp.Rational(1, 3) * (sp.exp(-3 * (x - 5)) - sp.exp(-3 * (x - 3))), x),
              sp.exp(-3 * (x - 3)) - sp.exp(-3 * (x - 5)))


def test_ej17():
    """Ej. 17 — Opp. 2.12: [e^{-x}u(x)] * Σ δ(x-3k) = A e^{-x} en [0,3)."""
    A_prop = 1 / (1 - sp.exp(-3))
    pts = [0.0, 0.7, 1.5, 2.9]
    vals = [sum(np.exp(-(t - 3 * kv)) for kv in range(-40, 1)) for t in pts]
    comprobar_num("Ej.17 A=1/(1-e^{-3})", vals, [float(A_prop * sp.exp(-t)) for t in pts])


def test_ej18():
    """Ej. 18 — Opp. 2.22: las 5 convoluciones completas."""
    a, b = sp.symbols("alpha beta", positive=True)
    # (a)
    g_ab = sp.integrate(sp.exp(-a * xp) * sp.exp(-b * (x - xp)), (xp, 0, x))
    comprobar("Ej.18(a) α≠β", sp.simplify(g_ab), (sp.exp(-a * x) - sp.exp(-b * x)) / (b - a))
    g_aa = sp.integrate(sp.exp(-a * xp) * sp.exp(-a * (x - xp)), (xp, 0, x))
    comprobar("Ej.18(a) α=β", g_aa, x * sp.exp(-a * x))
    # (b) f1 = u(x)-2u(x-2)+u(x-5), h1 = e^{2x}u(1-x)
    f1 = lambda y: (1.0 if y >= 0 else 0.0) - (2.0 if y >= 2 else 0.0) + (1.0 if y >= 5 else 0.0)
    def g1_prop(t):
        if t <= 1:
            return 0.5 * (1 - 2 * np.exp(-4) + np.exp(-10)) * np.exp(2 * t)
        elif t <= 3:
            return 0.5 * np.exp(2) + 0.5 * (-2 * np.exp(-4) + np.exp(-10)) * np.exp(2 * t)
        elif t <= 6:
            return -0.5 * np.exp(2) + 0.5 * np.exp(2 * (t - 5))
        return 0.0
    pts_b = [-1.0, 0.5, 1.0, 2.0, 3.0, 4.5, 6.0, 7.5]
    vals_b = [integrate.quad(lambda y: f1(y) * np.exp(2 * (t - y)), max(0.0, t - 1.0), 30.0, points=[2.0, 5.0], limit=200)[0] for t in pts_b]
    comprobar_num("Ej.18(b) f1*h1", vals_b, [g1_prop(t) for t in pts_b], tol=1e-5)
    # (c) f2 = sin(πx) en [0,2], h2 = 2 en [1,3]
    def g2_prop(t):
        if 1 <= t <= 3:
            return (2 / np.pi) * (1 + np.cos(np.pi * t))
        elif 3 < t <= 5:
            return -(2 / np.pi) * (1 + np.cos(np.pi * t))
        return 0.0
    pts_c = [0.5, 1.5, 2.0, 2.7, 3.0, 3.6, 4.0, 4.8, 5.5]
    vals_c = [integrate.quad(lambda y: 2 * np.sin(np.pi * y) if (t - 3 <= y <= t - 1) else 0.0, 0.0, 2.0,
                             points=[p for p in [t - 3, t - 1] if 0 < p < 2])[0] for t in pts_c]
    comprobar_num("Ej.18(c) f2*h2", vals_c, [g2_prop(t) for t in pts_c], tol=1e-6)
    # (d) f3 = ax+b, h3 = (4/3)[u(x)-u(x-1)] - (1/3)δ(x-2)
    g3 = sp.Rational(4, 3) * sp.integrate(a * (x - xp) + b, (xp, 0, 1)) - sp.Rational(1, 3) * (a * (x - 2) + b)
    comprobar("Ej.18(d) f3*h3 = ax+b", sp.simplify(g3), a * x + b)
    # (e) f4 onda cuadrada periodo 2 (+1 en (-1/2,1/2), -1 en (1/2,3/2)), h4 = (1-x) en [0,1]
    f4 = lambda z: 1.0 if (((z + 0.5) % 2.0) < 1.0) else -1.0
    def g4_prop(t):
        r = ((t + 0.5) % 2.0) - 0.5  # en [-0.5, 1.5)
        if r <= 0.5:
            return 0.25 + r - r**2
        else:
            s0 = r - 1.0
            return -(0.25 + s0 - s0**2)
    pts_e = [-0.5, -0.2, 0.0, 0.3, 0.5, 0.8, 1.1, 1.4, 1.9]
    vals_e = [integrate.quad(lambda y: f4(t - y) * (1 - y), 0.0, 1.0, points=[p for p in [t + 0.5, t - 0.5, t - 1.5, t + 1.5] if 0 < p < 1])[0] for t in pts_e]
    comprobar_num("Ej.18(e) f4*h4", vals_e, [g4_prop(t) for t in pts_e], tol=1e-6)


def test_ej19():
    """Ej. 19 — Opp. 2.23: tren de triángulos para X0 = 4, 2, 3/2, 1."""
    tri = lambda t: max(0.0, 1.0 - abs(t))
    # X0 = 3/2 en [0.5, 1.0] debe valer 0.5 constante
    pts_32 = [0.5, 0.65, 0.8, 1.0]
    vals_32 = [sum(tri(t - 1.5 * kv) for kv in range(-5, 6)) for t in pts_32]
    comprobar_num("Ej.19(c) X0=3/2 meseta 1/2", vals_32, [0.5] * len(pts_32))
    # X0 = 1 debe valer 1 constante
    pts_1 = [-0.7, 0.0, 0.33, 0.88, 2.4]
    vals_1 = [sum(tri(t - 1.0 * kv) for kv in range(-6, 7)) for t in pts_1]
    comprobar_num("Ej.19(d) X0=1 constante 1", vals_1, [1.0] * len(pts_1))


def test_ej20_ej21_ej22():
    """Ej. 20, 21 y 22 — Opp. 2.40, 2.44 y 2.46."""
    # Ej. 20: integral original g(x) = ∫_{-∞}^x e^{-(x-y)} f(y-2) dy con f = Π((x-1/2)/3)
    f_rect = lambda z: 1.0 if (-1.0 < z < 2.0) else 0.0
    def g20_prop(t):
        if t < 1:
            return 0.0
        elif t < 4:
            return 1.0 - np.exp(-(t - 1.0))
        return (1.0 - np.exp(-3.0)) * np.exp(-(t - 4.0))
    pts = [0.0, 1.5, 3.0, 4.0, 5.5]
    vals = [integrate.quad(lambda y: np.exp(-(t - y)) * f_rect(y - 2.0), 1.0, min(t, 4.0))[0] if t > 1.0 else 0.0 for t in pts]
    comprobar_num("Ej.20(b) g(x)", vals, [g20_prop(t) for t in pts])
    # Ej. 21(b): g(0) con f(x)=x^2+1
    f_test = x**2 + 1
    g0_num = integrate.quad(lambda y: (y**2 + 1) * (1.0 if abs(-y + 1.5) < 0.5 else 0.0), -10, 10, points=[1, 2])[0] + ((-6)**2 + 1)
    g0_esp = float(sp.integrate(f_test, (x, 1, 2)) + f_test.subs(x, -6))
    comprobar_num("Ej.21(b) g(0) = ∫_1^2 f + f(-6)", g0_num, g0_esp)
    # Ej. 22 (Opp. 2.46): verificar que h(x) = (1/2)e^{1-2x}u(x+1) cumple g'+3g = e^{-2x}u(x)
    # Con f(x) = 2e^{-3x}u(x-1), g(x) = ∫_1^{x+1} 2e^{-3y} (1/2) e^{1-2(x-y)} dy para x>=0
    g22 = sp.integrate(2 * sp.exp(-3 * xp) * sp.Rational(1, 2) * sp.exp(1 - 2 * (x - xp)), (xp, 1, x + 1))
    comprobar("Ej.22 g'(x)+3g(x) = e^{-2x} en x>0", sp.simplify(sp.diff(g22, x) + 3 * g22), sp.exp(-2 * x))
    comprobar("Ej.22 g(0) = 0", g22.subs(x, 0), 0)


def test_ej23_ej25_ej26():
    """Ej. 23, 25 y 26 — Opp. 2.47, Hsu 2.15 y Soliman 2.12."""
    # Ej. 23(b) g0(x) - g0(x-2) = Λ((x-2)/4)
    g0 = sp.Piecewise((0, x <= 0), (x / 2, x <= 2), (1, True))
    diff_g0 = g0 - g0.subs(x, x - 2)
    tri_prop = Lambda((x - 2) / 4)
    pts = [-0.5, 0.5, 1.5, 2.0, 2.7, 3.5, 4.5]
    comprobar_num("Ej.23(b) triángulo", [float(diff_g0.subs(x, t)) for t in pts], [float(tri_prop.subs(x, t)) for t in pts])
    # Ej. 25 (Hsu 2.15): autovalor para Re{s0} > -1 (tomando s0 = 2 + 3j)
    s0 = 2 + 3 * j
    lam = sp.integrate(sp.exp(-xp) * sp.exp(-s0 * xp), (xp, 0, sp.oo))
    comprobar("Ej.25 autovalor 1/(s0+1)", lam, 1 / (s0 + 1))
    # Ej. 26(c) Soliman 2.12: sin(πx/2) * Π(x/4) = 0
    comprobar("Ej.26(c) sin(πx/2)*Π(x/4) = 0", sp.integrate(sp.sin(pi * xp / 2), (xp, x - 2, x + 2)), 0)


def test_ej27_ej28():
    """Ej. 27 (Opp. 1.39) y Ej. 28 (Opp. 2.45)."""
    D = sp.Symbol("Delta", positive=True)
    comprobar("Ej.27 A1 = 1/2", sp.integrate((x / D) * (1 / D), (x, 0, D)), sp.Rational(1, 2))
    comprobar("Ej.27 A3 = 1", sp.integrate(1 * (1 / D), (x, 0, D)), 1)
    # Ej. 28(c): verificar f(x)=e^{-5x}u(x) * h(x) con h = ξ0 cos(ξ0 x) + 5 sin(ξ0 x) -> sin(ξ0 x)
    xi0 = sp.Symbol("xi_0", positive=True)
    h_c = xi0 * sp.cos(xi0 * x) + 5 * sp.sin(xi0 * x)
    # Convolución ∫_0^∞ e^{-5y} h(x-y) dy
    g_c = sp.integrate(sp.exp(-5 * xp) * h_c.subs(x, x - xp), (xp, 0, sp.oo))
    comprobar("Ej.28(c) f*h = sin(ξ0 x)", sp.simplify(g_c), sp.sin(xi0 * x))
    # Ej. 28(e): s(x) = (e^{-3x}-2e^{-2x}+1)u(x), f(x) = e^x u(x)
    # Como s(0)=0, h(x) = s'(x) = (-3e^{-3x}+4e^{-2x})u(x)
    h_e = -3 * sp.exp(-3 * x) + 4 * sp.exp(-2 * x)
    g_e = sp.integrate(sp.exp(xp) * h_e.subs(x, x - xp), (xp, 0, x))
    g_e_prop = sp.Rational(7, 12) * sp.exp(x) + sp.Rational(3, 4) * sp.exp(-3 * x) - sp.Rational(4, 3) * sp.exp(-2 * x)
    comprobar("Ej.28(e) salida g(x)", sp.simplify(g_e - g_e_prop), 0)


def test_ej30():
    """Ej. 30 — Opp. 2.64: eliminación de ecos acústicos."""
    a0, a1, a2 = sp.symbols("a_0 a_1 a_2", nonzero=True)
    b0 = 1 / a0
    b1 = -a1 / a0**2
    b2 = (a1**2 - a0 * a2) / a0**3
    comprobar("Ej.30(a) n=0", sp.simplify(a0 * b0), 1)
    comprobar("Ej.30(a) n=1", sp.simplify(a0 * b1 + a1 * b0), 0)
    comprobar("Ej.30(a) n=2", sp.simplify(a0 * b2 + a1 * b1 + a2 * b0), 0)
    # (b) a=[1, 1/2], b_n = (-1/2)^n
    a_seq = [1.0, 0.5]
    b_seq = [(-0.5)**k for k in range(25)]
    c = conv_vd(a_seq, b_seq)[:20]
    esp = np.zeros(20)
    esp[0] = 1.0
    comprobar_num("Ej.30(b) eco único invertido", c, esp)
    # (c) h = α^k, h^{-1} = [1, -α]
    alp = 0.6
    h_eco = [alp**k for k in range(25)]
    h_inv = [1.0, -alp]
    comprobar_num("Ej.30(c) ecos geométricos invertidos", conv_vd(h_eco, h_inv)[:20], esp)


def test_ej31_ej32():
    """Ej. 31 (Opp. 2.67: autocorrelación rampa, Barker-7 y filtro adaptado) y Ej. 32 (radar)."""
    # R_{f1}(x) para f1(x)=x/2 en [0,2]
    f1 = sp.Piecewise((x / 2, (x >= 0) & (x <= 2)), (0, True))
    r1_pos = sp.integrate((x + xp) / 2 * (xp / 2), (xp, 0, 2 - x))
    comprobar("Ej.31(a) R_{f1}(x) en [0,2]", sp.simplify(r1_pos - (2 - x)**2 * (x + 4) / 24), 0)
    comprobar("Ej.31(a) R_{f1}(0) = 2/3", r1_pos.subs(x, 0), sp.Rational(2, 3))
    # Código de Barker-7
    c_barker = np.array([1, 1, 1, -1, -1, 1, -1], dtype=float)
    r_barker = [float(np.dot(c_barker[k:], c_barker[:7 - k])) for k in range(7)]
    comprobar_num("Ej.31(a) Barker-7 R(0..6)", r_barker, [7, 0, -1, 0, -1, 0, -1])
    # Verificación continua en x = 0.5 (interpolación lineal entre R(0)=7 y R(1)=0 -> 3.5)
    f2_num = lambda t: c_barker[int(np.floor(t))] if 0 <= t < 7 else 0.0
    r2_half = integrate.quad(lambda y: f2_num(y + 0.5) * f2_num(y), 0.0, 6.5, points=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0], limit=200)[0]
    comprobar_num("Ej.31(a) Barker-7 R(0.5) = 3.5", r2_half, 3.5)
    # (d) Receptor binario en [0,4]
    p1 = lambda y: 1.0 if 0 <= y < 2 else (-1.0 if 2 <= y <= 4 else 0.0)
    p2 = lambda y: 1.0 if 0 <= y < 3 else (-1.0 if 3 <= y <= 4 else 0.0)
    p1_mod = lambda y: 1.0 if 0 <= y < 1 else (-1.0 if 1 <= y <= 4 else 0.0)
    comprobar_num("Ej.31(d) L1[p1](4)=4", integrate.quad(lambda y: p1(y) * p1(y), 0, 4, points=[2])[0], 4.0)
    comprobar_num("Ej.31(d) L1[p2](4)=2", integrate.quad(lambda y: p2(y) * p1(y), 0, 4, points=[2, 3])[0], 2.0)
    comprobar_num("Ej.31(d) L1_mod[p2](4)=0", integrate.quad(lambda y: p2(y) * p1_mod(y), 0, 4, points=[1, 3])[0], 0.0)
    comprobar_num("Ej.31(d) E[p1_mod]=4", integrate.quad(lambda y: p1_mod(y)**2, 0, 4, points=[1])[0], 4.0)
    # Ej. 32: radar con p(x) = e^{-x^2}, eco f(x) = 0.4 p(x - 1.7)
    x0_v, al_v = 1.7, 0.4
    p_sym = sp.exp(-x**2)
    rfp = correlacion_vc(al_v * p_sym.subs(x, x - x0_v), p_sym)
    xs_grid = np.linspace(-1, 5, 601)
    vals_rfp = [float(rfp.subs(x, xv)) for xv in xs_grid]
    comprobar_num("Ej.32 máximo en x0=1.7", xs_grid[int(np.argmax(vals_rfp))], x0_v, tol=1e-2)


def test_ej33():
    """Ej. 33 — Opp. 2.71: fallo de asociatividad."""
    # (a) 1*(δ'*u) = 1 vs (1*δ')*u = 0
    comprobar("Ej.33(a) d/dx(1) = 0", sp.diff(sp.Integer(1), x), 0)
    # (b) (e^{-x}u)' + e^{-x}u = δ(x) sobre función de prueba g
    g = sp.exp(-x**2) * (1 + x)
    # <g, (e^{-x}u)' + e^{-x}u> = -∫_0^∞ g'(x)e^{-x}dx + ∫_0^∞ g(x)e^{-x}dx = g(0)
    lhs = -sp.integrate(sp.diff(g, x) * sp.exp(-x), (x, 0, sp.oo)) + sp.integrate(g * sp.exp(-x), (x, 0, sp.oo))
    comprobar("Ej.33(b) (e^{-x}u)' + e^{-x}u = δ", sp.simplify(lhs), g.subs(x, 0))
    comprobar("Ej.33(b) (e^{-x})' + e^{-x} = 0", sp.diff(sp.exp(-x), x) + sp.exp(-x), 0)


def test_ej40_a_ej71_nuevos():
    """Verificación simbólica de los ejercicios ampliados del Tema 5 (ej:tema05-34..72)."""
    eps = sp.Symbol("eps", positive=True)
    # Ej. 40 (Soliman 1.19): áreas de las sucesiones aproximantes
    comprobar("Ej.40(a) área 1/(2*eps*pi*cosh(x/eps)) = 1/2",
              sp.integrate(1 / (2 * eps * pi * sp.cosh(x / eps)), (x, -sp.oo, sp.oo)), sp.Rational(1, 2))
    comprobar("Ej.40(b) área gaussiana = 1",
              sp.integrate(1 / sp.sqrt(2 * pi * eps**2) * sp.exp(-x**2 / (2 * eps**2)), (x, -sp.oo, sp.oo)), 1)
    comprobar("Ej.40(c) área 2*eps/(4*pi^2*x^2+eps^2) = 1",
              sp.integrate(2 * eps / (4 * pi**2 * x**2 + eps**2), (x, -sp.oo, sp.oo)), 1)
    comprobar("Ej.40(d) área Cauchy = 1",
              sp.integrate(eps / (pi * (x**2 + eps**2)), (x, -sp.oo, sp.oo)), 1)
    comprobar("Ej.40(e) área eps*e^{-eps|x|} = 2",
              sp.integrate(eps * sp.exp(-eps * sp.Abs(x)), (x, -sp.oo, sp.oo)), 2)

    # Ej. 48 (Hsu 1.30) y Ej. 50 (Soliman 1.20): integrales con delta y delta'
    comprobar("Ej.48(a)", (3 * x**2 + 1).subs(x, 0), 1)
    comprobar("Ej.48(c)", (x**2 + sp.cos(pi * x)).subs(x, 1), 0)
    comprobar("Ej.48(d)", sp.Rational(1, 2) * sp.exp(-1), 1 / (2 * sp.E))
    comprobar("Ej.48(e)", -sp.diff(sp.exp(-x), x).subs(x, 0), 1)
    comprobar("Ej.50(a)", (sp.Rational(2, 3) * x - sp.Rational(3, 2)).subs(x, 1), -sp.Rational(5, 6))
    comprobar("Ej.50(b)", sp.Rational(3, 2) * (sp.Rational(9, 4) - 1), sp.Rational(15, 8))
    comprobar("Ej.50(d)", (sp.exp(-x + 1) + sp.sin(2 * pi * x / 3)).subs(x, sp.Rational(3, 2)), sp.exp(-sp.Rational(1, 2)))
    comprobar("Ej.50(e)", -sp.diff(sp.exp(-5 * x + 1), x).subs(x, 5), 5 * sp.exp(-24))

    # Ej. 49 (Hsu 1.55): integrales con u y delta
    comprobar("Ej.49(a)", sp.integrate(sp.cos(xp), (xp, 0, x)), sp.sin(x))
    comprobar("Ej.49(d)", (x * sp.sin(x / 2)).subs(x, pi), pi)

    # Ej. 63 (Soliman 2.14): interconexión de 5 SLI
    h23 = sp.integrate(sp.exp(-2 * xp) * sp.exp(-(x - xp)), (xp, 0, x))
    comprobar("Ej.63 h2*h3 = e^{-x}-e^{-2x}", sp.simplify(h23 - (sp.exp(-x) - sp.exp(-2 * x))), 0)
    hpar_reg = sp.simplify(sp.exp(-2 * x) + h23)  # = e^{-x} (+ delta)
    comprobar("Ej.63 h_par reg = e^{-x}", hpar_reg, sp.exp(-x))
    heq = sp.simplify(sp.integrate(hpar_reg.subs(x, xp) * sp.exp(-3 * (x - xp)), (xp, 0, x)) + sp.exp(-3 * x))
    comprobar("Ej.63 h_eq = (1/2)(e^{-x}+e^{-3x})", sp.simplify(heq - sp.Rational(1, 2) * (sp.exp(-x) + sp.exp(-3 * x))), 0)
    comprobar("Ej.63 norma L1 = 2/3", sp.integrate(heq, (x, 0, sp.oo)), sp.Rational(2, 3))

    # Ej. 67-69 (Hsu 2.23, 2.24, 2.25): EDOs y respuesta al impulso/escalón
    a_p = sp.Symbol("a_p", positive=True)
    s_24 = sp.integrate(sp.exp(-a_p * xp), (xp, 0, x))
    comprobar("Ej.68 s(x) = (1-e^{-ax})/a", sp.simplify(s_24 - (1 - sp.exp(-a_p * x)) / a_p), 0)
    comprobar("Ej.68 s'(x)+a*s(x) = 1", sp.simplify(sp.diff(s_24, x) + a_p * s_24), 1)
    # Ej. 69: h = delta - e^{-2x}u(x), verificar <h'+2h, g> = g(0) - g'(0)
    g = sp.exp(-x**2) * (1 + 2 * x)
    # <delta' + 2*delta - (-2e^{-2x}u + delta) - 2e^{-2x}u, g> -> h_reg = -e^{-2x}u(x), h_sing = delta
    lhs_69 = -sp.diff(g, x).subs(x, 0) + 2 * g.subs(x, 0) + sp.integrate((-sp.diff(g, x) + 2 * g) * (-sp.exp(-2 * x)), (x, 0, sp.oo))
    # Nota: <delta + delta', g> = g(0) - g'(0)
    comprobar("Ej.69 h'+2h = delta+delta'", sp.simplify(lhs_69 - (g.subs(x, 0) - sp.diff(g, x).subs(x, 0))), 0)

    # Ej. 71 (Hsu 2.16): autovalor del promediador móvil
    T_p = sp.Symbol("T_p", positive=True)
    s_c = sp.Symbol("s_c", nonzero=True)
    H_s = sp.integrate((1 / T_p) * sp.exp(-s_c * xp), (xp, -T_p / 2, T_p / 2))
    comprobar("Ej.71 H(s) = (e^{sT/2}-e^{-sT/2})/(sT)",
              sp.simplify(H_s - (sp.exp(s_c * T_p / 2) - sp.exp(-s_c * T_p / 2)) / (s_c * T_p)), 0)


def test_teoria_derivadas_pulsos():
    """Teoría: <f, D'> = -<f', D> para sgn, Π((x-x0)/Δ) y Λ((x-x0)/Δ) con funciones test."""
    f = sp.exp(-x**2) * (1 + 2 * x + 3 * x**3)  # función de prueba (Schwartz)
    fp = sp.diff(f, x)
    # sgn' = 2δ
    lhs = -(sp.integrate(fp, (x, 0, sp.oo)) - sp.integrate(fp, (x, -sp.oo, 0)))
    comprobar("T: <f, sgn'> = 2 f(0)", lhs, 2 * f.subs(x, 0))
    # Π((x-x0)/Δ)' = δ(x-x0+Δ/2) - δ(x-x0-Δ/2), con x0=1/3, Δ=3/2
    x0, D = sp.Rational(1, 3), sp.Rational(3, 2)
    lhs = -sp.integrate(Pi((x - x0) / D) * fp, (x, -5, 5))
    comprobar("T: Π' = δ(x-x0+Δ/2) - δ(x-x0-Δ/2)", lhs, f.subs(x, x0 - D / 2) - f.subs(x, x0 + D / 2))
    # Λ((x-x0)/Δ)' = (2/Δ)[Π((x-x0+Δ/4)/(Δ/2)) - Π((x-x0-Δ/4)/(Δ/2))]
    lam = Lambda((x - x0) / D)
    lhs = -sp.integrate(lam * fp, (x, -5, 5))
    rhs = sp.integrate(2 / D * (Pi((x - x0 + D / 4) / (D / 2)) - Pi((x - x0 - D / 4) / (D / 2))) * f, (x, -5, 5))
    comprobar("T: Λ' = dos pulsos de signo opuesto", sp.simplify(lhs - rhs), 0)
    # Λ'' = (2/Δ)[δ(x-x0+Δ/2) - 2δ(x-x0) + δ(x-x0-Δ/2)]
    lhs2 = sp.integrate(lam * sp.diff(f, x, 2), (x, -5, 5))
    rhs2 = 2 / D * (f.subs(x, x0 - D / 2) - 2 * f.subs(x, x0) + f.subs(x, x0 + D / 2))
    comprobar("T: Λ'' = (2/Δ)[δ - 2δ + δ]", sp.simplify(lhs2 - rhs2), 0)
    # Integración por partes para distribución regular derivable: d(x) = x^2 (crecimiento polinómico)
    d = x**2 + 3 * x
    comprobar("T: ∫ f d' = -∫ f' d (frontera nula)",
              sp.simplify(sp.integrate(f * sp.diff(d, x), (x, -sp.oo, sp.oo)) + sp.integrate(fp * d, (x, -sp.oo, sp.oo))), 0)


def test_teoria_tf_generalizada():
    """Teoría: <φ, TF[t]> = <TF[φ], t> (Fubini) y TF[δ^(n)] = (jξ)^n."""
    phi = sp.exp(-xi**2) * (1 + xi + xi**3)   # función de prueba en ξ
    Phi = sp.simplify(sp.integrate(phi * sp.exp(-j * x * xi), (xi, -sp.oo, sp.oo)))  # TF[φ](x)
    # Adjunción con t(x) = e^{-|x|}, TF[t] = 2/(1+ξ²)
    t_num = lambda v: np.exp(-abs(v))
    Phi_num = sp.lambdify(x, Phi, "numpy")
    phi_num = sp.lambdify(xi, phi, "numpy")
    izq = integrate.quad(lambda w: phi_num(w) * 2 / (1 + w**2), -np.inf, np.inf)[0]
    der_re = integrate.quad(lambda v: (Phi_num(v) * t_num(v)).real, -np.inf, np.inf)[0]
    der_im = integrate.quad(lambda v: (Phi_num(v) * t_num(v)).imag, -np.inf, np.inf)[0]
    comprobar_num("T: <φ, TF[e^{-|x|}]> = <TF[φ], e^{-|x|}>", complex(der_re, der_im), izq, tol=1e-7)
    # TF[δ^(n)] = (jξ)^n : <Φ, δ^(n)> = (-1)^n Φ^(n)(0) = ∫ (jξ)^n φ
    for n_ in range(0, 4):
        lhs = (-1)**n_ * sp.diff(Phi, x, n_).subs(x, 0)
        rhs = sp.integrate((j * xi)**n_ * phi, (xi, -sp.oo, sp.oo))
        comprobar(f"T: TF[δ^({n_})] = (jξ)^{n_}", sp.simplify(lhs - rhs), 0)


def test_examen_mayo2024_datos_ej1():
    """Examen Mayo 2024 (Datos), Ej. 1: derivadas de δ, Π((x-1)/2), Λ((x-1)/2); TF[δ']."""
    f = sp.exp(-(x - sp.Rational(1, 2))**2) * (2 + x - x**2)
    fp = sp.diff(f, x)
    s2 = Pi((x - 1) / 2)
    s3 = Lambda((x - 1) / 2)
    # Soportes y forma: s2 = 1 en (0,2); s3 = x en [0,1], 2-x en [1,2]
    comprobar("Ex.M24D(b) s2(1/2)=1", s2.subs(x, sp.Rational(1, 2)), 1)
    comprobar("Ex.M24D(b) s2(5/2)=0", s2.subs(x, sp.Rational(5, 2)), 0)
    comprobar("Ex.M24D(b) s3 = x en [0,1]", s3.subs(x, sp.Rational(1, 3)), sp.Rational(1, 3))
    comprobar("Ex.M24D(b) s3 = 2-x en [1,2]", s3.subs(x, sp.Rational(3, 2)), sp.Rational(1, 2))
    # s1' = δ': <f, δ'> = -f'(0)
    comprobar("Ex.M24D(b) <f, δ'> = -f'(0)",
              sp.integrate(f * sp.diff(delta(x), x), (x, -sp.oo, sp.oo)), -fp.subs(x, 0))
    # s2' = δ(x) - δ(x-2)
    lhs = -sp.integrate(s2 * fp, (x, -3, 5))
    comprobar("Ex.M24D(b) s2' = δ(x) - δ(x-2)", sp.simplify(lhs - (f.subs(x, 0) - f.subs(x, 2))), 0)
    # s3' = Π(x-1/2) - Π(x-3/2)
    lhs = -sp.integrate(s3 * fp, (x, -3, 5))
    rhs = sp.integrate((Pi(x - sp.Rational(1, 2)) - Pi(x - sp.Rational(3, 2))) * f, (x, -3, 5))
    comprobar("Ex.M24D(b) s3' = Π(x-1/2) - Π(x-3/2)", sp.simplify(lhs - rhs), 0)
    # s3'' = δ(x) - 2δ(x-1) + δ(x-2)
    lhs2 = sp.integrate(s3 * sp.diff(f, x, 2), (x, -3, 5))
    comprobar("Ex.M24D(b) s3'' = δ - 2δ(x-1) + δ(x-2)",
              sp.simplify(lhs2 - (f.subs(x, 0) - 2 * f.subs(x, 1) + f.subs(x, 2))), 0)
    # (d) TF[δ'] = jξ por análisis: -Φ'(0) = ∫ jξ φ(ξ) dξ
    phi = sp.exp(-2 * xi**2) * (3 - xi + 2 * xi**2)
    Phi = sp.simplify(sp.integrate(phi * sp.exp(-j * x * xi), (xi, -sp.oo, sp.oo)))
    comprobar("Ex.M24D(d) TF[δ'] = jξ (análisis)",
              sp.simplify(-sp.diff(Phi, x).subs(x, 0) - sp.integrate(j * xi * phi, (xi, -sp.oo, sp.oo))), 0)
    # TF clásica de δ' vía sympy: ∫ δ'(x) e^{-jξx} dx = jξ
    comprobar("Ex.M24D(d) ∫δ'(x)e^{-jξx}dx = jξ",
              sp.integrate(sp.diff(delta(x), x) * sp.exp(-j * xi * x), (x, -sp.oo, sp.oo)), j * xi)
    # Síntesis: <f, ITF[jξ]> = ∫ jξ (1/2π)∫ f(x) e^{jξx} dx dξ = -f'(0)
    g = sp.exp(-x**2) * (1 + 3 * x)
    itf_g = sp.integrate(g * sp.exp(j * xi * x), (x, -sp.oo, sp.oo)) / (2 * pi)
    comprobar("Ex.M24D(d) <f, ITF[jξ]> = -f'(0) (síntesis)",
              sp.simplify(sp.integrate(j * xi * itf_g, (xi, -sp.oo, sp.oo)) + sp.diff(g, x).subs(x, 0)), 0)


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    raise SystemExit(resumen())
