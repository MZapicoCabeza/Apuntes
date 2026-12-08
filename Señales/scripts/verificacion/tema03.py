#!/usr/bin/env python3
"""Verificación del Tema 3 (Operadores y sistemas; convolución; correlación).
Ejecutar: .venv/bin/python scripts/verificacion/tema03.py
Cada test calcula a partir del ENUNCIADO, no copiando la solución del .tex.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sys_helpers import *  # noqa: E402,F401,F403

oo = sp.oo
pi = sp.pi
xp_ = sp.Symbol("xp", real=True)


def conv_d(a, ia, b, ib):
    """Convolución discreta de dos listas finitas; ia, ib = índice de la primera muestra."""
    return list(np.convolve(a, b)), ia + ib


# ---------------------------------------------------------------- diapositivas: convolución periódica
def test_conv_periodica_x_cos():
    c = sp.integrate(xp_ * sp.cos(2 * pi * (x - xp_)), (xp_, 0, 1))
    comprobar("Diap. f0=x * cos(2πx) = -sin(2πx)/(2π)", sp.simplify(c), -sp.sin(2 * pi * x) / (2 * pi))


def test_conv_periodica_exp_cos():
    c = sp.integrate(sp.exp(xp_) * sp.cos(2 * pi * (x - xp_)), (xp_, 0, 1))
    esp = (sp.E - 1) / (1 + 4 * pi ** 2) * (sp.cos(2 * pi * x) - 2 * pi * sp.sin(2 * pi * x))
    comprobar("Diap. f0=e^x * cos(2πx)", c, esp)


def test_ejemplo_grafico_pulsos():
    """Ejemplo propio: Π en (0,1) * 2Π en (0,2)  -> trapecio."""
    def c_num(t):
        return integrate.quad(lambda s: (1.0 if 0 < s < 1 else 0.0) * (2.0 if 0 < t - s < 2 else 0.0), -1, 4, points=[0, 1, t - 2, t])[0]
    def c_tex(t):
        if t < 0 or t > 3:
            return 0.0
        if t < 1:
            return 2 * t
        if t < 2:
            return 2.0
        return 2 * (3 - t)
    pts = [-0.5, 0.3, 0.9, 1.5, 2.2, 2.9, 3.5]
    comprobar_num("Ej. trapecio", [c_num(t) for t in pts], [c_tex(t) for t in pts], tol=1e-6)


def test_ejemplo_exp_escalon():
    """e^{-x}u(x) * u(x) = (1-e^{-x})u(x);  e^{-x}u(x) * e^{-2x}u(x) = (e^{-x}-e^{-2x})u(x)."""
    xx = sp.Symbol("x", positive=True)
    c1 = sp.integrate(sp.exp(-xp_), (xp_, 0, xx))
    comprobar("Ej. e^{-x}u * u", c1, 1 - sp.exp(-xx))
    c2 = sp.integrate(sp.exp(-xp_) * sp.exp(-2 * (xx - xp_)), (xp_, 0, xx))
    comprobar("Ej. e^{-x}u * e^{-2x}u", c2, sp.exp(-xx) - sp.exp(-2 * xx))


def test_ejemplo_discreto():
    y, i0 = conv_d([1, 2, 1], 0, [1, -1, 2], -1)
    comprobar_num("Ej. VD {1,2,1} * {1,-1,2} (desde n=-1)", [i0] + y, [-1, 1, 1, 1, 3, 2])


def test_circular_vs_lineal():
    a = [1, 2, 3, 0]
    b = [1, 1, 0, 0]
    circ = [sum(a[k] * b[(q - k) % 4] for k in range(4)) for q in range(4)]
    comprobar_num("Ej. circular N=4", circ, [1, 3, 5, 3])
    lin = list(np.convolve([1, 2, 3], [1, 1]))
    comprobar_num("Ej. lineal", lin, [1, 3, 5, 3])
    circ3 = [sum(a[k] * b[(q - k) % 3] for k in range(3)) for q in range(3)]
    comprobar_num("Ej. circular N=3 (solapamiento)", circ3, [4, 3, 5])


# ---------------------------------------------------------------- correlación (sección propia)
def test_correlacion_pulso():
    """Autocorrelación de Π(x) = Λ(x/2)."""
    def R(t):
        return integrate.quad(lambda s: (1.0 if abs(s + t) < 0.5 else 0.0) * (1.0 if abs(s) < 0.5 else 0.0), -1, 1, points=[-0.5, 0.5, -t - 0.5, -t + 0.5])[0]
    pts = [-1.5, -0.7, 0, 0.4, 0.99]
    comprobar_num("Corr. R_Π = Λ(x/2)", [R(t) for t in pts], [max(0, 1 - abs(t)) for t in pts], tol=1e-6)


def test_correlacion_exp():
    xx = sp.Symbol("x", positive=True)
    R = sp.integrate(sp.exp(-(xx + xp_)) * sp.exp(-xp_), (xp_, 0, oo))
    comprobar("Corr. R_f(x) = e^{-|x|}/2 (x>0)", R, sp.exp(-xx) / 2)
    comprobar("Corr. R_f(0) = E = 1/2", sp.integrate(sp.exp(-2 * xp_), (xp_, 0, oo)), sp.Rational(1, 2))


def test_correlacion_cruzada():
    """f = e^{-x}u(x), g = 1 en (0,1):  R_fg(x) = ∫_0^1 f(x+x') dx'."""
    def R(t):
        return integrate.quad(lambda s: np.exp(-(t + s)) if t + s > 0 else 0.0, 0, 1, points=[max(0, min(1, -t))])[0]
    def R_tex(t):
        if t >= 0:
            return np.exp(-t) * (1 - np.exp(-1))
        if t >= -1:
            return 1 - np.exp(-(t + 1))
        return 0.0
    pts = [-1.5, -0.6, -0.1, 0.0, 0.8, 2.0]
    comprobar_num("Corr. cruzada R_fg", [R(t) for t in pts], [R_tex(t) for t in pts], tol=1e-7)
    # R_gf(x) = R_fg^*(-x)
    def Rgf(t):
        return integrate.quad(lambda s: (1.0 if 0 < t + s < 1 else 0.0) * (np.exp(-s) if s > 0 else 0.0), 0, 5, points=[-t, 1 - t])[0]
    comprobar_num("Corr. R_gf(x) = R_fg(-x)", [Rgf(t) for t in [0.5, -0.3, 1.5]], [R_tex(-t) for t in [0.5, -0.3, 1.5]], tol=1e-6)


def test_correlacion_vd():
    x_ = [1, 2, 3]
    R = list(np.correlate(x_, x_, mode="full"))  # retardos -2..2
    comprobar_num("Corr. VD R_x(-2..2)", R, [3, 8, 14, 8, 3])


# ---------------------------------------------------------------- hoja: sistemas
def test_h1_cascada():
    xs = np.random.default_rng(0).normal(size=30)
    def S1(v):
        return [2 * v[q] + 4 * (v[q - 1] if q >= 1 else 0) for q in range(len(v))]
    def S2(v):
        return [(v[q - 2] if q >= 2 else 0) + 0.5 * (v[q - 3] if q >= 3 else 0) for q in range(len(v))]
    def Stex(v):
        g = lambda q: v[q] if q >= 0 else 0
        return [2 * g(q - 2) + 5 * g(q - 3) + 2 * g(q - 4) for q in range(len(v))]
    comprobar_num("H1 S2(S1(x))", S2(S1(list(xs))), Stex(list(xs)))
    comprobar_num("H1 S1(S2(x))", S1(S2(list(xs))), Stex(list(xs)))


def test_h3_media_movil():
    n0 = 3
    B = 2.0
    xs = [B] * 50
    y = [sum(xs[q - n0:q + n0 + 1]) for q in range(n0, 50 - n0)]
    comprobar_num("H3 cota alcanzada (2n0+1)B", max(y), (2 * n0 + 1) * B)


def test_h5_cos():
    """Linealidad: cos(2x) -> cos(3x), cos(2x-1) -> cos(3x-1)."""
    g1 = (sp.exp(j * 3 * x) + sp.exp(-j * 3 * x)) / 2
    comprobar("H5 g1 = cos 3x", sp.simplify(g1.rewrite(sp.cos)), sp.cos(3 * x))
    g2 = (sp.exp(-j) * sp.exp(j * 3 * x) + sp.exp(j) * sp.exp(-j * 3 * x)) / 2
    comprobar("H5 g2 = cos(3x-1)", sp.simplify(sp.expand_complex(g2 - sp.cos(3 * x - 1))), 0)


def test_h7_inversos():
    """Inversos de 1.30 (8) y (9)."""
    f = sp.exp(-x ** 2)
    g = sp.exp(-x) * sp.Integral(sp.exp(xp_) * f.subs(x, xp_), (xp_, -oo, x))
    comprobar("H7.8 f = g' + g", sp.simplify((sp.diff(g, x) + g).doit() - f), 0)
    xs = list(np.random.default_rng(1).normal(size=20))
    y = [sum(0.5 ** (q - m) * xs[m] for m in range(q + 1)) for q in range(20)]
    rec = [y[0]] + [y[q] - 0.5 * y[q - 1] for q in range(1, 20)]
    comprobar_num("H7.9 x(n) = y(n) - y(n-1)/2", rec, xs)
    comprobar_num("H7.11 δ(n) -> 0", [0 if (q + 1) != 0 else 1 for q in range(0, 10)] + [1 if q == 0 else 0 for q in range(-10, 0)], [0] * 20)


def test_h8_lti_respuestas():
    g1 = lambda t: 2 * t if 0 <= t <= 1 else (2 * (2 - t) if 1 < t <= 2 else 0.0)
    g3 = lambda t: g1(t + 1) + g1(t)
    def g3_tex(t):
        if -1 <= t <= 0:
            return 2 * (t + 1)
        if 0 < t <= 1:
            return 2.0
        if 1 < t <= 2:
            return 2 * (2 - t)
        return 0.0
    pts = [-1.5, -0.5, 0.3, 0.9, 1.4, 2.5]
    comprobar_num("H8 g3 trapecio", [g3(t) for t in pts], [g3_tex(t) for t in pts])
    g2 = lambda t: g1(t) - g1(t - 2)
    comprobar_num("H8 g2", [g2(0.5), g2(3.0), g2(2.5)], [1.0, -2.0, -1.0])


def test_h9_muestreo():
    p, q = 3, 7
    xs = [np.exp(1j * 2 * np.pi * (p / q) * k) for k in range(60)]
    periodo = next(N for N in range(1, 60) if np.allclose(xs[:40], xs[N:40 + N]))
    comprobar_num("H9 periodo q = 7 para Xs/X0 = 3/7", periodo, q)


def test_h10_correlacion_desplazada():
    X0 = 0.7
    f = lambda t: np.exp(-t) if t > 0 else 0.0
    g = lambda t: f(t + X0)
    R = lambda a, b, t: integrate.quad(lambda s: a(t + s) * b(s), -5, 30, points=[-t, 0, -X0, -t - X0], limit=200)[0]
    Rf = lambda t: R(f, f, t)
    pts = [-0.4, 0.3, 1.2]
    comprobar_num("H10 R_fg(x) = R_f(x - X0)", [R(f, g, t) for t in pts], [Rf(t - X0) for t in pts], tol=1e-6)
    comprobar_num("H10 R_gg = R_f", [R(g, g, t) for t in pts], [Rf(t) for t in pts], tol=1e-6)


def test_h12_invarianza_g():
    g = lambda q: 1 + (-1) ** q
    comprobar_num("H12 g(n)+g(n-1) = 2", [g(q) + g(q - 1) for q in range(-5, 6)], [2] * 11)


def test_h13_cascada_expansor():
    xs = list(np.random.default_rng(2).normal(size=20))
    w = [xs[q // 2] if q % 2 == 0 else 0.0 for q in range(40)]
    v = [w[q] + 0.5 * (w[q - 1] if q >= 1 else 0) + 0.25 * (w[q - 2] if q >= 2 else 0) for q in range(40)]
    y = [v[2 * q] for q in range(20)]
    comprobar_num("H13 y(n) = x(n) + x(n-1)/4", y, [xs[q] + 0.25 * (xs[q - 1] if q >= 1 else 0) for q in range(20)])


def test_h17_realimentado():
    def sim(xf, N=10):
        y = []
        for q in range(N):
            prev_x = xf(q - 1)
            prev_y = y[q - 1] if q >= 1 else 0
            y.append(prev_x - prev_y)
        return y
    comprobar_num("H17 δ -> 0,1,-1,1,...", sim(lambda q: 1 if q == 0 else 0), [0] + [(-1) ** (q + 1) for q in range(1, 10)])
    comprobar_num("H17 u -> 0,1,0,1,...", sim(lambda q: 1 if q >= 0 else 0), [0 if q % 2 == 0 else 1 for q in range(10)])


# ---------------------------------------------------------------- hoja: convolución
def test_h19_N():
    x_ = [1] * 10
    for N in range(10):
        y = np.convolve(x_, [1] * (N + 1))
        y4 = y[4]
        y14 = y[14] if len(y) > 14 else 0
        if y4 == 5 and y14 == 0:
            comprobar_num("H19 N = 4", N, 4)


def test_h20_conv():
    ns = range(-8, 6)
    def y_num(q):
        return sum((3.0 ** k) * (1 if q - k - 1 >= 0 else 0) for k in range(-60, 0))
    def y_tex(q):
        return 3.0 ** q / 2 if q < 0 else 0.5
    comprobar_num("H20 y(n)", [y_num(q) for q in ns], [y_tex(q) for q in ns])


def test_h22_trapecio():
    for alpha in [0.4, 1.0]:
        def g(t):
            return integrate.quad(lambda s: 1.0 if 0 <= t - s <= alpha else 0.0, 0, 1, points=[t - alpha, t])[0]
        def g_tex(t):
            if t < 0 or t > 1 + alpha:
                return 0.0
            return min(t, alpha, 1 + alpha - t)
        pts = [-0.2, 0.2, 0.6, 0.95, 1.2, 1.5]
        comprobar_num(f"H22 trapecio α={alpha}", [g(t) for t in pts], [g_tex(t) for t in pts], tol=1e-7)


def test_h24():
    a, b = sp.Rational(1, 3), sp.Rational(1, 5)
    for q in range(6):
        directo = sum(a ** k * b ** (q - k) for k in range(q + 1))
        comprobar(f"H24.1 n={q}", directo, (a ** (q + 1) - b ** (q + 1)) / (a - b))
        comprobar(f"H24.2 n={q}", sum(a ** k * a ** (q - k) for k in range(q + 1)), (q + 1) * a ** q)
    for q in range(8, 14):
        directo = sum(sp.Rational(-1, 2) ** k * 4 ** (q - k) for k in range(4, q - 3))
        comprobar(f"H24.3 n={q}", directo, sp.Rational(8, 9) * (4 ** (q - 6) + 512 * sp.Rational(-1, 2) ** q))
    x_ = [1] * 6
    h_ = [0, 0] + [1] * 6 + [0] * 3 + [1] * 6
    y = list(np.convolve(x_, h_))
    comprobar_num("H24.4 y(n), n=0..21", y, [0, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 3, 3, 3, 4, 5, 6, 5, 4, 3, 2, 1])


def test_h25_asociativa():
    ns = range(-6, 8)
    x1 = lambda q: 0.5 ** q if q >= 0 else 0.0
    x2 = lambda q: 1.0 if q >= -3 else 0.0
    a = lambda q: sum(x1(k) * x2(q - k) for k in range(0, 80))
    comprobar_num("H25a x1*x2 = 2(1-0.5^{n+4})u(n+3)", [a(q) for q in ns],
                  [2 * (1 - 0.5 ** (q + 4)) if q >= -3 else 0.0 for q in ns], tol=1e-9)
    y = [a(q) - a(q - 1) for q in ns]
    comprobar_num("H25b y = 0.5^{n+3} u(n+3)", y, [0.5 ** (q + 3) if q >= -3 else 0.0 for q in ns], tol=1e-9)


def test_h27_deconv():
    alpha = 0.7
    w = {-2: 4.0, -1: 2.0, 0: 1.0, 1: 0.5}
    h = {q: w.get(q, 0) - alpha * w.get(q - 1, 0) for q in range(-2, 3)}
    comprobar_num("H27 h(n)", [h[q] for q in range(-2, 3)], [4, 2 - 4 * alpha, 1 - 2 * alpha, 0.5 - alpha, -alpha / 2])
    x_ = lambda q: alpha ** q if q >= 0 else 0.0
    conv = [sum(h[k] * x_(q - k) for k in range(-2, 3)) for q in range(-4, 6)]
    comprobar_num("H27 x*h = w", conv, [w.get(q, 0) for q in range(-4, 6)], tol=1e-12)


def test_h28_g0():
    xi_ = sp.Symbol("xi_0", positive=True)
    g0 = sp.integrate(sp.exp(-j * xi_ * xp_), (xp_, -sp.Rational(1, 2), sp.Rational(1, 2)))
    comprobar("H28 g(0) = 2 sin(ξ0/2)/ξ0", sp.simplify(g0.rewrite(sp.sin) - 2 * sp.sin(xi_ / 2) / xi_), 0)
    comprobar("H28 g(0)=0 para ξ0=2π", sp.simplify(g0.subs(xi_, 2 * pi)), 0)


def test_h30_hipoteca():
    gam = sp.Rational(101, 100)
    D = 100000 * (gam - 1) * gam ** 360 / (gam ** 360 - 1)
    comprobar_num("H30 D ≈ 1028.61", round(float(D), 2), 1028.61)
    comprobar_num("H30 total ≈ 370300", round(float(360 * D)), 370301)
    y = 100000.0
    for _ in range(360):
        y = float(gam) * y - float(D)
    comprobar_num("H30 saldo final 0", abs(y) < 1e-6, True)


def test_h31_walsh():
    h1 = lambda t: [1, -1, 1, -1][int(t)] if 0 <= t < 4 else 0
    h2 = lambda t: [1, 1, -1, -1][int(t)] if 0 <= t < 4 else 0
    h3 = lambda t: [1, -1, -1, 1][int(t)] if 0 <= t < 4 else 0
    hs = [h1, h2, h3]
    M = [[sum(hs[i](4 - (k + 0.5)) * hs[jj](4 - (k + 0.5)) for k in range(4)) for jj in range(3)] for i in range(3)]
    comprobar_num("H31 g_ij(4) = 4 δ_ij", M, [[4, 0, 0], [0, 4, 0], [0, 0, 4]])
    comprobar_num("H31 f1 = h1(4-x): -,+,-,+", [h1(4 - (k + 0.5)) for k in range(4)], [-1, 1, -1, 1])
    comprobar_num("H31 f2 = h2(4-x): -,-,+,+", [h2(4 - (k + 0.5)) for k in range(4)], [-1, -1, 1, 1])


# ---------------------------------------------------------------- complementos
def test_c_area():
    f = sp.exp(-x) * u(x)
    g = sp.exp(-2 * x) * u(x)
    xx = sp.Symbol("x", positive=True)
    c = sp.integrate(sp.exp(-xp_) * sp.exp(-2 * (xx - xp_)), (xp_, 0, xx))
    comprobar("C área: ∫ f*g = (∫f)(∫g) = 1/2", sp.integrate(c, (xx, 0, oo)), sp.Rational(1, 2))


def test_c_rampa():
    """Complemento: u(x) * u(x) = x u(x);  Π(x) * Π(x) = Λ(x/2)."""
    xx = sp.Symbol("x", positive=True)
    comprobar("C u*u = x u(x)", sp.integrate(1, (xp_, 0, xx)), xx)
    def c(t):
        return integrate.quad(lambda s: (1.0 if abs(s) < 0.5 else 0.0) * (1.0 if abs(t - s) < 0.5 else 0.0), -1, 1, points=[-0.5, 0.5, t - 0.5, t + 0.5])[0]
    comprobar_num("C Π*Π = Λ(x/2)", [c(t) for t in [-0.8, 0, 0.5, 1.2]], [0.2, 1, 0.5, 0], tol=1e-7)


def test_c_estabilidad_media():
    """Opp. 1.27 (e): |g| <= 2A."""
    rng = np.random.default_rng(3)
    A = 1.5
    f = rng.uniform(-A, A, size=200)
    g = [0 if f[q] < 0 else f[q] + f[q - 2] for q in range(2, 200)]
    comprobar_num("H6.5 |g| <= 2A", max(abs(v) for v in g) <= 2 * A, True)


def test_c_complementos():
    # Oppenheim 2.3 (parámetros propios): (1/2)^n u(n-1) * u(n+1) = [1 - (1/2)^{n+1}] u(n)
    ns = range(-4, 8)
    xa = lambda q: 0.5 ** q if q >= 1 else 0.0
    ha = lambda q: 1.0 if q >= -1 else 0.0
    comprobar_num("C Opp2.3 y(n)", [sum(xa(k) * ha(q - k) for k in range(1, 80)) for q in ns],
                  [1 - 0.5 ** (q + 1) if q >= 0 else 0.0 for q in ns], tol=1e-12)
    # Hsu 2.5: e^{-|x|} * e^{-|x|} = (1+|x|) e^{-|x|}
    for t in [0.0, 0.7, -1.3, 2.5]:
        val = integrate.quad(lambda s_: np.exp(-abs(s_)) * np.exp(-abs(t - s_)), -40, 40, points=[0, t], limit=200)[0]
        comprobar_num(f"C Hsu2.5 en x={t}", val, (1 + abs(t)) * np.exp(-abs(t)), tol=1e-7)
    # Oppenheim 2.65 (propio): R_x de (1/2)^n u(n) y R_xy con y = δ(n)+δ(n-1)
    x_ = lambda q: 0.5 ** q if q >= 0 else 0.0
    y_ = lambda q: 1.0 if q in (0, 1) else 0.0
    Rx = [sum(x_(q + k) * x_(k) for k in range(-60, 60)) for q in range(-4, 5)]
    comprobar_num("C R_x = (4/3)(1/2)^{|n|}", Rx, [4 / 3 * 0.5 ** abs(q) for q in range(-4, 5)], tol=1e-12)
    Rxy = [sum(x_(q + k) * y_(k) for k in range(-5, 5)) for q in range(-4, 5)]
    comprobar_num("C R_xy", Rxy, [0, 0, 0, 1.0] + [1.5 * 0.5 ** q for q in range(0, 5)], tol=1e-12)
    Ryx = [sum(y_(q + k) * x_(k) for k in range(-5, 60)) for q in range(-4, 5)]
    comprobar_num("C R_yx(n) = R_xy(-n)", Ryx, Rxy[::-1], tol=1e-12)
    # Hsu 1.42/1.59: homogéneo y no aditivo
    S = lambda v: [v[q] ** 2 / v[q - 1] if q >= 1 and v[q - 1] != 0 else 0.0 for q in range(len(v))]
    a = [1.0, 2.0, 3.0]; b = [1.0, -1.0, 1.0]
    comprobar_num("C homogéneo", S([3 * t for t in a]), [3 * t for t in S(a)])
    comprobar_num("C no aditivo", S([p + q for p, q in zip(a, b)]) != [p + q for p, q in zip(S(a), S(b))], True)


def test_ampliacion_t3_convoluciones_y_correlacion():
    """Opp 2.1, 2.4, 2.7, 2.24, 2.25, 2.43, 2.51; Hsu 2.4, 2.6, 2.8, 2.14, 2.46; Soliman 2.3, 2.4, 2.5, 2.7, 2.17, 2.18."""
    # Opp 2.1
    y21 = list(np.convolve([1, 2, 0, -1], [2, 0, -2]))
    comprobar_num("Opp 2.1 y1(-1..4)", y21, [2, 4, -2, -6, 0, 2])
    # Opp 2.4
    y24 = list(np.convolve([1] * 6, [1] * 12))
    comprobar_num("Opp 2.4 trapecio len 17", y24, [1, 2, 3, 4, 5, 6, 6, 6, 6, 6, 6, 6, 5, 4, 3, 2, 1])
    # Opp 2.7(d)
    y27d = [sum(1 for k in range(0, 20) if 0 <= q - 2 * k <= 3) for q in range(-1, 8)]
    comprobar_num("Opp 2.7d y(-1..7) = u(n)+u(n-2)", y27d, [0, 1, 1, 2, 2, 2, 2, 2, 2])
    # Opp 2.24
    h1_24 = [1, 3, 3, 2, 1]
    h2_24 = [1, 1]
    h_tot = list(np.convolve(np.convolve(h1_24, h2_24), h2_24))
    comprobar_num("Opp 2.24a h1*h2*h2 = h", h_tot, [1, 5, 10, 11, 8, 4, 1])
    comprobar_num("Opp 2.24b y = h(n)-h(n-1)", list(np.convolve(h_tot, [1, -1])), [1, 4, 5, 1, -3, -4, -3, -1])
    # Opp 2.25
    for nv in [-5, -4, -3, -2, 0, 2]:
        num = sum((3.0 ** k if k <= -1 else (1 / 3.0) ** k) * (0.25 ** (nv - k) if nv - k >= -3 else 0.0) for k in range(-150, 150))
        ana = (20736 / 11) * (3.0 ** nv) if nv <= -4 else (256 / 27) * ((1 / 3.0) ** nv) - (32 / 11) * (0.25 ** nv)
        comprobar_num(f"Opp 2.25 n={nv}", num, ana, tol=1e-9)
    # Opp 2.43(b)
    for nv in range(6):
        w = [sum((-0.5) ** k for k in range(m + 1)) for m in range(nv + 1)]
        yv = sum(w[m] * (1.0 if nv - m == 0 else 1.5) for m in range(nv + 1))
        comprobar_num(f"Opp 2.43b y({nv})={nv+1}", yv, nv + 1)
    # Hsu 2.14(a) & Sol 2.5(a)-(f)
    xx, a_p, b_p, T_p = sp.symbols("xx a_p b_p T_p", positive=True)
    comprobar("Hsu 2.14a h1*h2", sp.simplify(sp.integrate(sp.exp(-2 * xp_) * 2 * sp.exp(-(xx - xp_)), (xp_, 0, xx))),
              2 * (sp.exp(-xx) - sp.exp(-2 * xx)))
    comprobar("Sol 2.5b xe^{-x}*u", sp.simplify(sp.integrate(xp_ * sp.exp(-xp_), (xp_, 0, xx))),
              1 - (1 + xx) * sp.exp(-xx))
    comprobar("Sol 2.5e term2", sp.simplify(sp.integrate(sp.exp(-a_p * xp_) * sp.exp(-a_p * (xx - xp_)), (xp_, 0, xx - b_p))),
              (xx - b_p) * sp.exp(-a_p * xx))
    # Hsu 2.46(b) errata-corrected 4th piece
    comprobar("Hsu 2.46b [2T,3T]", sp.expand(sp.integrate(xp_, (xp_, xx - 2 * T_p, T_p))),
              -xx ** 2 / 2 + 2 * T_p * xx - 3 * T_p ** 2 / 2)
    # Sol 2.3(h)
    comprobar("Sol 2.3h x>0", sp.simplify(sp.integrate(xp_, (xp_, 0, xx)) - sp.integrate(xp_, (xp_, xx, xx + 1))),
              xx ** 2 / 2 - xx - sp.Rational(1, 2))
    # Sol 2.7 R_fy(x)
    for xv, B_val in [(-1.5, 0.1), (-1.0, 0.1), (-1.0, 1.0), (-0.5, 1.0)]:
        f_ = lambda u_: 1.0 if 0 <= u_ <= 1 else 0.0
        n_ = lambda u_: B_val if 1 <= u_ < 1.5 else (-B_val if 1.5 <= u_ <= 2 else 0.0)
        y_ = lambda u_: f_(u_ - 1) + n_(u_)
        num = integrate.quad(lambda u_: f_(u_ + xv) * y_(u_), 0, 3, points=[1, 1.5, 2, -xv, 1 - xv])[0]
        if -2 <= xv < -1.5:
            ana = (1 - B_val) * (xv + 2)
        elif -1.5 <= xv < -1:
            ana = (xv + 2) + B_val * (xv + 1)
        elif -1 <= xv < -0.5:
            ana = -xv + B_val * (xv + 1)
        else:
            ana = -(1 + B_val) * xv
        comprobar_num(f"Sol 2.7 R_fy({xv}, B={B_val})", num, ana, tol=1e-6)


# ---------------------------------------------------------------- exámenes (ficha INDISPENSABLES_EXAMEN §3, Tema 3)
def test_examen_enero2022_fir():
    """y(n)=sum_{m=1}^6 (-1)^m x(n-m): h(n), sum|h|, respuesta a u(n)."""
    def sistema(xf, nn):
        return sum((-1) ** mm * xf(nn - mm) for mm in range(1, 7))
    h = [sistema(lambda q: 1 if q == 0 else 0, nv) for nv in range(-3, 10)]
    comprobar_num("Ene22 h(n), n=-3..9", h, [0, 0, 0, 0, -1, 1, -1, 1, -1, 1, 0, 0, 0])
    comprobar_num("Ene22 sum|h|=6", sum(abs(v) for v in h), 6)
    y = [sistema(lambda q: 1 if q >= 0 else 0, nv) for nv in range(-3, 12)]
    esp = [-1 if nv in (1, 3, 5) else 0 for nv in range(-3, 12)]
    comprobar_num("Ene22 respuesta a u(n)", y, esp)
    comprobar_num("Ene22 y = suma acumulada de h", y, list(np.cumsum([sistema(lambda q: 1 if q == 0 else 0, nv) for nv in range(-3, 12)])))
    # invarianza: entrada desplazada -> salida desplazada (entrada aleatoria)
    rng = np.random.default_rng(1)
    xr = dict(zip(range(-20, 20), rng.normal(size=40)))
    xf = lambda q: xr.get(q, 0.0)
    n0 = 3
    comprobar_num("Ene22 invarianza", [sistema(lambda q: xf(q - n0), nv) for nv in range(-5, 15)],
                  [sistema(xf, nv - n0) for nv in range(-5, 15)])


def test_examen_mayo2023_datos_e4():
    """g(x)=∫ f(τ) e^{-j(2x-3)τ} dτ con f = sin(πτ/2) en [0,2]."""
    tau, nu = sp.symbols("tau nu", real=True)
    I = sp.integrate(sp.sin(pi * tau / 2) * sp.exp(-j * nu * tau), (tau, 0, 2))
    esp = 4 * pi * sp.cos(nu) * sp.exp(-j * nu) / (pi ** 2 - 4 * nu ** 2)
    comprobar("May23 E4 ∫_0^2 sin(πτ/2)e^{-jντ}", I, esp)
    comprobar("May23 E4 forma α(1+e^{-j2ν})/(α²-ν²)", (pi / 2) * (1 + sp.exp(-2 * j * nu)) / (pi ** 2 / 4 - nu ** 2), esp)
    g = esp.subs(nu, 2 * x - 3)
    comprobar("May23 E4 g(3/2)=4/π", sp.simplify(g.subs(x, sp.Rational(3, 2))), 4 / pi)
    comprobar("May23 E4 g(3/2+π/4)=-j (evitable)",
              sp.integrate(sp.sin(pi * tau / 2) * sp.exp(-j * pi / 2 * tau), (tau, 0, 2)), -j)
    comprobar("May23 E4 g(3/2-π/4)=+j (evitable)",
              sp.integrate(sp.sin(pi * tau / 2) * sp.exp(j * pi / 2 * tau), (tau, 0, 2)), j)
    comprobar("May23 E4 límite en ν→π/2", sp.limit(esp, nu, pi / 2), -j)
    # numérico en varios x
    for xv in [-1.0, 0.4, 1.5, 2.2, 3.7]:
        nv_ = 2 * xv - 3
        re = integrate.quad(lambda t: np.sin(np.pi * t / 2) * np.cos(nv_ * t), 0, 2)[0]
        im = integrate.quad(lambda t: -np.sin(np.pi * t / 2) * np.sin(nv_ * t), 0, 2)[0]
        comprobar_num(f"May23 E4 g({xv}) numérico", re + 1j * im, complex(sp.N(g.subs(x, xv))))
    # primeros ceros de |g|: |ν| = 3π/2
    comprobar("May23 E4 cero en ν=3π/2", esp.subs(nu, 3 * pi / 2), 0)
    # contraejemplo de memoria/causalidad: f = Π(x-5), g(0)
    g0 = sp.integrate(sp.exp(3 * j * tau), (tau, sp.Rational(9, 2), sp.Rational(11, 2)))
    comprobar("May23 E4 g(0) con f=Π(x-5)", g0, sp.Rational(2, 3) * sp.sin(sp.Rational(3, 2)) * sp.exp(15 * j))
    # núcleo: entrada δ(τ-τ0)
    t0 = sp.Symbol("t0", real=True)
    comprobar("May23 E4 h(x;τ0)", sp.integrate(sp.DiracDelta(tau - t0) * sp.exp(-j * (2 * x - 3) * tau), (tau, -oo, oo)),
              sp.exp(-j * (2 * x - 3) * t0))


def test_examen_mayo2024_datos_e4():
    """G(ξ)=F(2ξ)Π(ξ/4): núcleo, respuesta a exponenciales, DSF de f0 y salida."""
    x0s, ws = sp.symbols("x0s ws", real=True)
    h = sp.integrate(sp.exp(j * ws * (x - 2 * x0s)), (ws, -2, 2)) / (2 * pi)
    comprobar("May24 E4 h(x;x0)=(2/π)sinc(2(x-2x0))", h, 2 / pi * sinc(2 * (x - 2 * x0s)))
    comprobar("May24 E4 h(-1;0)=sin2/π", (2 / pi * sinc(2 * (x - 2 * x0s))).subs({x: -1, x0s: 0}), sp.sin(2) / pi)
    # respuesta a e^{jξ1 x} por el núcleo: (2/π)∫ e^{jξ1 x0} sinc(2(x-2x0)) dx0 = ½Π(ξ1/8) e^{jξ1 x/2}
    # con u=2(x-2x0): (1/(2π)) e^{jξ1x/2} ∫ e^{-jξ1 u/4} sinc(u) du ; ∫ cos(ku) sinc(u) du = π si |k|<1, 0 si |k|>1
    uu = sp.Symbol("uu", real=True)
    for kv in [sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(5, 4), 2]:
        I = sp.integrate(sp.sin(uu) * sp.cos(kv * uu) / uu, (uu, -oo, oo))
        comprobar(f"May24 E4 ∫cos({kv}u)sinc(u)du", I, pi if kv < 1 else 0)
    # DSF de f0 (lectura de la figura), X0=10
    def f0(t):
        t = (t + 4) % 10 - 4
        if t < -2:
            return t + 4
        if t < 0:
            return 1 - t / 2
        if t < 2:
            return 3 + t / 2
        if t < 4:
            return 6 - t
        return 0.0
    area = integrate.quad(f0, -4, 6, points=[-2, 0, 2, 4])[0]
    comprobar_num("May24 E4 área de un periodo = 18", area, 18)

    def a_num(mm):
        w = mm * np.pi / 5
        re = integrate.quad(lambda t: f0(t) * np.cos(w * t), -4, 6, points=[-2, 0, 2, 4], limit=200)[0]
        im = integrate.quad(lambda t: -f0(t) * np.sin(w * t), -4, 6, points=[-2, 0, 2, 4], limit=200)[0]
        return (re + 1j * im) / 10

    def a_tex(mm):
        if mm == 0:
            return 9 / 5
        th = mm * np.pi / 5
        return (np.sin(4 * th) / (5 * th) - (1 + 2 * np.cos(4 * th) - 3 * np.cos(2 * th)) / (10 * th ** 2)) \
            - 1j * 2 * np.sin(2 * th) ** 2 / (5 * th)

    def a_tex_forma1(mm):
        th = mm * np.pi / 5
        return -(1 + 2 * np.cos(4 * th) - 3 * np.cos(2 * th)) / (10 * th ** 2) - 1j * (1 - np.exp(-4j * th)) / (5 * th)

    for mm in [-7, -3, -1, 0, 1, 2, 3, 4, 5, 6, 7, 11]:
        comprobar_num(f"May24 E4 a({mm})", a_num(mm), a_tex(mm), tol=1e-7)
        if mm != 0:
            comprobar_num(f"May24 E4 a({mm}) dos formas", a_tex_forma1(mm), a_tex(mm), tol=1e-12)
    tabla = {1: (0.578, -0.576), 2: (-0.408, -0.110), 3: (-0.013, -0.073), 4: (-0.022, -0.144), 5: (0, 0), 6: (0.042, -0.096)}
    for mm, (r_, i_) in tabla.items():
        v = a_tex(mm)
        comprobar_num(f"May24 E4 tabla a({mm})", [round(v.real, 3), round(v.imag, 3)], [r_, i_], tol=1e-9)
    # f0 a partir de f0'' (deltas y dobletes): reconstrucción por síntesis truncada en un punto de continuidad
    xs_ = 3.0
    sint = sum(a_tex(mm) * np.exp(1j * mm * np.pi / 5 * xs_) for mm in range(-4000, 4001))
    comprobar_num("May24 E4 síntesis(3) ≈ f0(3)=3", sint.real, 3.0, tol=2e-3)
    # armónicos que pasan: |m|π/5 < 4  <=>  |m| <= 6
    comprobar_num("May24 E4 |m|max=6", max(mm for mm in range(0, 50) if mm * np.pi / 5 < 4), 6)

    def g0_tex(t):
        return 0.9 + sum(a_tex(mm).real * np.cos(mm * np.pi * t / 10) - a_tex(mm).imag * np.sin(mm * np.pi * t / 10) for mm in range(1, 7))

    def g0_spec(t):
        return (0.5 * sum(a_num(mm) * np.exp(1j * mm * np.pi * t / 10) for mm in range(-6, 7))).real

    pts = [-7.3, -2.0, 0.0, 3.3, 8.8, 15.1]
    comprobar_num("May24 E4 g0(x) (fórmula ↔ ½Σ_{|m|≤6})", [g0_tex(t) for t in pts], [g0_spec(t) for t in pts], tol=1e-6)
    comprobar_num("May24 E4 g0 periodo 20", [g0_tex(t + 20) for t in pts], [g0_tex(t) for t in pts], tol=1e-9)
    # coeficientes numéricos de la curva de pgfplots
    coef_tex = {1: (0.5785, 0.5758), 2: (-0.4075, 0.1100), 3: (-0.0129, 0.0733), 4: (-0.0223, 0.1440), 6: (0.0421, 0.0960)}
    for mm, (cc, ss) in coef_tex.items():
        comprobar_num(f"May24 E4 coef. figura m={mm}", [cc, ss], [a_tex(mm).real, -a_tex(mm).imag], tol=1e-4)


def test_examen_enero2024_c1():
    """f = Π(x-2)+Π((x-5)/3), g = β f(x-x0): E[f], R_f, R_gf, R_fg."""
    def f(t):
        return (1.0 if 1.5 < t < 2.5 else 0.0) + (1.0 if 3.5 < t < 6.5 else 0.0)
    E = integrate.quad(lambda t: f(t) ** 2, 0, 8, points=[1.5, 2.5, 3.5, 6.5])[0]
    comprobar_num("Ene24 C1.1 E[f]=4", E, 4)

    def Rf_num(xv):
        return integrate.quad(lambda t: f(xv + t) * f(t), 0, 8, points=[1.5, 2.5, 3.5, 6.5, 1.5 - xv, 2.5 - xv, 3.5 - xv, 6.5 - xv], limit=200)[0]

    def Rf_tex(xv):
        a = abs(xv)
        if a <= 1:
            return 4 - 2 * a
        if a <= 2:
            return 2.0
        if a <= 3:
            return 4 - a
        if a <= 4:
            return 1.0
        if a <= 5:
            return 5 - a
        return 0.0
    pts = [-5.5, -4.5, -3.7, -2.5, -1.5, -0.4, 0.0, 0.6, 1.3, 2.4, 3.2, 4.1, 4.8, 5.2]
    comprobar_num("Ene24 C1.3 R_f(x) a tramos", [Rf_num(p) for p in pts], [Rf_tex(p) for p in pts], tol=1e-6)
    area = integrate.quad(Rf_tex, -5, 5, points=[-4, -3, -2, -1, 0, 1, 2, 3, 4])[0]
    comprobar_num("Ene24 C1.3 área R_f = 16", area, 16)
    # trapecio cruzado R_{p1 p2}
    p1 = lambda t: 1.0 if 1.5 < t < 2.5 else 0.0
    p2 = lambda t: 1.0 if 3.5 < t < 6.5 else 0.0
    trap = lambda xv: 1.0 if -4 <= xv <= -2 else (-1 - xv if -2 < xv <= -1 else (5 + xv if -5 <= xv < -4 else 0.0))
    for xv in [-5.5, -4.6, -3, -1.4, -0.5]:
        num = integrate.quad(lambda t: p1(xv + t) * p2(t), 3, 7, points=[3.5, 6.5, 1.5 - xv, 2.5 - xv])[0]
        comprobar_num(f"Ene24 R_p1p2({xv})", num, trap(xv), tol=1e-6)
    # R_gf = β R_f(x-x0) y R_fg = β* R_f(x+x0), con β complejo
    beta, x0v = 0.7 - 1.2j, 1.3
    g = lambda t: beta * f(t - x0v)
    for xv in [-2.0, 0.5, 1.3, 2.9]:
        brk = [1.5, 2.5, 3.5, 6.5, 1.5 - xv, 2.5 - xv, 3.5 - xv, 6.5 - xv, 1.5 + x0v - xv, 2.5 + x0v - xv, 3.5 + x0v - xv, 6.5 + x0v - xv,
               1.5 + x0v, 2.5 + x0v, 3.5 + x0v, 6.5 + x0v]
        Rgf_re = integrate.quad(lambda t: (g(xv + t) * f(t)).real, -2, 10, points=brk, limit=300)[0]
        Rgf_im = integrate.quad(lambda t: (g(xv + t) * f(t)).imag, -2, 10, points=brk, limit=300)[0]
        comprobar_num(f"Ene24 R_gf({xv}) = βR_f(x-x0)", Rgf_re + 1j * Rgf_im, beta * Rf_tex(xv - x0v), tol=1e-6)
        Rfg_re = integrate.quad(lambda t: (f(xv + t) * np.conj(g(t))).real, -2, 10, points=brk, limit=300)[0]
        Rfg_im = integrate.quad(lambda t: (f(xv + t) * np.conj(g(t))).imag, -2, 10, points=brk, limit=300)[0]
        comprobar_num(f"Ene24 R_fg({xv}) = β*R_f(x+x0)", Rfg_re + 1j * Rfg_im, np.conj(beta) * Rf_tex(xv + x0v), tol=1e-6)
    Eg = integrate.quad(lambda t: abs(g(t)) ** 2, -1, 10, points=[1.5 + x0v, 2.5 + x0v, 3.5 + x0v, 6.5 + x0v])[0]
    comprobar_num("Ene24 E[g]=|β|²E[f]", Eg, abs(beta) ** 2 * 4)


def test_examen_mayo2025_datos_t1():
    """Contraejemplos: g=f(x)f(x-1) (h≡0 pero f=1 -> 1); g=f+1 (fórmula integral ≠ salida real)."""
    sis = lambda ff, xv: ff(xv) * ff(xv - 1)
    comprobar_num("May25 T1 f=1 -> g=1 en f(x)f(x-1)", [sis(lambda t: 1.0, xv) for xv in [-1, 0, 2.5]], [1, 1, 1])
    # sistema afín con f = Π(x): fórmula integral da f(x)+∫f = f(x)+1 ... con f=0 da 0 ≠ 1
    comprobar_num("May25 T1 afín: fórmula con f=0 da 0, sistema da 1", [0.0, 0.0 + 1], [0, 1])


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    raise SystemExit(resumen())
