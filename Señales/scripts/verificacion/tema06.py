"""Verificación simbólica y numérica del Tema 06: DSF en variable continua.

Ejecutar desde la raíz del proyecto:
    .venv/bin/python -u scripts/verificacion/tema06.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import sympy as sp
from scipy import integrate
from sys_helpers import (
    Pi,
    Lambda,
    comprobar,
    comprobar_num,
    dsf_vc,
    j,
    m,
    resumen,
    sinc,
    x,
    xi,
)


def dsf_num(f, X0, m_val, x_ini=0.0):
    xi0 = 2.0 * np.pi / X0
    re = integrate.quad(lambda t: (f(t) * np.exp(-1j * m_val * xi0 * t)).real, x_ini, x_ini + X0, limit=300)[0]
    im = integrate.quad(lambda t: (f(t) * np.exp(-1j * m_val * xi0 * t)).imag, x_ini, x_ini + X0, limit=300)[0]
    return (re + 1j * im) / X0


# =====================================================================
# 1. TEORÍA Y EJEMPLOS
# =====================================================================
def test_teoria():
    # Ortogonalidad base {e^{j m xi0 x}}
    X0 = sp.Symbol("X0", positive=True)
    xi0 = 2 * sp.pi / X0
    comprobar("Teoría: norma ||e^{jm xi0 x}||^2 = X0",
              sp.integrate(sp.exp(j * 3 * xi0 * x) * sp.exp(-j * 3 * xi0 * x), (x, 0, X0)), X0)
    comprobar("Teoría: ortogonalidad m=2, n=-1 -> 0",
              sp.integrate(sp.exp(j * 2 * xi0 * x) * sp.exp(-j * (-1) * xi0 * x), (x, 0, X0)), 0)

    # Fenómeno de Gibbs: (1/pi) Si(pi) - 1/2 ≈ 0.08949
    si_pi = integrate.quad(lambda u: np.sin(u) / u, 0, np.pi)[0]
    comprobar_num("Teoría: constante de Gibbs ≈ 0.08949", si_pi / np.pi - 0.5, 0.0894898722, tol=1e-6)

    # Tren de pulsos Π_{0, Δ}(x) con X0=3, Δ=1
    for mv in [-3, -2, -1, 0, 1, 2, 3]:
        comprobar(f"Teoría: Π_{{0,1}} (X0=3) m={mv}",
                  dsf_vc(sp.Integer(1), 3, mv, x_ini=-sp.Rational(1, 2))
                  if False else sp.integrate(sp.exp(-j * mv * (2 * sp.pi / 3) * x), (x, -sp.Rational(1, 2), sp.Rational(1, 2))) / 3,
                  sp.Rational(1, 3) * sinc(mv * sp.pi / 3))

    # Tren de triángulos Λ_{0, Δ}(x) con X0=4, Δ=2 -> (Δ/(2X0)) sinc^2(m pi Δ/(2X0)) = (1/4) sinc^2(m pi/4)
    tri_f = sp.Piecewise((1 + x, (x >= -1) & (x < 0)), (1 - x, (x >= 0) & (x <= 1)), (0, True))
    for mv in [0, 1, 2, 3, 4]:
        comprobar(f"Teoría: Λ_{{0,2}} (X0=4) m={mv}",
                  dsf_vc(tri_f, 4, mv, x_ini=-2),
                  sp.Rational(1, 4) * sinc(mv * sp.pi / 4) ** 2)

    # Ejemplo tren de exponenciales e^{-a x / X0} en [0, X0)
    a_sym = sp.Symbol("a", positive=True)
    for mv in [0, 1, -2]:
        comprobar(f"Ejemplo tren exp (m={mv})",
                  dsf_vc(sp.exp(-a_sym * x / X0), X0, mv, x_ini=0),
                  (1 - sp.exp(-a_sym)) / (a_sym + j * 2 * sp.pi * mv))

    # Conversión trigonométrica <-> exponencial (errata corregida de slide 57/58)
    # sin(xi0 x): alpha(1)=0, beta(1)=1 -> a(1) = -j/2, a(-1) = +j/2
    al, be = sp.Integer(0), sp.Integer(1)
    comprobar("Teoría: errata signo slide 57 a(1) de sin", (al - j * be) / 2, -j / 2)
    comprobar("Teoría: errata signo slide 57 a(-1) de sin", (al + j * be) / 2, j / 2)

    # Ejemplo Oppenheim 3.9: f0(x) = ±cos(pi x / 2), X0=4 -> E0 = 2
    comprobar("Ejemplo Opp 3.9: E0[cos(pi x/2)] en X0=4 = 2",
              sp.integrate(sp.cos(sp.pi * x / 2) ** 2, (x, 0, 4)), 2)


# =====================================================================
# 2. EJERCICIOS BÁSICOS (1-12)
# =====================================================================
def test_basicos():
    # Ej 01: X0=8, a(±1)=2, a(3)=4j, a(-3)=-4j
    f01_exp = 2 * sp.exp(j * sp.pi * x / 4) + 2 * sp.exp(-j * sp.pi * x / 4) + 4 * j * sp.exp(j * 3 * sp.pi * x / 4) - 4 * j * sp.exp(-j * 3 * sp.pi * x / 4)
    f01_cos = 4 * sp.cos(sp.pi * x / 4) + 8 * sp.cos(3 * sp.pi * x / 4 + sp.pi / 2)
    comprobar("Ej 01: forma coseno-fase", sp.expand_complex(f01_exp), sp.expand_trig(f01_cos))

    # Ej 02: X0=8, a(1)=j, a(-1)=-j, a(±5)=2
    f02_exp = j * sp.exp(j * sp.pi * x / 4) - j * sp.exp(-j * sp.pi * x / 4) + 2 * sp.exp(j * 5 * sp.pi * x / 4) + 2 * sp.exp(-j * 5 * sp.pi * x / 4)
    f02_cos = 2 * sp.cos(sp.pi * x / 4 + sp.pi / 2) + 4 * sp.cos(5 * sp.pi * x / 4)
    comprobar("Ej 02: forma coseno-fase", sp.expand_complex(f02_exp), sp.expand_trig(f02_cos))

    # Ej 03: f0 = 2 + cos(2pi/3 x) + 4 sin(5pi/3 x), X0=6, xi0=pi/3
    f03 = 2 + sp.cos(2 * sp.pi * x / 3) + 4 * sp.sin(5 * sp.pi * x / 3)
    esperado03 = {0: 2, 2: sp.Rational(1, 2), -2: sp.Rational(1, 2), 5: -2 * j, -5: 2 * j, 1: 0, 3: 0}
    for mv, val in esperado03.items():
        comprobar(f"Ej 03: a({mv})", dsf_vc(f03, 6, mv), val)

    # Ej 04: 2 + cos(xi0 x) + cos^2(2 xi0 x) + sin(2 xi0 x), X0=2pi (xi0=1)
    f04 = 2 + sp.cos(x) + sp.cos(2 * x) ** 2 + sp.sin(2 * x)
    esp04 = {0: sp.Rational(5, 2), 1: sp.Rational(1, 2), -1: sp.Rational(1, 2),
             2: -j / 2, -2: j / 2, 4: sp.Rational(1, 4), -4: sp.Rational(1, 4), 3: 0}
    for mv, val in esp04.items():
        comprobar(f"Ej 04: a({mv})", dsf_vc(f04, 2 * sp.pi, mv), val)

    # Ej 05: +3/2 en (0,1), -3/2 en (1,2), X0=2
    f05 = sp.Piecewise((sp.Rational(3, 2), x < 1), (-sp.Rational(3, 2), True))
    for mv in [-3, -2, -1, 0, 1, 2, 3]:
        esp = 0 if mv % 2 == 0 else -3 * j / (mv * sp.pi)
        comprobar(f"Ej 05: a({mv})", dsf_vc(f05, 2, mv), esp)

    # Ej 06: realidad y paridad de f0,1, f0,2, f0,3
    xs = np.array([0.37, 1.83, -0.37, -1.83])
    ms1 = np.arange(0, 101)
    f61 = np.array([np.sum((0.5 ** ms1) * np.exp(1j * ms1 * 2 * np.pi / 50 * xv)) for xv in xs])
    ms2 = np.arange(-100, 101)
    f62 = np.array([np.sum(((-1.0) ** ms2) * np.exp(1j * ms2 * 2 * np.pi / 50 * xv)) for xv in xs])
    f63 = np.array([np.sum((1j * np.sin(ms2 * np.pi / 2)) * np.exp(1j * ms2 * 2 * np.pi / 50 * xv)) for xv in xs])
    comprobar("Ej 06: f0,1 no real", int(abs(f61[0].imag) > 1e-3), 1)
    comprobar("Ej 06: f0,2 real y par", int(np.allclose(f62.imag, 0) and np.isclose(f62[0], f62[2])), 1)
    comprobar("Ej 06: f0,3 real e impar", int(np.allclose(f63.imag, 0) and np.isclose(f63[0], -f63[2])), 1)

    # Ej 07: ±sqrt(2) sin(pi x), X0=2 -> P = 1
    comprobar("Ej 07: potencia media sqrt(2)sin(pi x) = 1",
              sp.integrate((sp.sqrt(2) * sp.sin(sp.pi * x)) ** 2, (x, 0, 2)) / 2, 1)

    # Ej 08: cos(2 pi x) con X0=3
    for mv in [-3, -1, 0, 1, 2, 3]:
        esp = sp.Rational(1, 2) if abs(mv) == 3 else 0
        comprobar(f"Ej 08: cos(2pi x) con X0=3, a({mv})", dsf_vc(sp.cos(2 * sp.pi * x), 3, mv), esp)

    # Ej 09 & Ej 10: umbrales de filtro
    comprobar("Ej 09: 12*8<=100 y 12*9>100", int((12 * 8 <= 100) and (12 * 9 > 100)), 1)
    comprobar("Ej 10: 14*17<250 y 14*18>=250", int((14 * 17 < 250) and (14 * 18 >= 250)), 1)

    # Ej 12: 1/sqrt(x) en (0,1] -> L1 = 2, L2 = oo
    comprobar("Ej 12: int_0^1 1/sqrt(x) dx = 2", sp.integrate(1 / sp.sqrt(x), (x, 0, 1)), 2)
    comprobar("Ej 12: int_0^1 1/x dx = oo", sp.integrate(1 / x, (x, 0, 1)), sp.oo)


# =====================================================================
# 3. EJERCICIOS MEDIOS (13-30)
# =====================================================================
def test_medios():
    # Ej 13: g0(x) = f0(1-x) + f0(x-1) sobre f0 de prueba con X0=5
    f13 = lambda t: np.exp(np.sin(2 * np.pi * t / 5)) + 0.4 * np.cos(4 * np.pi * t / 5 + 0.3)
    g13 = lambda t: f13(1 - t) + f13(t - 1)
    for mv in [-2, -1, 0, 1, 2]:
        am = dsf_num(f13, 5, mv)
        a_m = dsf_num(f13, 5, -mv)
        bm = dsf_num(g13, 5, mv)
        comprobar_num(f"Ej 13: b({mv}) = (a(m)+a(-m))e^{{-jm xi0}}", bm, (am + a_m) * np.exp(-1j * mv * 2 * np.pi / 5))

    # Ej 15(a)(i): diente de sierra x en (-1,1), X0=2
    for mv in [-2, -1, 0, 1, 2, 3]:
        esp = 0 if mv == 0 else j * (-1) ** mv / (mv * sp.pi)
        comprobar(f"Ej 15(a)(i): sierra m={mv}", dsf_vc(x, 2, mv, x_ini=-1), esp)

    # Ej 15(a)(ii): trapecio X0=6 en [-3,3]
    trap = sp.Piecewise((0, x < -2), (x + 2, x < -1), (1, x < 1), (2 - x, x < 2), (0, True))
    for mv in [0, 1, 2, 3, 4]:
        comprobar(f"Ej 15(a)(ii): trapecio m={mv}",
                  dsf_vc(trap, 6, mv, x_ini=-3),
                  sp.Rational(1, 2) * sinc(mv * sp.pi / 2) * sinc(mv * sp.pi / 6))

    # Ej 15(a)(iii): triángulo asimétrico X0=3: 2-2x en [0,1], x-1 en [1,3]
    tri_as = sp.Piecewise((2 - 2 * x, x < 1), (x - 1, True))
    for mv in [0, 1, 2, 3, 4]:
        esp = sp.Integer(1) if mv == 0 else 9 * (1 - sp.exp(-j * mv * 2 * sp.pi / 3)) / (4 * sp.pi ** 2 * mv ** 2)
        comprobar(f"Ej 15(a)(iii): tri asimétrico m={mv}", dsf_vc(tri_as, 3, mv), esp)

    # Ej 15(a)(v): pulsos bipolares X0=6: +1 en (-2,-1), -1 en (1,2)
    bip = sp.Piecewise((1, (x > -2) & (x < -1)), (-1, (x > 1) & (x < 2)), (0, True))
    for mv in [-3, -2, -1, 0, 1, 2, 3]:
        esp = (j / 3) * sp.sin(mv * sp.pi / 2) * sinc(mv * sp.pi / 6)
        comprobar(f"Ej 15(a)(v): pulsos bipolares m={mv}", dsf_vc(bip, 6, mv, x_ini=-3), esp)

    # Ej 15(a)(vi): escalera X0=3: 2 en (0,1), 1 en (1,2), 0 en (2,3)
    esc = sp.Piecewise((2, x < 1), (1, x < 2), (0, True))
    for mv in [0, 1, 2, 3]:
        esp = sp.Rational(1, 3) * sinc(mv * sp.pi / 3) * sp.exp(-j * mv * sp.pi / 3) + sp.Rational(2, 3) * sinc(2 * mv * sp.pi / 3) * sp.exp(-j * mv * 2 * sp.pi / 3)
        comprobar(f"Ej 15(a)(vi): escalera m={mv}", dsf_vc(esc, 3, mv), esp)

    # Ej 15(b): e^{-x} en (-1,1), X0=2
    for mv in [0, 1, -2]:
        comprobar(f"Ej 15(b): e^{{-x}} m={mv}",
                  dsf_vc(sp.exp(-x), 2, mv, x_ini=-1),
                  (-1) ** mv * sp.sinh(1) / (1 + j * mv * sp.pi))

    # Ej 15(c): sin(pi x) en [0,2], 0 en [2,4], X0=4
    f15c = sp.Piecewise((sp.sin(sp.pi * x), x <= 2), (0, True))
    for mv in [-3, -2, -1, 0, 1, 2, 3, 4]:
        if mv == 2:
            esp = -j / 4
        elif mv == -2:
            esp = j / 4
        elif mv % 2 == 0:
            esp = 0
        else:
            esp = 2 / (sp.pi * (4 - mv ** 2))
        comprobar(f"Ej 15(c): sin(pi x) semirrectificado m={mv}", dsf_vc(f15c, 4, mv), esp)

    # Ej 16(a),(b): verificación directa de DSF de las señales reconstruidas (X0=4)
    f16a = sp.Piecewise((sp.Rational(3, 4), (x > -sp.Rational(3, 2)) & (x < -sp.Rational(1, 2))), (-sp.Rational(1, 4), True))
    for mv in [0, 1, 2, 3]:
        esp = 0 if mv == 0 else j ** mv * sp.Rational(1, 4) * sinc(mv * sp.pi / 4)
        comprobar(f"Ej 16(a): inversa Π_{{0,1}}(x+1)-1/4 m={mv}", dsf_vc(f16a, 4, mv, x_ini=-2), esp)
    f16b = sp.Piecewise((sp.Rational(1, 2), (x > sp.Rational(7, 4)) & (x < sp.Rational(9, 4))), (0, True))
    for mv in [0, 1, 2, 3]:
        comprobar(f"Ej 16(b): inversa (1/2)Π_{{0,1/2}}(x-2) m={mv}",
                  dsf_vc(f16b, 4, mv, x_ini=0),
                  (-1) ** mv * sp.Rational(1, 16) * sinc(mv * sp.pi / 8))

    # Ej 17: onda triangular X0=2: x en (0,1), 2-x en (1,2)
    f17 = sp.Piecewise((x, x < 1), (2 - x, True))
    for mv in [0, 1, 2, 3, 5]:
        esp = sp.Rational(1, 2) if mv == 0 else (0 if mv % 2 == 0 else -2 / (sp.pi ** 2 * mv ** 2))
        comprobar(f"Ej 17: triangular X0=2 m={mv}", dsf_vc(f17, 2, mv), esp)

    # Ej 18: cos(4pi x) sin(4pi x) con X0=1/2
    for mv in [-2, -1, 0, 1, 2]:
        esp = -j / 4 if mv == 2 else (j / 4 if mv == -2 else 0)
        comprobar(f"Ej 18: producto cos*sin m={mv}",
                  dsf_vc(sp.cos(4 * sp.pi * x) * sp.sin(4 * sp.pi * x), sp.Rational(1, 2), mv), esp)

    # Ej 19(c): j(-j)^m (2/X0) sin(m pi/2) = 1/X0' para m impar, 0 par
    for mv in [-3, -2, -1, 0, 1, 2, 3]:
        val = sp.simplify(j * (-j) ** mv * 2 * sp.sin(mv * sp.pi / 2))
        esp = 0 if mv % 2 == 0 else 2
        comprobar(f"Ej 19(c): tren alterno por derivada m={mv}", val, esp)

    # Ej 22: f0(x)=cos(pi x / 3), X0=6 -> P = 1/2
    comprobar("Ej 22: potencia media cos(pi x/3) = 1/2",
              sp.integrate(sp.cos(sp.pi * x / 3) ** 2, (x, -3, 3)) / 6, sp.Rational(1, 2))

    # Ej 23(c): verificar f0,3 por armonicos m=0..5 directamente!
    f23_1 = sp.Piecewise((2 - 2 * x, x < 1), (0, True))
    f23_2 = sp.Piecewise((2, x < 1), (-2, x < 2), (0, True))
    f23_3 = sp.Piecewise((sp.Rational(3, 2) - x, x < 1), (0, x < 2), (x + sp.Rational(1, 2), True))
    a0_23 = dsf_vc(f23_1, 3, 0)
    d0_23 = dsf_vc(f23_2, 3, 0)
    comprobar("Ej 23(c): a(0)=1/3", a0_23, sp.Rational(1, 3))
    comprobar("Ej 23(c): d(0)=0", d0_23, 0)
    comprobar("Ej 23(c): c3(0) = 4(a(0)+d(0))", dsf_vc(f23_3, 3, 0), 4 * (a0_23 + d0_23))
    for mv in [1, 2, 3, 4]:
        # a1(m) = B(m) + j C(m) -> B(m) = Re(a1), a2(m) = E(m) + j F(m) -> E(m)=Re(a2), F(m)=Im(a2)
        # f0,3 has +2[(B+E/2)cos + F sin] -> c3(m) = (B + E/2) - j F
        a1m = sp.expand_complex(dsf_vc(f23_1, 3, mv))
        a2m = sp.expand_complex(dsf_vc(f23_2, 3, mv))
        Bm, Em, Fm = sp.re(a1m), sp.re(a2m), sp.im(a2m)
        comprobar(f"Ej 23(c): armónico m={mv} de f0,3",
                  dsf_vc(f23_3, 3, mv), (Bm + Em / 2) - j * Fm)

    # Ej 24: |cos x|, X0=pi
    for mv in [0, 1, 2, 3]:
        comprobar(f"Ej 24: |cos x| m={mv}",
                  dsf_vc(sp.cos(x), sp.pi, mv, x_ini=-sp.pi / 2),
                  2 * (-1) ** mv / (sp.pi * (1 - 4 * mv ** 2)))

    # Ej 25: H(xi)=4 sinc(4 xi) en m xi0 = m pi/4
    for mv in [-2, -1, 1, 2, 3]:
        comprobar(f"Ej 25: H(m pi/4)=0 para m={mv}", 4 * sinc(4 * mv * sp.pi / 4), 0)

    # Ej 26: g'+4g=f, H(xi)=1/(4+j xi)
    g26a = sp.cos(2 * sp.pi * x - sp.atan(sp.pi / 2)) / sp.sqrt(16 + 4 * sp.pi ** 2)
    comprobar("Ej 26(a): EDO g'+4g=cos(2pi x)",
              sp.simplify(sp.diff(g26a, x) + 4 * g26a - sp.cos(2 * sp.pi * x)), 0)

    # Ej 27: H(xi) de e^{-4|x|} = 8/(16+xi^2)
    H27 = sp.integrate(sp.exp(4 * x) * sp.exp(-j * xi * x), (x, -sp.oo, 0)) + sp.integrate(sp.exp(-4 * x) * sp.exp(-j * xi * x), (x, 0, sp.oo))
    comprobar("Ej 27: H(xi) de e^{-4|x|}", H27, 8 / (16 + xi ** 2))

    # Ej 28: circuito RL -> g'+g=cos(x) -> (1/sqrt(2)) cos(x - pi/4)
    g28 = sp.cos(x - sp.pi / 4) / sp.sqrt(2)
    comprobar("Ej 28(c): EDO RL g'+g=cos(x)", sp.simplify(sp.diff(g28, x) + g28 - sp.cos(x)), 0)

    # Ej 29: circuito RLC -> g''+g'+g=sin(x) -> -cos(x)
    g29 = -sp.cos(x)
    comprobar("Ej 29(c): EDO RLC g''+g'+g=sin(x)", sp.simplify(sp.diff(g29, x, 2) + sp.diff(g29, x) + g29 - sp.sin(x)), 0)

    # Ej 30: Parseval identidades pi^2/6 y pi^4/90
    comprobar("Ej 30(a): sum 1/m^2 = pi^2/6", sp.summation(1 / m ** 2, (m, 1, sp.oo)), sp.pi ** 2 / 6)
    comprobar("Ej 30(b): sum 1/(2r+1)^4 = pi^4/96", sp.summation(1 / (2 * m + 1) ** 4, (m, 0, sp.oo)), sp.pi ** 4 / 96)
    comprobar("Ej 30(b): sum 1/m^4 = pi^4/90", sp.summation(1 / m ** 4, (m, 1, sp.oo)), sp.pi ** 4 / 90)


# =====================================================================
# 4. EJERCICIOS DE EXAMEN (31-40)
# =====================================================================
def test_examen():
    # Ej 31: W0=1, W1=4 -> a(0)=5/3, a(1)=-1
    W0, W1 = sp.Integer(1), sp.Integer(4)
    comprobar("Ej 31: a(0)=(W0+W1)/3 = 5/3", (W0 + W1) / 3, sp.Rational(5, 3))
    comprobar("Ej 31: a(1)=(W0-W1)/3 = -1", (W0 - W1) / 3, -1)

    # Ej 32(b): armónica impar X0=2: x en (0,1), 1-x en (1,2)
    f32 = sp.Piecewise((x, x < 1), (1 - x, True))
    for mv in [-3, -2, -1, 0, 1, 2, 3]:
        esp = 0 if mv % 2 == 0 else -2 / (sp.pi ** 2 * mv ** 2) - j / (sp.pi * mv)
        comprobar(f"Ej 32(b): armónica impar m={mv}", dsf_vc(f32, 2, mv), esp)

    # Ej 33(b)(iii): envolvente w0(x)=e^{-|x|} en [-1,1], 0 en [1,2], X0=3
    w0 = sp.Piecewise((sp.exp(-sp.Abs(x)), sp.Abs(x) <= 1), (0, True))
    for mv in [0, 1, 2, 3]:
        esp = sp.Rational(2, 3) * (1 - sp.exp(-1) * sp.cos(2 * sp.pi * mv / 3) + (2 * sp.pi * mv / 3) * sp.exp(-1) * sp.sin(2 * sp.pi * mv / 3)) / (1 + (2 * sp.pi * mv / 3) ** 2)
        comprobar(f"Ej 33(b)(iii): envolvente e^{{-|x|}} m={mv}", dsf_vc(w0, 3, mv, x_ini=-1), esp)

    # Ej 34: alfa = 1/2 -> M0 = 1 da exactamente 90%
    al = sp.Rational(1, 2)
    P_ent = (1 + al ** 2) / (1 - al ** 2)
    P_sal = (1 + al ** 2 - 2 * al ** (2 * 1 + 2)) / (1 - al ** 2)
    comprobar("Ej 34: ratio energía para alpha=1/2, M=1 es 9/10", P_sal / P_ent, sp.Rational(9, 10))

    # Ej 36(c),(d): Euler-Cauchy x^2 f'' + x f'
    f36 = 10 * x ** (-10) + 3 * x + sp.Rational(1, 2) * x ** 4 + sp.pi
    g36 = sp.simplify(x ** 2 * sp.diff(f36, x, 2) + x * sp.diff(f36, x))
    comprobar("Ej 36(d): Euler-Cauchy salida", g36, 1000 * x ** (-10) + 3 * x + 8 * x ** 4)

    # Ej 37(a): 4 parejas ortogonalidad en (0,4)
    comprobar("Ej 37(a)(iii): int_0^4 sin(pi x/2) sin(pi x/2 + pi/4) = sqrt(2)",
              sp.integrate(sp.sin(sp.pi * x / 2) * sp.sin(sp.pi * x / 2 + sp.pi / 4), (x, 0, 4)), sp.sqrt(2))
    # Ej 37(c): ortonormalidad de (1/sqrt(X0))[cos(m xi0 x)+sin(m xi0 x)]
    X0 = sp.Symbol("X0", positive=True)
    xi0 = 2 * sp.pi / X0
    phi1 = (sp.cos(1 * xi0 * x) + sp.sin(1 * xi0 * x)) / sp.sqrt(X0)
    phi2 = (sp.cos(2 * xi0 * x) + sp.sin(2 * xi0 * x)) / sp.sqrt(X0)
    comprobar("Ej 37(c): norma phi1 = 1", sp.integrate(phi1 ** 2, (x, 0, X0)), 1)
    comprobar("Ej 37(c): <phi1, phi2> = 0", sp.integrate(phi1 * phi2, (x, 0, X0)), 0)

    # Ej 38(d): funciones de Walsh aproximando sin(pi x) en (0,1)
    w0 = sp.Integer(1)
    w1 = sp.Piecewise((1, x < sp.Rational(1, 2)), (-1, True))
    w2 = sp.Piecewise((1, x < sp.Rational(1, 4)), (-1, x < sp.Rational(3, 4)), (1, True))
    w3 = sp.Piecewise((1, x < sp.Rational(1, 4)), (-1, x < sp.Rational(1, 2)), (1, x < sp.Rational(3, 4)), (-1, True))
    w4 = sp.Piecewise((1, x < sp.Rational(1, 8)), (-1, x < sp.Rational(3, 8)), (1, x < sp.Rational(5, 8)), (-1, x < sp.Rational(7, 8)), (1, True))
    comprobar("Ej 38(d): Walsh a(0)", sp.integrate(sp.sin(sp.pi * x) * w0, (x, 0, 1)), 2 / sp.pi)
    comprobar("Ej 38(d): Walsh a(1)=0", sp.integrate(sp.sin(sp.pi * x) * w1, (x, 0, 1)), 0)
    comprobar("Ej 38(d): Walsh a(2)", sp.integrate(sp.sin(sp.pi * x) * w2, (x, 0, 1)), 2 * (1 - sp.sqrt(2)) / sp.pi)
    comprobar("Ej 38(d): Walsh a(3)=0", sp.integrate(sp.sin(sp.pi * x) * w3, (x, 0, 1)), 0)
    comprobar("Ej 38(d): Walsh a(4)", sp.integrate(sp.sin(sp.pi * x) * w4, (x, 0, 1)),
              (2 / sp.pi) * (1 - 2 * sp.cos(sp.pi / 8) + 2 * sp.cos(3 * sp.pi / 8)))

    # Ej 38(f),(g),(h): aproximación polinomial de e^x en (0,1)
    a0_s, a1_s = sp.symbols("a0 a1", real=True)
    E0 = sp.integrate((sp.exp(x) - a0_s) ** 2, (x, 0, 1))
    sol0 = sp.solve(sp.diff(E0, a0_s), a0_s)[0]
    comprobar("Ej 38(g): a(0) óptimo 1 término = e-1", sol0, sp.E - 1)
    E1 = sp.integrate((sp.exp(x) - a0_s - a1_s * x) ** 2, (x, 0, 1))
    sol1 = sp.solve([sp.diff(E1, a0_s), sp.diff(E1, a1_s)], [a0_s, a1_s])
    comprobar("Ej 38(h): a(0) óptimo 2 términos = 4e-10", sol1[a0_s], 4 * sp.E - 10)
    comprobar("Ej 38(h): a(1) óptimo 2 términos = 18-6e", sol1[a1_s], 18 - 6 * sp.E)

    # Ej 39(c): radio medio a(0) del contorno polar
    a0_num = 0.5 + integrate.quad(lambda th: 1.0 / (np.cos(th) + np.sin(th)), 0, np.pi / 2)[0] / np.pi
    comprobar_num("Ej 39(c): a(0) = 1/2 + (sqrt(2)/pi) ln(1+sqrt(2))",
                  a0_num, 0.5 + np.sqrt(2) / np.pi * np.log(1 + np.sqrt(2)), tol=1e-7)

    # Ej 40(a): convolución periódica Π_{0,1} * Π_{0,2} con X0=4 (trapecio altura 1, meseta [-1/2,1/2], base [-3/2,3/2])
    trap40 = sp.Piecewise((0, x < -sp.Rational(3, 2)), (x + sp.Rational(3, 2), x < -sp.Rational(1, 2)),
                          (1, x < sp.Rational(1, 2)), (sp.Rational(3, 2) - x, x < sp.Rational(3, 2)), (0, True))
    for mv in [0, 1, 2, 3]:
        comprobar(f"Ej 40(a): Π_{{0,1}} convc Π_{{0,2}} (X0=4) m={mv}",
                  dsf_vc(trap40, 4, mv, x_ini=-2),
                  sp.Rational(1, 2) * sinc(mv * sp.pi / 4) * sinc(mv * sp.pi / 2))

    # Ej 40(b): porcentaje potencia transmitida en W=7pi/5 para Π_{0,1} (X0=5)
    p_sal = 0.04 + (2 / np.pi ** 2) * (np.sin(np.pi / 5) ** 2 + np.sin(2 * np.pi / 5) ** 2 / 4 + np.sin(3 * np.pi / 5) ** 2 / 9)
    comprobar_num("Ej 40(b): porcentaje potencia = 88.10%", p_sal / 0.2 * 100, 88.10, tol=1e-2)

    # Ej 40(c): conversión trigonométrica -> exponencial
    f40c = 1 + 3 * sp.cos(2 * x) - 4 * sp.sin(2 * x) + 2 * sp.sin(4 * x)
    esp40c = {0: 1, 1: (3 + 4 * j) / 2, -1: (3 - 4 * j) / 2, 2: -j, -2: j}
    for mv, val in esp40c.items():
        comprobar(f"Ej 40(c): conversión trig->exp m={mv}", dsf_vc(f40c, sp.pi, mv), val)


def test_ampliacion_t6():
    """Verificación simbólica y numérica de los ejercicios ampliados ej:tema06-41..94."""
    # Ej 46 (Sol 3.6): Walsh ortonormalidad y coeficientes de x en [0,1)
    wal = np.array([
        [+1, +1, +1, +1, +1, +1, +1, +1],
        [+1, +1, +1, +1, -1, -1, -1, -1],
        [+1, +1, -1, -1, -1, -1, +1, +1],
        [+1, +1, -1, -1, +1, +1, -1, -1],
        [+1, -1, -1, +1, +1, -1, -1, +1],
        [+1, -1, -1, +1, -1, +1, +1, -1],
        [+1, -1, +1, -1, -1, +1, -1, +1],
    ], dtype=float)
    comprobar_num("Ej 46(a): Walsh ortonormal", (wal @ wal.T) / 8.0, np.eye(7))
    w_oct = [sp.Rational(2 * i + 1, 128) for i in range(8)]
    wal_c = [sum(int(wal[k, i]) * w_oct[i] for i in range(8)) for k in range(7)]
    for k_w, esp_w in enumerate([sp.Rational(1, 2), -sp.Rational(1, 4), 0, -sp.Rational(1, 8), 0, 0, 0]):
        comprobar(f"Ej 46(b): c_{k_w}", wal_c[k_w], esp_w)

    # Ej 60 (Sol 3.20): energía por periodo de tren de triángulos
    T_v = np.sqrt(150.0)
    ms = np.arange(-4000, 4001)
    cs = np.where(ms == 0, (1.0 / T_v) ** 2, (np.sin(ms * np.pi / T_v) / (ms * np.pi)) ** 2)
    comprobar_num("Ej 60(b): energía por periodo = 1/225", T_v * np.sum(cs ** 2), 1.0 / 225.0, tol=1e-6)

    # Ej 62 (Sol 3.23): convolución periódica y a_z(m) = a_f(m) a_g(m)
    z1 = -x ** 2 / 4 + x / 4 + sp.Rational(3, 16)
    z2 = x ** 2 / 4 - 3 * x / 4 + sp.Rational(9, 16)
    f23 = sp.Piecewise((1, sp.Abs(x) < sp.Rational(1, 2)), (0, True))
    g23 = sp.Piecewise((1 - x, (x >= 0) & (x < 1)), (0, True))
    for mv in [0, 1, 2, 3]:
        az = (sp.integrate(z1 * sp.exp(-j * mv * sp.pi * x), (x, -sp.Rational(1, 2), sp.Rational(1, 2)))
              + sp.integrate(z2 * sp.exp(-j * mv * sp.pi * x), (x, sp.Rational(1, 2), sp.Rational(3, 2)))) / 2
        af = dsf_vc(f23, 2, mv, x_ini=-1)
        ag = dsf_vc(g23, 2, mv, x_ini=0)
        comprobar(f"Ej 62: a_z({mv}) = a_f*a_g", sp.simplify(az - af * ag), 0)

    # Ej 75 (Sol 3.12 g, h, i)
    fg = sp.Piecewise((x / 2, (x >= 0) & (x < 2)), (0, True))
    for mv in [1, 2, 3]:
        comprobar(f"Ej 75(g) m={mv}", dsf_vc(fg, 4, mv, x_ini=0),
                  ((-1) ** mv - 1) / (2 * sp.pi ** 2 * mv ** 2) + j * (-1) ** mv / (2 * sp.pi * mv))
    fh = sp.Piecewise((1 + x, (x >= -1) & (x < 0)), (1 - x, (x >= 0) & (x <= 1)), (0, True))
    for mv in [0, 1, 2, 3]:
        comprobar(f"Ej 75(h) m={mv}", dsf_vc(fh, 3, mv, x_ini=-sp.Rational(3, 2)),
                  sp.Rational(1, 3) * sinc(mv * sp.pi / 3) ** 2)
    fi = sp.Piecewise((x + 1, (x >= -1) & (x < 0)), (x - 1, (x > 0) & (x <= 1)), (0, True))
    for mv in [1, 2, 3]:
        comprobar(f"Ej 75(i) m={mv}", dsf_vc(fi, 3, mv, x_ini=-sp.Rational(3, 2)),
                  (j / (mv * sp.pi)) * (1 - sinc(2 * mv * sp.pi / 3)))

    # Ej 76 (Sol 3.8): media onda cos(x)
    f76 = sp.Piecewise((sp.cos(x), (x >= -sp.pi / 2) & (x <= sp.pi / 2)), (0, True))
    comprobar("Ej 76: a(0)", dsf_vc(f76, 2 * sp.pi, 0, x_ini=-sp.pi), 1 / sp.pi)
    comprobar("Ej 76: a(1)", dsf_vc(f76, 2 * sp.pi, 1, x_ini=-sp.pi), sp.Rational(1, 4))
    for mv in [2, 3, 4]:
        esp = (-1) ** (mv // 2 + 1) / (sp.pi * (mv ** 2 - 1)) if mv % 2 == 0 else 0
        comprobar(f"Ej 76: a({mv})", dsf_vc(f76, 2 * sp.pi, mv, x_ini=-sp.pi), esp)

    # Ej 77 (Sol 3.10): |sin x|
    for mv in [0, 1, 2, 3]:
        comprobar(f"Ej 77: a({mv})", dsf_vc(sp.sin(x), sp.pi, mv, x_ini=0), 2 / (sp.pi * (1 - 4 * mv ** 2)))

    # Ej 79 (Hsu 5.62 / Sol 3.15): x^2 en (-pi, pi)
    comprobar("Ej 79: a(0) = pi^2/3", dsf_vc(x ** 2, 2 * sp.pi, 0, x_ini=-sp.pi), sp.pi ** 2 / 3)
    for mv in [1, 2, 3]:
        comprobar(f"Ej 79: a({mv})", dsf_vc(x ** 2, 2 * sp.pi, mv, x_ini=-sp.pi), 2 * (-1) ** mv / mv ** 2)

    # Ej 81 (Sol 3.42) y Ej 82 (Sol 3.43): senoide recortada
    x0_s = sp.Symbol("x0_s", positive=True)
    b3_42 = sp.simplify((4 / sp.pi) * (sp.integrate(sp.sin(x) * sp.sin(3 * x), (x, 0, x0_s))
                                       + sp.integrate(sp.sin(x0_s) * sp.sin(3 * x), (x, x0_s, sp.pi / 2))))
    comprobar("Ej 81: B_3(x0) = (4/(3pi)) sin(x0) cos^3(x0)",
              sp.trigsimp(b3_42 - sp.Rational(4, 3) / sp.pi * sp.sin(x0_s) * sp.cos(x0_s) ** 3), 0)
    comprobar("Ej 81: B_3'(pi/6) = 0", sp.diff(b3_42, x0_s).subs(x0_s, sp.pi / 6), 0)
    a3_43 = sp.simplify(sp.integrate(sp.sin(x) * sp.exp(-j * 3 * x), (x, 0, x0_s)) / sp.pi)
    comprobar("Ej 82: |a(3)|^2 = (sin^2(x0)/(2pi))^2",
              sp.simplify(sp.expand_complex(a3_43 * sp.conjugate(a3_43)) - (sp.sin(x0_s) ** 2 / (2 * sp.pi)) ** 2), 0)

    # Ej 94 (Opp 3.67): difusión del calor b_m'' = (j 4 pi m / k^2) b_m
    z_s, kap = sp.symbols("z_s kap", positive=True)
    bm_pos = sp.exp(-sp.sqrt(2 * sp.pi) * (1 + j) * z_s / kap)
    comprobar("Ej 94: EDO difusión m=1",
              sp.simplify(sp.diff(bm_pos, z_s, 2) - (j * 4 * sp.pi / kap ** 2) * bm_pos), 0)


# =====================================================================
# 6. FICHA DE EXAMEN (INDISPENSABLES_EXAMEN.md §3, Tema 6)
# =====================================================================
def test_ficha_examen():
    X0s = sp.Symbol("X0", positive=True)
    xi0s = 2 * sp.pi / X0s
    # Ortogonalidad destacada: ∫_{<X0>} e^{j k xi0 x} dx = X0 δ(k)
    for k in [-2, 0, 1, 3]:
        comprobar(f"Ficha: ∫ e^(j{k}ξ0x) = X0 δ({k})",
                  sp.integrate(sp.exp(j * k * xi0s * x), (x, 0, X0s)), X0s if k == 0 else 0)

    # Media onda: f0(x) = sgn(sin x) cumple f0(x+π) = -f0(x) => a(par) = 0 (incl. a(0))
    fq = sp.Piecewise((1, x < sp.pi), (-1, True))
    for mv in [0, 2, 4]:
        comprobar(f"Media onda: onda cuadrada a({mv}) = 0", dsf_vc(fq, 2 * sp.pi, mv), 0)
    # Contraejemplo «excepto m=0»: 1+cos(x) no cumple la simetría
    fc = lambda t: 1 + np.cos(t)
    comprobar_num("Errata Enero 2023: 1+cos x ≠ -(1+cos(x+π))", fc(0.3) + fc(0.3 + np.pi), 2.0)

    # Periodización: a(m) = F(m xi0)/X0 (dos pulsos de Enero 2024 C1, X0=12)
    fp = Pi(x - 2) + Pi((x - 5) / 3)
    Fp = lambda w: sinc(w / 2) * sp.exp(-j * 2 * w) + 3 * sinc(3 * w / 2) * sp.exp(-j * 5 * w)
    for mv in [1, 2, 5]:
        a_dir = sp.integrate(sp.exp(-j * mv * sp.pi / 6 * x), (x, sp.Rational(3, 2), sp.Rational(5, 2))) / 12 \
            + sp.integrate(sp.exp(-j * mv * sp.pi / 6 * x), (x, sp.Rational(7, 2), sp.Rational(13, 2))) / 12
        comprobar(f"Periodización Enero 2024: a({mv}) = F(mπ/6)/12", a_dir, Fp(mv * sp.pi / 6) / 12)
    comprobar("Periodización: a(0) = 4/12", dsf_vc(fp, 12, 0, x_ini=0), sp.Rational(1, 3))

    # Enero 2023 Ej.3 (c): f0 = x en (0,1), 1-x en (1,2)
    f3 = sp.Piecewise((x, x < 1), (1 - x, True))
    comprobar("Enero 2023 (c): a(0) = 0", dsf_vc(f3, 2, 0), 0)
    comprobar("Enero 2023 (c): a(2) = 0", dsf_vc(f3, 2, 2), 0)
    for mv in [1, 3, -5]:
        comprobar(f"Enero 2023 (c): a({mv})", dsf_vc(f3, 2, mv), -2 / (sp.pi ** 2 * mv ** 2) - j / (sp.pi * mv))
    # (e) g0 = |f0| diente de sierra de periodo 1 visto con X0 = 2
    g3 = sp.Piecewise((x, x < 1), (x - 1, True))
    comprobar("Enero 2023 (e): a_g(0) = 1/2", dsf_vc(g3, 2, 0), sp.Rational(1, 2))
    for mv in [1, 3]:
        comprobar(f"Enero 2023 (e): a_g({mv}) = 0", dsf_vc(g3, 2, mv), 0)
    for mv in [2, -4, 6]:
        comprobar(f"Enero 2023 (e): a_g({mv}) = j/(πm)", dsf_vc(g3, 2, mv), j / (sp.pi * mv))

    # Mayo 2024 (Datos) Ej.2: Σ sin^2(mπ/4)/m^2 = 3π^2/32 y fórmula general
    kk = sp.Symbol("kk", integer=True, positive=True)
    comprobar_num("Mayo 2024 D: Σ sin²(mπ/4)/m² = 3π²/32",
                  sum(np.sin(mm * np.pi / 4) ** 2 / mm ** 2 for mm in range(1, 400001)), 3 * np.pi ** 2 / 32, tol=1e-5)
    for al in [0.3, 1.0, 2.5]:
        comprobar_num(f"Σ sin²(mα)/m² = α(π-α)/2, α={al}",
                      sum(np.sin(mm * al) ** 2 / mm ** 2 for mm in range(1, 400001)), al * (np.pi - al) / 2, tol=1e-5)
    # coeficientes del tren con Δ/X0 = 1/4 (X0 = 8, Δ = 2)
    comprobar("Mayo 2024 D: a(0) = 1/4", sp.integrate(1, (x, -1, 1)) / 8, sp.Rational(1, 4))
    for mv in [1, 2, 3]:
        comprobar(f"Mayo 2024 D: a({mv}) = sin(mπ/4)/(mπ)",
                  sp.integrate(sp.exp(-j * mv * sp.pi / 4 * x), (x, -1, 1)) / 8, sp.sin(mv * sp.pi / 4) / (mv * sp.pi))
    comprobar("Mayo 2024 D: despeje (π²/2)(1/4-1/16)", sp.pi ** 2 / 2 * (sp.Rational(1, 4) - sp.Rational(1, 16)),
              3 * sp.pi ** 2 / 32)

    # Julio 2023 (Datos) Ej.1: Gibbs en sgn(sin x)
    for mv in [1, 3, -3]:
        comprobar(f"Gibbs: onda cuadrada a({mv}) = 2/(jπm)", dsf_vc(fq, 2 * sp.pi, mv), 2 / (j * sp.pi * mv))

    def S(xv, N):
        k = np.arange(1, N + 1, 2)
        return (4 / np.pi) * np.sin(np.outer(np.atleast_1d(xv), k)) @ (1 / k)

    tabla = {5: (np.pi / 6, 1.1884, 9.42, 0.4206), 20: (np.pi / 20, 1.1798, 8.99, 0.1272),
             100: (np.pi / 100, 1.1790, 8.95, 0.0255)}
    for N, (xp, pico, porc, d2) in tabla.items():
        Np = N if N % 2 else N - 1
        xs = np.linspace(1e-7, np.pi / 2, 400001)
        sN = S(xs, N)
        i = int(np.argmax(sN))
        comprobar_num(f"Gibbs N={N}: posición del pico π/(N'+1)", xs[i], xp, tol=1e-4)
        comprobar_num(f"Gibbs N={N}: pico", round(sN[i], 4), pico, tol=1e-9)
        comprobar_num(f"Gibbs N={N}: % del salto", round((sN[i] - 1) / 2 * 100, 2), porc, tol=1e-9)
        kodd = np.arange(1, N + 1, 2)
        dN2 = 2 * np.pi * (1 - 8 / np.pi ** 2 * np.sum(1 / kodd ** 2))
        comprobar_num(f"Gibbs N={N}: d_N^2", round(dN2, 4), d2, tol=1e-9)
        # d_N^2 por integración directa del error
        err = integrate.quad(lambda t: (np.sign(np.sin(t)) - S(t, N)[0]) ** 2, -np.pi, np.pi, limit=800, points=[0])[0]
        comprobar_num(f"Gibbs N={N}: d_N^2 integrando", err, dN2, tol=1e-5)
        # derivada cerrada: f_{0N}'(x) = (2/π) sin((N'+1)x)/sin x
        xt = 0.37
        comprobar_num(f"Gibbs N={N}: derivada en forma cerrada",
                      (4 / np.pi) * np.sum(np.cos(kodd * xt)), (2 / np.pi) * np.sin((Np + 1) * xt) / np.sin(xt))
    comprobar_num("Gibbs: (2/π) Si(π) ≈ 1,1790",
                  round(2 / np.pi * integrate.quad(lambda u: np.sin(u) / u, 0, np.pi)[0], 4), 1.1790, tol=1e-9)

    # Junio 2024 Ej.3
    Hj = lambda w: 1 - sp.Rational(w) ** 2 / 100 if abs(w) < 100 else 0
    comprobar("Junio 2024: H(±3) = 0,91", Hj(3), sp.Rational(91, 100))
    b0, b1 = sp.Rational(3) / (2 * sp.pi), sp.Integer(2) / (2 * sp.pi)
    g0 = b0 + b1 * (sp.exp(j * 3 * x) + sp.exp(-j * 3 * x))
    comprobar("Junio 2024: g0 = 3/(2π) + (2/π) cos 3x", g0, 3 / (2 * sp.pi) + 2 / sp.pi * sp.cos(3 * x))
    comprobar("Junio 2024: a(±1) = 100/(91π)", b1 / Hj(3), 100 / (91 * sp.pi))
    comprobar_num("Junio 2024: 200/(91π) ≈ 0,6996", round(float(200 / (91 * sp.pi)), 4), 0.6996, tol=1e-9)
    comprobar_num("Junio 2024: 3/(2π) ≈ 0,4775", round(float(3 / (2 * sp.pi)), 4), 0.4775, tol=1e-9)
    comprobar("Junio 2024: F(±3) = 2/0,91 = 200/91", 2 / Hj(3), sp.Rational(200, 91))
    f0j = 3 / (2 * sp.pi) + 200 / (91 * sp.pi) * sp.cos(3 * x)
    # la salida de f0j por H es g0
    comprobar("Junio 2024: H aplicado a f0 da g0",
              3 / (2 * sp.pi) * Hj(0) + 200 / (91 * sp.pi) * Hj(3) * sp.cos(3 * x), 3 / (2 * sp.pi) + 2 / sp.pi * sp.cos(3 * x))
    Pg = sp.integrate((3 / (2 * sp.pi) + 2 / sp.pi * sp.cos(3 * x)) ** 2, (x, 0, 2 * sp.pi / 3)) / (2 * sp.pi / 3)
    comprobar("Junio 2024: P[g0] = 17/(4π²) (dominio real)", Pg, 17 / (4 * sp.pi ** 2))
    comprobar("Junio 2024: P[g0] por Parseval", b0 ** 2 + 2 * b1 ** 2, 17 / (4 * sp.pi ** 2))
    comprobar_num("Junio 2024: P ≈ 0,4306", round(float(17 / (4 * sp.pi ** 2)), 4), 0.4306, tol=1e-9)
    comprobar("Junio 2024 (alt.): P[3+4cos3x] = 17",
              sp.integrate((3 + 4 * sp.cos(3 * x)) ** 2, (x, 0, 2 * sp.pi / 3)) / (2 * sp.pi / 3), 17)

    # Mayo 2025 (Datos) Práct.1
    f25 = sp.Piecewise((0, x < -4), (sp.Rational(3, 2) * (x + 4), x < -2), (3 - (x + 2) / 2, x < 0),
                       (2, x < 2), (4 - x, x < 4), (0, True))
    comprobar("Mayo 2025 D: área = 14", sp.integrate(f25, (x, -5, 5)), 14)
    comprobar("Mayo 2025 D: a(0) = 7/5", dsf_vc(f25, 10, 0, x_ini=-5), sp.Rational(7, 5))

    def a25(mv):
        return -sp.Rational(5, 2) / (sp.pi ** 2 * mv ** 2) * (
            sp.Rational(3, 2) * sp.exp(j * 4 * sp.pi * mv / 5) - 2 * sp.exp(j * 2 * sp.pi * mv / 5) + sp.Rational(1, 2)
            - sp.exp(-j * 2 * sp.pi * mv / 5) + sp.exp(-j * 4 * sp.pi * mv / 5))

    for mv in [1, 2, 3, -3, 4]:
        exacto = sp.integrate(f25 * sp.exp(-j * mv * sp.pi / 5 * x), (x, -5, 5)) / 10
        comprobar_num(f"Mayo 2025 D: a({mv}) por f''", complex(sp.N(a25(mv))), complex(sp.N(exacto)), tol=1e-9)
    comprobar_num("Mayo 2025 D: a(1) ≈ 0,6205+0,1665j", np.round(complex(sp.N(a25(1))), 4), 0.6205 + 0.1665j, tol=1e-9)
    a3 = complex(sp.N(a25(3)))
    comprobar_num("Mayo 2025 D: a(3) ≈ -0,10412-0,02993j", np.round(a3, 5), -0.10412 - 0.02993j, tol=1e-9)
    a3_alt = -5 / (18 * np.pi ** 2) * (1.5 * np.exp(2j * np.pi / 5) + np.exp(-2j * np.pi / 5) - 2 * np.exp(6j * np.pi / 5)
                                       - np.exp(-6j * np.pi / 5) + 0.5)
    comprobar_num("Mayo 2025 D: forma simplificada de a(3)", a3_alt, a3)
    comprobar_num("Mayo 2025 D: 10|a(3)| ≈ 1,0834", round(10 * abs(a3), 4), 1.0834, tol=1e-9)
    comprobar_num("Mayo 2025 D: arg a(3) ≈ -2,862", round(np.angle(a3), 3), -2.862, tol=1e-9)
    # H(mπ/5) = 5 si m=±3, 0 en otro caso
    for mv in range(-6, 7):
        Hm = sp.integrate(sp.cos(3 * sp.pi * x / 5) * sp.exp(-j * mv * sp.pi / 5 * x), (x, -5, 5))
        comprobar(f"Mayo 2025 D: H({mv}π/5)", Hm, 5 if abs(mv) == 3 else 0)
    w = sp.Symbol("w", real=True)
    Hcer = 5 * (sinc(5 * w - 3 * sp.pi) + sinc(5 * w + 3 * sp.pi))
    for wv in [0.4, 1.3, 2.2]:
        Hn = integrate.quad(lambda t: np.cos(3 * np.pi * t / 5) * np.cos(wv * t), -5, 5)[0]
        comprobar_num(f"Mayo 2025 D: H(ξ) cerrada en ξ={wv}", float(Hcer.subs(w, wv)), Hn)
    # salida por convolución directa (dominio real) en algunos puntos
    f25n = sp.lambdify(x, f25, "numpy")

    def f0per(t):
        return f25n(((t + 5) % 10) - 5)

    for xv in [0.0, 1.7, -3.2]:
        gconv = integrate.quad(lambda t: f0per(xv - t) * np.cos(3 * np.pi * t / 5), -5, 5, limit=400,
                               points=[xv + 4, xv + 2, xv, xv - 2, xv - 4])[0]
        gform = -1.0412 * np.cos(3 * np.pi * xv / 5) + 0.2993 * np.sin(3 * np.pi * xv / 5)
        comprobar_num(f"Mayo 2025 D: g0({xv}) por convolución", gconv, gform, tol=2e-4)
        comprobar_num(f"Mayo 2025 D: forma módulo-fase en {xv}",
                      1.0834 * np.cos(3 * np.pi * xv / 5 - 2.862), gform, tol=2e-4)


if __name__ == "__main__":
    test_teoria()
    test_basicos()
    test_medios()
    test_examen()
    test_ampliacion_t6()
    test_ficha_examen()
    raise SystemExit(resumen())
