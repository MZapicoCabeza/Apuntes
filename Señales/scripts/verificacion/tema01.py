#!/usr/bin/env python3
"""Verificación del Tema 1 (Introducción; repaso de números complejos).
Ejecutar: .venv/bin/python scripts/verificacion/tema01.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sys_helpers import *  # noqa: E402,F401,F403

pi = sp.pi
I = sp.I
N_ = sp.Symbol("N", positive=True, integer=True)
th, ph = sp.symbols("theta phi", real=True)


def test_h1():
    z = (I - 4) / (2 * I - 3)
    comprobar("H1 z = 14/13 + 5j/13", sp.nsimplify(sp.expand_complex(z)), sp.Rational(14, 13) + 5 * I / 13)


def test_h2():
    z = (1 + I) ** 6
    comprobar("H2 (1+j)^6 = -8j", sp.expand(z), -8 * I)
    comprobar("H2 |z| = 8", sp.Abs(z), 8)
    comprobar("H2 j^17 = j", I ** 17, I)


def test_h3():
    z = 1 / (1 + I)
    comprobar("H3 |z| = 1/sqrt2", sp.Abs(z), 1 / sp.sqrt(2))
    comprobar("H3 arg = -π/4", sp.arg(z), -pi / 4)


def test_h4():
    e1 = (1 + I) / (1 - I) - (1 + 2 * I) * (2 + 2 * I) + (3 - I) / (1 + I)
    comprobar("H4.1 = 3 - 7j", sp.expand_complex(e1), 3 - 7 * I)
    e2 = 2 * I * (I - 1) + sp.conjugate(sp.sqrt(3) + I) ** 3 + (1 + I) * sp.conjugate(1 + I)
    comprobar("H4.2 = -10j", sp.expand_complex(e2), -10 * I)


def test_h5_demoivre():
    for nn in range(0, 7):
        comprobar(f"H5 De Moivre n={nn}", sp.expand_complex(sp.expand((sp.cos(x) + I * sp.sin(x)) ** nn) - sp.cos(nn * x) - I * sp.sin(nn * x)).rewrite(sp.exp).simplify(), 0)


def test_h6_h7():
    for nn in range(-4, 5):
        comprobar(f"H6 e^(jπn)+1, n={nn}", sp.exp(I * pi * nn) + 1, 0 if nn % 2 else 2)
        comprobar(f"H7 e^(j2πn)=1, n={nn}", sp.exp(2 * I * pi * nn), 1)
    X0 = sp.Symbol("X_0", positive=True)
    xi0 = 2 * pi / X0
    for (mm, nn) in [(0, 0), (2, 2), (-3, -3), (1, 2), (3, -1), (0, 5)]:
        integ = sp.integrate(sp.exp(I * mm * xi0 * x) * sp.exp(-I * nn * xi0 * x), (x, 0, X0))
        comprobar(f"H7 ortogonalidad m={mm}, n={nn}", sp.simplify(integ), X0 if mm == nn else 0)


def test_h8():
    comprobar("H8 cos^2 x", sp.simplify(((sp.exp(I * x) + sp.exp(-I * x)) / 2) ** 2 - (1 + sp.cos(2 * x)) / 2), 0)


def test_c_polar():
    casos = [(-2 + 2 * I, 2 * sp.sqrt(2), 3 * pi / 4), (-3, 3, pi), ((1 - I * sp.sqrt(3)) ** 3, 8, pi),
             ((sp.sqrt(3) + I) * (1 - I), 2 * sp.sqrt(2), -pi / 12), ((1 + I) / (sp.sqrt(3) + I), sp.sqrt(2) / 2, pi / 12)]
    for k, (z, r, a) in enumerate(casos):
        z = sp.expand_complex(z)
        comprobar(f"C polar {k} módulo", sp.simplify(sp.Abs(z)), r)
        comprobar(f"C polar {k} argumento", sp.simplify(sp.arg(z)), a)


def test_c_identidades():
    comprobar("C sin·sin", sp.simplify(sp.sin(th) * sp.sin(ph) - (sp.cos(th - ph) - sp.cos(th + ph)) / 2), 0)
    comprobar("C cos·cos", sp.simplify(sp.cos(th) * sp.cos(ph) - (sp.cos(th - ph) + sp.cos(th + ph)) / 2), 0)
    comprobar("C sin(a+b)", sp.simplify(sp.sin(th + ph) - sp.sin(th) * sp.cos(ph) - sp.cos(th) * sp.sin(ph)), 0)
    comprobar("C sin^3", sp.simplify(sp.sin(th) ** 3 - (3 * sp.sin(th) - sp.sin(3 * th)) / 4), 0)


def test_c_conjugado():
    rng = np.random.default_rng(0)
    z1, z2 = rng.normal(size=2) + 1j * rng.normal(size=2)
    comprobar_num("C |z1+z2|^2", abs(z1 + z2) ** 2, abs(z1) ** 2 + abs(z2) ** 2 + 2 * (z1 * np.conj(z2)).real)


def test_c_sumas():
    a = sp.Symbol("a")
    comprobar("C suma finita", sp.simplify(sp.summation(a ** n, (n, 0, 5)) - (1 - a ** 6) / (1 - a)), 0)
    comprobar("C Σ_{0}^{9} e^{jπn/2} = 1+j", sp.nsimplify(sp.expand_complex(sum(sp.exp(I * pi * q / 2) for q in range(10)))), 1 + I)
    s = sum((0.5 * np.exp(1j * np.pi / 2)) ** q for q in range(200))
    comprobar_num("C Σ (j/2)^n = 4/5 + 2j/5", s, 0.8 + 0.4j)
    s2 = sum(q * 0.5 ** q for q in range(200))
    comprobar_num("C Σ n a^n = a/(1-a)^2 (a=1/2)", s2, 2.0)
    for m in range(-3, 9):
        val = sum(np.exp(2j * np.pi * m * q / 6) for q in range(6))
        comprobar_num(f"C Σ e^(j2πmn/6), m={m}", val, 6.0 if m % 6 == 0 else 0.0)


def test_c_integrales():
    comprobar("C ∫_0^4 e^{jπx/2} = 0", sp.simplify(sp.integrate(sp.exp(I * pi * x / 2), (x, 0, 4))), 0)
    comprobar("C ∫_0^6 e^{jπx/2} = 4j/π", sp.simplify(sp.integrate(sp.exp(I * pi * x / 2), (x, 0, 6))), 4 * I / pi)
    comprobar("C ∫_2^8 e^{jπx/2} = -4j/π", sp.simplify(sp.integrate(sp.exp(I * pi * x / 2), (x, 2, 8))), -4 * I / pi)
    comprobar("C ∫_0^∞ e^{-(1+j)x} = (1-j)/2", sp.simplify(sp.integrate(sp.exp(-(1 + I) * x), (x, 0, sp.oo))), (1 - I) / 2)
    comprobar("C ∫_0^∞ e^{-x} cos x = 1/2", sp.integrate(sp.exp(-x) * sp.cos(x), (x, 0, sp.oo)), sp.Rational(1, 2))


def test_c_raices():
    raices = [sp.exp(2 * pi * I * k / 5) for k in range(5)]
    comprobar_num("C raíces quintas: z^5 = 1", [complex(sp.N(r ** 5)) for r in raices], [1] * 5)
    comprobar_num("C suma de raíces = 0", complex(sp.N(sum(raices))), 0)
    r = [complex(sp.N(sp.root(8, 3) * sp.exp(I * (pi / 2 + 2 * pi * k) / 3))) for k in range(3)]
    comprobar_num("C raíces cúbicas de 8j", [z ** 3 for z in r], [8j] * 3)
    comprobar_num("C raíz 8j: √3 + j", r[0], np.sqrt(3) + 1j)


def test_ej_suma_movil():
    xs = [1.0, 4.0, 2.0, 0.0, 3.0]
    y = [(xs[q - 1] if q >= 1 else 0) + xs[q] + (xs[q + 1] if q + 1 < 5 else 0) for q in range(5)]
    comprobar_num("Ej. 1.2 suma móvil", y, [5, 7, 6, 5, 3])
    comprobar_num("Ej. 1.2 soporte completo n=-1..5", list(np.convolve(xs, [1, 1, 1])), [1, 5, 7, 6, 5, 3, 3])


def test_ej_complementos():
    comprobar_num("Ej. 02 suma móvil [2,-1,3]", list(np.convolve([2, -1, 3], [1, 1, 1])), [2, 1, 4, 2, 3])
    c, s_ = sp.cos(th), sp.sin(th)
    comprobar("Ej. 10 cos3θ", sp.simplify(sp.cos(3 * th) - (c ** 3 - 3 * c * s_ ** 2)), 0)
    comprobar("Ej. 10 sin3θ", sp.simplify(sp.sin(3 * th) - (3 * c ** 2 * s_ - s_ ** 3)), 0)
    a, b = sp.symbols("a b", positive=True)
    comprobar("T: ∫e^{-ax}cos bx = a/(a²+b²)", sp.simplify(sp.integrate(sp.exp(-a * x) * sp.cos(b * x), (x, 0, sp.oo)) - a / (a ** 2 + b ** 2)), 0)
    r = sp.Symbol("r", positive=True)
    serie = sp.re(sp.expand_complex(1 / (1 - r * sp.exp(I * th))))
    comprobar("Ej. 17a Σ r^n cos nθ", sp.simplify(serie - (1 - r * sp.cos(th)) / (1 - 2 * r * sp.cos(th) + r ** 2)), 0)
    comprobar_num("Ej. 17b = 4/5", sum(0.5 ** q * np.cos(np.pi * q / 2) for q in range(200)), 0.8)
    comprobar("Ej. 17c ∫e^{-2x} sin3x = 3/13", sp.integrate(sp.exp(-2 * x) * sp.sin(3 * x), (x, 0, sp.oo)), sp.Rational(3, 13))
    comprobar_num("Ej. 07 polar (a) módulo 2.83", abs(-2 + 2j), 2.8284, tol=1e-4)


def test_destacado_ortogonalidad_delta():
    """Destacado (Clave de examen): int_<X0> e^{j k xi0 x} dx = X0 delta(k), simbólico en X0 y x1."""
    X0s, x1 = sp.symbols("X_0 x_1", positive=True)
    xi0s = 2 * sp.pi / X0s
    for k in range(-3, 4):
        integ = sp.integrate(sp.exp(j * k * xi0s * x), (x, x1, x1 + X0s))
        comprobar(f"Destacado int e^(j{k} xi0 x) = X0 delta({k})", sp.simplify(integ), X0s if k == 0 else 0,
                  vars_=[X0s, x1])


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    raise SystemExit(resumen())
