#!/usr/bin/env python3
"""Verificación del Tema 2 (Espacios de señales).
Ejecutar: .venv/bin/python scripts/verificacion/tema02.py
Cada test calcula a partir del ENUNCIADO, no copiando la solución del .tex.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sys_helpers import *  # noqa: E402,F401,F403

oo = sp.oo
pi = sp.pi
xi0 = sp.Symbol("xi_0", positive=True)


def periodo_fundamental(periodos):
    """mcm de una lista de periodos racionales múltiplos de una misma constante."""
    base = periodos[0]
    ratios = [sp.nsimplify(p / base) for p in periodos]
    den = sp.ilcm(1, *[r.q for r in ratios])
    num = sp.ilcm(1, *[(r * den).p for r in ratios])
    return sp.simplify(base * num / den)


# ---------------------------------------------------------------- ejemplos de teoría
def test_ex_cauchy_xn():
    """Ejemplo 2.6: ||f_n - f_m||^2 con f_n = x^{1/n} en [0,1]."""
    nn, mm = sp.symbols("n m", positive=True)
    d2 = sp.integrate((x ** (1 / nn) - x ** (1 / mm)) ** 2, (x, 0, 1), conds="none")
    esperado = 1 / (2 / nn + 1) + 1 / (2 / mm + 1) - 2 / (1 / nn + 1 / mm + 1)
    comprobar("Ej. 2.6 ||f_n-f_m||^2", d2, esperado, vars_=[nn, mm])
    # Tiende a 0: m = n + p, n -> oo
    p = sp.Symbol("p", positive=True)
    lim = sp.limit(esperado.subs(mm, nn + p), nn, oo)
    comprobar("Ej. 2.6 límite = 0", lim, 0)
    # f_n -> escalón en L2(0,1): ||x^{1/n} - 1||^2 -> 0
    e = sp.integrate((x ** (1 / nn) - 1) ** 2, (x, 0, 1), conds="none")
    comprobar("Ej. 2.6 ||f_n - u||^2 -> 0", sp.limit(e, nn, oo), 0)


# ---------------------------------------------------------------- diapositivas
def test_valor_medio_ej26():
    vals = [2 * k**2 + 3 for k in range(-2, 4)]
    comprobar("Ej. 2.6.1 <2n^2+3> en [-2,3]", sp.Rational(sum(vals), 6), sp.Rational(28, 3))
    comprobar("Ej. 2.6.2 <e^{-x}> en (0,2)",
              sp.integrate(sp.exp(-x), (x, 0, 2)) / 2, (1 - sp.exp(-2)) / 2)
    f = sp.Abs(sp.sin(2 * pi * x)) + j * sp.cos(4 * pi * x)
    # periodo 1/2: |sin(2πx)| en [0,1/2] es sin(2πx)
    media = 2 * (sp.integrate(sp.sin(2 * pi * x), (x, 0, sp.Rational(1, 2)))
                 + j * sp.integrate(sp.cos(4 * pi * x), (x, 0, sp.Rational(1, 2))))
    comprobar("Ej. 2.6.3 <|sin 2πx| + j cos 4πx>", media, 2 / pi)
    xs = np.linspace(0, 1, 400001)
    comprobar_num("Ej. 2.6.3 (numérico)", np.trapezoid(np.abs(np.sin(2 * np.pi * xs)) + 1j * np.cos(4 * np.pi * xs), xs),
                  2 / np.pi, tol=1e-6)


def test_par_impar_escalon():
    ns = range(-4, 5)
    u_ = lambda q: 1 if q >= 0 else 0
    xe = [sp.Rational(u_(q) + u_(-q), 2) for q in ns]
    xo = [sp.Rational(u_(q) - u_(-q), 2) for q in ns]
    esp_e = [sp.Rational(1, 2) + (sp.Rational(1, 2) if q == 0 else 0) for q in ns]
    esp_o = [sp.Rational(1, 2) * (1 if q > 0 else (-1 if q < 0 else 0)) for q in ns]
    comprobar_num("Ej. 2.3 parte par de u(n)", [float(v) for v in xe], [float(v) for v in esp_e])
    comprobar_num("Ej. 2.3 parte impar de u(n)", [float(v) for v in xo], [float(v) for v in esp_o])


# ---------------------------------------------------------------- hoja de ejercicios
def test_h1_energia_potencia():
    T = sp.Symbol("T", positive=True)
    E = lambda f: sp.integrate(sp.Abs(f) ** 2, (x, -oo, oo))
    P = lambda f: sp.limit(sp.integrate(sp.Abs(f) ** 2, (x, -T, T)) / (2 * T), T, oo)
    f1 = sp.exp(-2 * x) * u(x)
    comprobar("H1.1 E[e^{-2x}u(x)] = 1/4", E(f1), sp.Rational(1, 4))
    comprobar("H1.3 P[cos x] = 1/2", P(sp.cos(x)), sp.Rational(1, 2))
    comprobar("H1.2 P[e^{j(2x+π/4)}] = 1", P(sp.exp(j * (2 * x + pi / 4))), 1)
    comprobar("H1.4 E[(1/2)^n u(n)] = 4/3", sp.summation(sp.Rational(1, 4) ** n, (n, 0, oo)), sp.Rational(4, 3))
    # cos(πn/4): periodo 8, potencia = media de cos^2 en un periodo
    comprobar("H1.6 P[cos(πn/4)] = 1/2", sum(sp.cos(pi * q / 4) ** 2 for q in range(8)) / 8, sp.Rational(1, 2))


def test_h2_periodicidad():
    xs = [sum((1 if (q - 4 * kk) == 0 else 0) - (1 if (q - 1 - 4 * kk) == 0 else 0) for kk in range(-10, 11))
          for q in range(-12, 13)]
    periodico4 = all(xs[i] == xs[i + 4] for i in range(len(xs) - 4))
    periodico2 = all(xs[i] == xs[i + 2] for i in range(len(xs) - 2))
    comprobar("H2.3 tren discreto: periodo 4 (y no 2)", int(periodico4 and not periodico2), 1)


def test_h3_periodo():
    comprobar("H3 periodo de 2cos(10x+1)-sin(4x-1)", periodo_fundamental([2 * pi / 10, 2 * pi / 4]), pi)
    f = 2 * sp.cos(10 * x + 1) - sp.sin(4 * x - 1)
    comprobar("H3 f(x+π) = f(x)", sp.simplify(sp.expand_trig(f.subs(x, x + pi) - f)), 0)
    comprobar_num("H3 f(x+π/2) ≠ f(x)", float(abs((f.subs(x, x + pi / 2) - f).subs(x, 0.3))) > 1e-3, True)


def _f_hoja4(t):
    """Señal de la figura del Ej. 4 de la hoja."""
    if -2 < t < -1:
        return t + 1
    if -1 < t < 0:
        return 1.0
    if 0 < t < 1:
        return 2.0
    if 1 < t < 2:
        return 2.0 - t
    return 0.0


def test_h4_transformaciones():
    f = _f_hoja4
    # (e) [f(x) + f(-x)] u(x): 3 en (0,1), 3-2x en (1,2), 0 en x>2
    pts = [0.5, 1.5, 1.9, 2.5]
    obt = [f(t) + f(-t) for t in pts]
    esp = [3, 3 - 2 * 1.5, 3 - 2 * 1.9, 0]
    comprobar_num("H4.5 [f(x)+f(-x)]u(x)", obt, esp)
    # (d) f(4 - x/2): soporte (4, 12); en x=5, 4-2.5=1.5 -> 0.5
    comprobar_num("H4.4 f(4-x/2) en x=5", f(4 - 5 / 2), 0.5)
    comprobar_num("H4.3 f(2x+1) en x=-0.25 (arg 0.5)", f(2 * -0.25 + 1), 2.0)


def test_h5_par_impar():
    def f3(t):
        return -2 * t if t < 0 else t
    for t in [0.3, 1.7, 4.0]:
        comprobar_num(f"H5.3 parte par en {t}", (f3(t) + f3(-t)) / 2, 1.5 * abs(t))
        comprobar_num(f"H5.3 parte impar en {t}", (f3(t) - f3(-t)) / 2, -t / 2)

    def f2(t):
        if -2 < t < -1:
            return t + 2
        if -1 <= t < 0:
            return -t
        if 0 <= t < 1:
            return t
        if t >= 1:
            return 1.0
        return 0.0
    casos = [(0.5, 0.5, 0.0), (1.5, (3 - 1.5) / 2, (1.5 - 1) / 2), (3.0, 0.5, 0.5)]
    for t, pe, po in casos:
        comprobar_num(f"H5.2 par/impar en {t}", [(f2(t) + f2(-t)) / 2, (f2(t) - f2(-t)) / 2], [pe, po])


def test_h6_periodos():
    comprobar("H6.1 3cos(4x+π/3): π/2", periodo_fundamental([2 * pi / 4]), pi / 2)
    comprobar("H6.3 cos^2(2x-π/3) = (1+cos(4x-2π/3))/2",
              sp.simplify(sp.cos(2 * x - pi / 3) ** 2 - (1 + sp.cos(4 * x - 2 * pi / 3)) / 2), 0)
    # (f) corregido: sum e^{-(2x-n)} u(2x-n): periodo 1/2
    def g(t, K=60):
        return sum(np.exp(-(2 * t - q)) for q in range(-K, K) if 2 * t - q > 0)
    comprobar_num("H6.6 periodo 1/2", [g(0.13), g(0.37)], [g(0.63), g(0.87)])
    comprobar_num("H6.6 no periodo 1/4", abs(g(0.13) - g(0.38)) > 1e-3, True)
    # (e) Ev{sin(4πx)u(x)} = sin(4π|x|)/2: no periódica (comparar x y x+1/2 en x<0<x+1/2)
    h = lambda t: 0.5 * np.sin(4 * np.pi * abs(t))
    comprobar_num("H6.5 no periódica de periodo 1/2", abs(h(-0.1) - h(0.4)) > 1e-3, True)


def test_h11_normas():
    a = sp.Symbol("a", positive=True)
    n2 = lambda f: sp.simplify(sp.integrate(f ** 2, (x, -oo, oo)))
    comprobar("H11.1 ||e^{-x^2}||^2 = sqrt(π/2)", n2(sp.exp(-x ** 2)), sp.sqrt(pi / 2))
    comprobar("H11.2 ||e^{-|x|}||^2 = 1", 2 * sp.integrate(sp.exp(-2 * x), (x, 0, oo)), 1)
    comprobar("H11.3 ||1/(x^2+1)||^2 = π/2", n2(1 / (x ** 2 + 1)), pi / 2)
    comprobar("H11.4 ||x/(x^2+1)||^2 = π/2", n2(x / (x ** 2 + 1)), pi / 2)
    c5 = 2 * sp.integrate(sp.exp(-2 * x) * sp.cos(xi0 * x) ** 2, (x, 0, oo))
    s6 = 2 * sp.integrate(sp.exp(-2 * x) * sp.sin(xi0 * x) ** 2, (x, 0, oo))
    comprobar("H11.5 ||e^{-|x|}cos||^2", c5, (2 + xi0 ** 2) / (2 * (1 + xi0 ** 2)))
    comprobar("H11.6 ||e^{-|x|}sin||^2", s6, xi0 ** 2 / (2 * (1 + xi0 ** 2)))


def test_h12_distancia():
    cruz = 2 * sp.integrate(sp.exp(-x ** 2 - x), (x, 0, oo))
    comprobar("H12 ∫e^{-x^2-|x|} = sqrt(π) e^{1/4} erfc(1/2)", cruz,
              sp.sqrt(pi) * sp.exp(sp.Rational(1, 4)) * sp.erfc(sp.Rational(1, 2)))
    d2 = sp.sqrt(pi / 2) + 1 - 2 * sp.sqrt(pi) * sp.exp(sp.Rational(1, 4)) * sp.erfc(sp.Rational(1, 2))
    num = integrate.quad(lambda t: (np.exp(-t * t) - np.exp(-abs(t))) ** 2, -np.inf, np.inf)[0]
    comprobar_num("H12 d^2 (numérico)", float(d2), num)
    comprobar_num("H12 d ≈ 0.2660 (d^2 ≈ 0.07075)", [round(float(sp.sqrt(d2)), 4), round(float(d2), 5)], [0.266, 0.07075])


def test_h13_normas_discretas():
    s1 = sum(np.exp(-2.0 * q * q) for q in range(-30, 31))
    s2 = sum(np.exp(-2.0 * abs(q)) for q in range(-60, 61))
    comprobar("H13 ||e^{-|n|}||^2 = coth(1)",
              1 + 2 * sp.summation(sp.exp(-2 * n), (n, 1, oo)), sp.coth(1))
    comprobar_num("H13 ||e^{-n^2}||^2 ≈ 1.27134", round(s1, 5), 1.27134)
    comprobar_num("H13 coth(1) numérico", s2, float(sp.coth(1)))


# ---------------------------------------------------------------- complementos propios
def test_c_mejor_aprox():
    """Mejor aproximación de x^2 en S(-1,1) por gen{1, x} y de e^x por gen{1, x}."""
    p = (sp.integrate(x ** 2, (x, -1, 1)) / 2) * 1 + (sp.integrate(x ** 3, (x, -1, 1)) / sp.Rational(2, 3)) * x
    comprobar("C1 p(x) = 1/3", p, sp.Rational(1, 3))
    err2 = sp.integrate((x ** 2 - p) ** 2, (x, -1, 1))
    comprobar("C1 ||x^2 - p||^2 = 8/45", err2, sp.Rational(8, 45))
    # comparación con w = 1/2 (no óptimo)
    comprobar_num("C1 w=1/2 peor", float(sp.integrate((x ** 2 - sp.Rational(1, 2)) ** 2, (x, -1, 1))) > float(err2), True)
    a0 = sp.integrate(sp.exp(x), (x, -1, 1)) / 2
    a1 = sp.integrate(x * sp.exp(x), (x, -1, 1)) / sp.Rational(2, 3)
    comprobar("C2 coef. de 1 para e^x: sinh(1)", a0, sp.sinh(1))
    comprobar("C2 coef. de x para e^x: 3/e", a1, 3 * sp.exp(-1))


def test_c_pitagoras_par_impar():
    """∫ f^2 = ∫ f_e^2 + ∫ f_o^2 para f = e^{-x}u(x) (comprobación de la Hoja Ej. 8.4)."""
    f = sp.exp(-x) * u(x)
    fe = (f + f.subs(x, -x)) / 2
    fo = (f - f.subs(x, -x)) / 2
    E = lambda g: sp.integrate(sp.expand(g ** 2), (x, -oo, oo))
    comprobar("C3 E[f] = E[f_e] + E[f_o]", E(fe) + E(fo), E(f))
    comprobar("C3 E[f] = 1/2", E(f), sp.Rational(1, 2))


def test_c_periodo_suma():
    """x(n) = cos(2πn/6) + sin(2πn/15): periodo 30. f(x) = cos(x) + cos(√2 x): no periódica."""
    xs = [np.cos(2 * np.pi * q / 6) + np.sin(2 * np.pi * q / 15) for q in range(120)]
    ok30 = np.allclose(xs[:90], xs[30:120])
    ok_menor = any(np.allclose(xs[:60], xs[k:60 + k]) for k in range(1, 30))
    comprobar_num("C4 periodo 30 (y ninguno menor)", ok30 and not ok_menor, True)


def test_c_energia_potencia_rampa():
    """Complemento: f(x) = x [u(x) - u(x-2)] + 2u(x-2)  -> E = oo, P = 2."""
    T = sp.Symbol("T", positive=True)
    pot = sp.limit((sp.integrate(x ** 2, (x, 0, 2)) + sp.integrate(4, (x, 2, T))) / (2 * T), T, oo)
    comprobar("C5 potencia media = 2", pot, 2)


# ---------------------------------------------------------------- ejemplos y complementos añadidos al redactar
def test_ex_r3():
    b = sp.Matrix([3, 1, 2]); u1 = sp.Matrix([1, 1, 0]); u2 = sp.Matrix([1, -1, 1])
    comprobar("Ej. R3 u1 ⟂ u2", u1.dot(u2), 0)
    a1 = b.dot(u1) / u1.dot(u1); a2 = b.dot(u2) / u2.dot(u2)
    comprobar("Ej. R3 alfa1", a1, 2)
    comprobar("Ej. R3 alfa2", a2, sp.Rational(4, 3))
    p = a1 * u1 + a2 * u2
    comprobar("Ej. R3 p", sp.simplify((p - sp.Matrix([sp.Rational(10, 3), sp.Rational(2, 3), sp.Rational(4, 3)])).norm()), 0)
    comprobar("Ej. R3 error ⟂ S", abs((b - p).dot(u1)) + abs((b - p).dot(u2)), 0)


def test_ex_periodos_sumas():
    comprobar("Ej. cos(x/3)+sin(x/4): 24π", periodo_fundamental([6 * pi, 8 * pi]), 24 * pi)
    comprobar("C6a cos(2x/3)+2sin(x/2): 12π", periodo_fundamental([3 * pi, 4 * pi]), 12 * pi)
    comprobar("C6c mcm(6,8) = 24", sp.ilcm(6, 8), 24)
    xs = [np.cos(np.pi * q / 3) + np.sin(np.pi * q / 4) for q in range(96)]
    comprobar_num("C6c periodo 24 y ninguno menor",
                  np.allclose(xs[:72], xs[24:96]) and not any(np.allclose(xs[:48], xs[k:48 + k]) for k in range(1, 24)), True)


def test_ex_par_impar_exp():
    f = sp.exp(-x) * u(x)
    fe = (f + f.subs(x, -x)) / 2
    comprobar("Ej. E[f_e] = 1/4", sp.integrate(sp.expand(fe ** 2), (x, -oo, oo)), sp.Rational(1, 4))


def test_c_soportes_vd():
    """x(n) = 0 fuera de [-3, 5]: soportes de las transformadas."""
    sop = set(range(-3, 6))
    casos = {"x(n-2)": (lambda q: q - 2, (-1, 7)), "x(n+3)": (lambda q: q + 3, (-6, 2)),
             "x(-n)": (lambda q: -q, (-5, 3)), "x(-n+2)": (lambda q: -q + 2, (-3, 5)),
             "x(-n-2)": (lambda q: -q - 2, (-7, 1))}
    for nom, (g, (a, b)) in casos.items():
        s_ = [q for q in range(-20, 21) if g(q) in sop]
        comprobar_num(f"C7 soporte de {nom}", [min(s_), max(s_)], [a, b])


def test_c_parte_par_nula():
    ns = range(-12, 13)
    xa = lambda q: 1 if 0 <= q <= 4 else 0
    ea = [q for q in ns if xa(q) + xa(-q) == 0]
    comprobar_num("C8a parte par nula en |n|>=5", ea, [q for q in ns if abs(q) >= 5])
    xc = lambda q: 0.5 ** q if q >= 3 else 0
    ec = [q for q in ns if xc(q) + xc(-q) == 0]
    comprobar_num("C8c parte par nula en |n|<=2", ec, [-2, -1, 0, 1, 2])


def test_c_clasificacion():
    N = sp.Symbol("N", positive=True, integer=True)
    T = sp.Symbol("T", positive=True)
    comprobar("C9a P[u(n)] = 1/2", sp.limit((N + 1) / (2 * N + 1), N, oo), sp.Rational(1, 2))
    comprobar("C9b E[x e^{-x} u(x)] = 1/4", sp.integrate(x ** 2 * sp.exp(-2 * x), (x, 0, oo)), sp.Rational(1, 4))
    comprobar("C9c E[u(x-1)/sqrt(x)] = oo", sp.integrate(1 / x, (x, 1, oo)), oo)
    comprobar("C9c P = 0", sp.limit(sp.integrate(1 / x, (x, 1, T)) / (2 * T), T, oo), 0)


def test_h12_producto():
    cruz = float(sp.sqrt(pi) * sp.exp(sp.Rational(1, 4)) * sp.erfc(sp.Rational(1, 2)))
    comprobar_num("H12 <f1,f2> ≈ 1.0913", round(cruz, 4), 1.0913)
    comprobar_num("H11 normas: sqrt(sqrt(π/2)) ≈ 1.1195, sqrt(π/2) ≈ 1.2533",
                  [round(float((pi / 2) ** sp.Rational(1, 4)), 4), round(float(sp.sqrt(pi / 2)), 4)], [1.1195, 1.2533])
    comprobar_num("H13 normas ≈ 1.1275 y 1.1459",
                  [round(np.sqrt(1.2713408), 4), round(float(sp.sqrt(sp.coth(1))), 4)], [1.1275, 1.1459])


def test_c_mejor_aprox_ex_error():
    p = sp.sinh(1) + 3 * sp.exp(-1) * x
    err = sp.integrate((sp.exp(x) - p) ** 2, (x, -1, 1))
    comprobar("C2 error = sinh2 - 2 sinh^2 1 - 6/e^2", err, sp.sinh(2) - 2 * sp.sinh(1) ** 2 - 6 * sp.exp(-2))
    comprobar_num("C2 error ≈ 0.0527", round(float(err), 4), 0.0527)
    comprobar("C1 error con w=1/2: 7/30", sp.integrate((x ** 2 - sp.Rational(1, 2)) ** 2, (x, -1, 1)), sp.Rational(7, 30))
    comprobar_num("C2 Bessel ≈ 3.574 <= sinh 2 ≈ 3.627",
                  [round(float(2 * sp.sinh(1) ** 2 + 6 * sp.exp(-2)), 3), round(float(sp.sinh(2)), 3)], [3.574, 3.627])


def test_h7_vd_diezmado():
    """Opp. 1.33: contraejemplos y periodos."""
    x_ = lambda q: [1, 0, 1, 2][q % 4]
    y1 = [x_(2 * q) for q in range(20)]
    comprobar_num("C10 x periodo 4, x(2n) periodo 1", len(set(y1)), 1)
    x2 = lambda q: 1 if q % 2 == 0 else q   # x(2n) = 1 constante, x no periódica
    comprobar_num("C10 y1 periódica con x no periódica", [len(set(x2(2 * q) for q in range(20))), x2(3) != x2(5)], [1, True])


def test_ampliacion_t2_gram_schmidt():
    """Soliman 3.1, 3.2 y 3.3: ortonormalización y mejor aproximación."""
    s32 = sp.sqrt(sp.Rational(3, 2))
    ip02 = lambda a1, b1, a2, b2: sp.simplify(sp.integrate(a1 * a2, (x, 0, 1)) + sp.integrate(b1 * b2, (x, 1, 2)))
    phi1 = (s32 * x, s32 * (x - 2))
    phi2 = (s32 * x, s32 * (2 - x))
    comprobar("Sol 3.1 ||phi1||^2 = 1", ip02(*phi1, *phi1), 1)
    comprobar("Sol 3.1 ||phi2||^2 = 1", ip02(*phi2, *phi2), 1)
    comprobar("Sol 3.1 <phi1,phi2> = 0", ip02(*phi1, *phi2), 0)
    comprobar("Sol 3.1 f1 c1=sqrt(6)/3", ip02(2 * x, 0, *phi1), sp.sqrt(6) / 3)
    comprobar("Sol 3.1 f2 c2=-sqrt(6)/3", ip02(0, 2 * (x - 2), *phi2), -sp.sqrt(6) / 3)
    comprobar("Sol 3.1 f3 c1=sqrt(6)/6", ip02(3 * x, 2 * (2 - x), *phi1), sp.sqrt(6) / 6)
    comprobar("Sol 3.1 f3 c2=5sqrt(6)/6", ip02(3 * x, 2 * (2 - x), *phi2), 5 * sp.sqrt(6) / 6)
    # Soliman 3.2
    p1 = (sp.sqrt(sp.Rational(3, 2)) * (1 - x), sp.sqrt(sp.Rational(3, 2)) * (1 - x))
    p2 = (1 / sp.sqrt(2), 1 / sp.sqrt(2))
    p3 = (sp.sqrt(2) * (3 * x - 1) / 2, sp.sqrt(2) * (3 * x - 5) / 2)
    comprobar("Sol 3.2 ||phi1||^2 = 1", ip02(*p1, *p1), 1)
    comprobar("Sol 3.2 ||phi2||^2 = 1", ip02(*p2, *p2), 1)
    comprobar("Sol 3.2 ||phi3||^2 = 1", ip02(*p3, *p3), 1)
    comprobar("Sol 3.2 <phi1,phi3> = 0", ip02(*p1, *p3), 0)
    comprobar("Sol 3.2 <phi2,phi3> = 0", ip02(*p2, *p3), 0)
    # Soliman 3.3
    ip = lambda g, h: sp.simplify(sp.integrate(g * h, (x, 0, oo)))
    q1 = sp.sqrt(2) * sp.exp(-x)
    q2 = 6 * sp.exp(-2 * x) - 4 * sp.exp(-x)
    q3 = sp.sqrt(6) * (3 * sp.exp(-x) - 12 * sp.exp(-2 * x) + 10 * sp.exp(-3 * x))
    for i_, qi in enumerate([q1, q2, q3], 1):
        comprobar(f"Sol 3.3 ||phi{i_}||^2 = 1", ip(qi, qi), 1)
    comprobar("Sol 3.3 <phi1,phi2>=0", ip(q1, q2), 0)
    comprobar("Sol 3.3 <phi1,phi3>=0", ip(q1, q3), 0)
    comprobar("Sol 3.3 <phi2,phi3>=0", ip(q2, q3), 0)
    f = 3 * sp.exp(-4 * x)
    c1, c2, c3 = ip(f, q1), ip(f, q2), ip(f, q3)
    comprobar("Sol 3.3 c1=3sqrt(2)/5", c1, 3 * sp.sqrt(2) / 5)
    comprobar("Sol 3.3 c2=3/5", c2, sp.Rational(3, 5))
    comprobar("Sol 3.3 c3=3sqrt(6)/35", c3, 3 * sp.sqrt(6) / 35)
    Ef = ip(f, f)
    Ee = sp.simplify(Ef - (c1 ** 2 + c2 ** 2 + c3 ** 2))
    comprobar("Sol 3.3 Ee/Ef = 1/1225", sp.simplify(Ee / Ef), sp.Rational(1, 1225))


def test_ampliacion_t2_periodicidad_energia_ops():
    """Soliman 1.6, 1.8, 1.9, 1.11, 1.12, 1.15, 1.17, 1.18; Opp 1.5, 1.22, 1.24; Hsu 1.1-1.5, 1.48."""
    # Soliman 1.6
    comprobar("Sol 1.6a periodo = 6", periodo_fundamental([6, sp.Rational(3, 4)]), 6)
    comprobar("Sol 1.6b periodo = 12", periodo_fundamental([sp.Rational(12, 7), sp.Rational(12, 5)]), 12)
    # Soliman 1.8, 1.9
    a = sp.Symbol("a", positive=True)
    comprobar("Sol 1.8d E = 1/(2a)", sp.integrate(sp.exp(-2 * a * x), (x, 0, oo)), 1 / (2 * a))
    comprobar("Sol 1.9b E = pi^2/(4(4+pi^2))",
              sp.simplify(2 * sp.integrate(sp.exp(-4 * x) * sp.sin(pi * x) ** 2, (x, 0, oo))),
              pi ** 2 / (4 * (4 + pi ** 2)))
    comprobar("Sol 1.9e P = 1",
              sp.simplify(sp.integrate((2 * sp.sin(3 * pi * x / 8) * sp.cos(2 * pi * x / 3)) ** 2, (x, 0, 48)) / 48), 1)
    # Soliman 1.10 errata check: f=1 on [0,4] -> |int|=4 = T*sqrt(P), whereas sqrt(PT)=2 fails
    comprobar("Sol 1.10 cota exacta T*sqrt(P)", sp.integrate(1, (x, 0, 4)), 4 * sp.sqrt(1))
    # Soliman 1.18 eco cancelador
    D = sp.Symbol("D")
    Z = sp.expand((1 + sp.Rational(1, 2) * D + sp.Rational(1, 4) * D ** 2) * (1 - sp.Rational(1, 2) * D + sp.Rational(1, 8) * D ** 3))
    comprobar("Sol 1.18 Z(D) = 1 + D^4/16 + D^5/32", Z, 1 + D ** 4 / 16 + D ** 5 / 32)
    # Opp 1.22 (c),(d),(h)
    x22 = {-4: -1, -3: -0.5, -2: 0.5, -1: 1, 0: 1, 1: 1, 2: 1, 3: 0.5}
    get22 = lambda q: x22.get(q, 0.0)
    comprobar_num("Opp 1.22c x(3n)", [get22(3 * q) for q in [-1, 0, 1]], [-0.5, 1.0, 0.5])
    comprobar_num("Opp 1.22d x(3n+1)", [get22(3 * q + 1) for q in [-1, 0]], [0.5, 1.0])
    comprobar_num("Opp 1.22h x((n-1)^2)", [get22((q - 1) ** 2) for q in range(-1, 4)], [0.0, 1.0, 1.0, 1.0, 0.0])
    # Opp 1.24(c)
    x24c = {-4: -1, -3: 2, -2: 2, -1: 1, 0: 1, 1: 2, 2: 1, 3: -1}
    g24 = lambda q: x24c.get(q, 0.0)
    comprobar_num("Opp 1.24c x_e(0..4)", [(g24(q) + g24(-q)) / 2 for q in range(5)], [1.0, 1.5, 1.5, 0.5, -0.5])
    comprobar_num("Opp 1.24c x_o(0..4)", [(g24(q) - g24(-q)) / 2 for q in range(5)], [0.0, 0.5, -0.5, -1.5, 0.5])
    # Hsu 1.4
    x1 = {0: 1, 1: 2, 2: 3, 5: 2, 6: 2}
    x2 = {-2: -2, -1: -2, 0: 2, 1: 2, 3: -2}
    comprobar_num("Hsu 1.4a y1(-2..6)", [x1.get(q, 0) + x2.get(q, 0) for q in range(-2, 7)], [-2, -2, 3, 4, 3, -2, 0, 2, 2])
    comprobar_num("Hsu 1.4c y3(0..3)", [x1.get(q, 0) * x2.get(q, 0) for q in range(4)], [2, 4, 0, 0])
    # Hsu 1.48(b)
    comprobar("Hsu 1.48b sin(xi0 x + pi/4)",
              sp.simplify(sp.sin(xi0 * x + pi / 4) - (sp.sqrt(2) / 2 * sp.cos(xi0 * x) + sp.sqrt(2) / 2 * sp.sin(xi0 * x))), 0)


# ---------------------------------------------------------------- fichas de examen
def test_examen_ortogonalidad_P2pi():
    """Prop. exp-ortog y Examen Mayo 2025 (Datos) T2: <e^{jnx}, e^{jmx}> = 2*pi*delta(n-m)."""
    for nn in range(-3, 4):
        for mm in range(-3, 4):
            ip = sp.integrate(sp.exp(j * nn * x) * sp.conjugate(sp.exp(j * mm * x)), (x, 0, 2 * pi))
            comprobar(f"Mayo25D T2 <e^j{nn}x,e^j{mm}x>", sp.simplify(ip), 2 * pi if nn == mm else 0)
    # Caso general X0: X0*delta(n-m) y norma sqrt(X0)
    X0s = sp.Symbol("X_0", positive=True)
    for k in [-2, -1, 0, 1, 2]:
        comprobar(f"Prop exp-ortog X0 delta({k})",
                  sp.simplify(sp.integrate(sp.exp(j * k * 2 * pi / X0s * x), (x, 0, X0s))), X0s if k == 0 else 0)


def test_examen_parseval_base_l2():
    """Teorema base-hilbert-caract: Parseval numérico con e^{jmx}/sqrt(2pi) para f(x)=x en (-pi,pi)."""
    # c_m = <f, e_m> ; sum |c_m|^2 debe tender a ||f||^2 = 2*pi^3/3
    norma2 = float(sp.integrate(x**2, (x, -pi, pi)))
    suma = 0.0
    for mm in range(1, 200001):
        # <x, e^{jmx}/sqrt(2pi)> = (1/sqrt(2pi)) * 2*pi*j*(-1)^m/m
        suma += 2 * (2 * np.pi / mm**2)
    comprobar_num("Base Hilbert: Parseval f=x en L2(2pi)", suma, norma2, tol=1e-4)


def test_examen_energia_enero24():
    """Examen Enero 2024 C1.1: E[Pi(x-2)+Pi((x-5)/3)] = 4; E[beta f(x-x0)] = 4|beta|^2."""
    f = Pi(x - 2) + Pi((x - 5) / 3)
    E = sp.integrate(1, (x, sp.Rational(3, 2), sp.Rational(5, 2))) + sp.integrate(1, (x, sp.Rational(7, 2), sp.Rational(13, 2)))
    comprobar("Enero24 C1.1 E=4 (por tramos)", E, 4)
    xs = np.linspace(-2, 10, 1200001)
    fn = sp.lambdify(x, f, modules=[{"Heaviside": lambda a, *k: np.heaviside(a, 0.5)}, "numpy"])
    vals = np.asarray(fn(xs), dtype=float)
    comprobar_num("Enero24 C1.1 E=4 (numérico)", np.trapezoid(vals**2, xs), 4.0, tol=1e-4)
    comprobar_num("Enero24 C1.1 soportes disjuntos <f1,f2>=0",
                  np.trapezoid(np.asarray(sp.lambdify(x, Pi(x - 2), modules=[{"Heaviside": lambda a, *k: np.heaviside(a, 0.5)}, "numpy"])(xs), dtype=float)
                               * np.asarray(sp.lambdify(x, Pi((x - 5) / 3), modules=[{"Heaviside": lambda a, *k: np.heaviside(a, 0.5)}, "numpy"])(xs), dtype=float), xs),
                  0.0, tol=1e-9)
    beta, x0 = 1.7 - 0.4j, 2.3
    g = beta * np.asarray(fn(xs - x0), dtype=float)
    comprobar_num("Enero24 C1.1 E[g]=4|beta|^2", np.trapezoid(np.abs(g)**2, xs), 4 * abs(beta)**2, tol=1e-3)


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    raise SystemExit(resumen())
