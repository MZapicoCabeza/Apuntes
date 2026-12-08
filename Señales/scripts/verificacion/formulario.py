"""Verificación simbólica de todas las fórmulas de src/formulario.tex.

Ejecutar desde la raíz del proyecto:
    .venv/bin/python -u scripts/verificacion/formulario.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import sympy as sp
from sys_helpers import (
    Omega,
    comprobar,
    dsf_vc,
    dsf_vd,
    j,
    m,
    n,
    resumen,
    s,
    sinc,
    tf_vc,
    u,
    x,
    xi,
    z,
)


def main():
    r = sp.Symbol("r")
    N = sp.Symbol("N", integer=True, nonnegative=True)

    # 1. Series geométricas y aritméticas
    comprobar("B1: sum_{m=0}^N r^m", sp.summation(r ** m, (m, 0, 7)), (1 - r ** 8) / (1 - r))
    comprobar("B1: sum_{m=1}^N r^m", sp.summation(r ** m, (m, 1, 7)), (r - r ** 8) / (1 - r))
    comprobar("B1: sum_{m=-N}^N r^m", sp.summation(r ** m, (m, -4, 4)), (r ** (-4) - r ** 5) / (1 - r))
    a0, d = sp.symbols("a0 d")
    N1, N2 = 3, 11
    arith = sum(a0 + k * d for k in range(N1, N2 + 1))
    comprobar("B1: serie aritmética corregida", arith, (N2 - N1 + 1) * ((a0 + N1 * d) + (a0 + N2 * d)) / 2)

    # 3. DSF-VC pares
    comprobar("B3: Π_{0,Δ} (X0=5, Δ=2, m=3)",
              sp.integrate(sp.exp(-j * 3 * (2 * sp.pi / 5) * x), (x, -1, 1)) / 5,
              sp.Rational(2, 5) * sinc(3 * sp.pi * sp.Rational(2, 5)))
    tri = sp.Piecewise((1 + x, (x >= -1) & (x < 0)), (1 - x, (x >= 0) & (x <= 1)), (0, True))
    comprobar("B3: Λ_{0,2} (X0=5, m=2)",
              dsf_vc(tri, 5, 2, x_ini=-sp.Rational(5, 2)),
              sp.Rational(2, 10) * sinc(2 * sp.pi * sp.Rational(2, 10)) ** 2)

    # 4. TF-VC pares
    al = sp.Symbol("alpha", positive=True)
    comprobar("B4: Π(x/Δ) -> Δ sinc(Δξ/2)",
              sp.integrate(sp.exp(-j * xi * x), (x, -al / 2, al / 2)),
              al * sinc(al * xi / 2))
    comprobar("B4: Λ(x/2) -> sinc^2(ξ/2)",
              sp.integrate((1 - sp.Abs(x)) * sp.exp(-j * xi * x), (x, -1, 1)),
              sinc(xi / 2) ** 2)
    for k_ord in [1, 2, 3, 4]:
        comprobar(f"B4: x^{k_ord-1}/(k-1)! e^{{-αx}}u(x)",
                  sp.integrate(x ** (k_ord - 1) / sp.factorial(k_ord - 1) * sp.exp(-(al + j * xi) * x), (x, 0, sp.oo)),
                  1 / (al + j * xi) ** k_ord)

    # 5. DSF-VD pulso discreto Π_{2N+1} (N=2, N0=9)
    per9 = [1, 1, 1, 0, 0, 0, 0, 1, 1]  # n=0,1,2 and n=-2,-1 (7,8)
    a_vd = dsf_vd(per9)
    for mv in [1, 2, 3, 4]:
        Om0 = 2 * sp.pi / 9
        comprobar(f"B5: Π_5 (N0=9) m={mv}", a_vd[mv], sp.sin(mv * Om0 * sp.Rational(5, 2)) / (9 * sp.sin(mv * Om0 / 2)))
    comprobar("B5: Π_5 (N0=9) m=0", a_vd[0], sp.Rational(5, 9))

    # 6. TF-VD pares
    comprobar("B6: Π_{2N+1}(n) (N=3)",
              sum(sp.exp(-j * Omega * k) for k in range(-3, 4)),
              sp.sin(sp.Rational(7, 2) * Omega) / sp.sin(Omega / 2))
    a_r = sp.Rational(1, 3)
    q = sp.Symbol("q", positive=True)
    for p_ord in [1, 2, 3]:
        # Suma de serie de potencias |q| < 1 (q = a e^{-j Omega})
        lhs = sp.summation(sp.binomial(n + p_ord - 1, p_ord - 1) * q ** n, (n, 0, sp.oo))
        # Evaluar en q = 1/3 (convergente) y además verificar numéricamente con complejo
        comprobar(f"B6: binom(n+{p_ord-1},{p_ord-1}) q^n en q=1/3",
                  lhs.subs(q, a_r), 1 / (1 - a_r) ** p_ord)
        w_val = 0.73
        qv = complex(float(a_r) * sp.exp(-j * w_val))
        num_sum = sum(float(sp.binomial(k + p_ord - 1, p_ord - 1)) * (qv ** k) for k in range(80))
        comprobar(f"B6: binom(n+{p_ord-1},{p_ord-1}) a^n e^{{-jΩn}} numérico",
                  num_sum, 1 / (1 - qv) ** p_ord, tol=1e-7)

    # 7. Laplace bilateral (causal y anticausal)
    s_pos = sp.Symbol("sp_", positive=True)
    s_neg = sp.Symbol("sn_", negative=True)
    for k_ord in [1, 2, 3, 4]:
        # Causal Re(s) > -alpha (usamos alpha=1, s=s_pos > 0)
        comprobar(f"B7: causal n={k_ord}",
                  sp.integrate(x ** (k_ord - 1) / sp.factorial(k_ord - 1) * sp.exp(-(s_pos + 1) * x), (x, 0, sp.oo)),
                  1 / (s_pos + 1) ** k_ord)
        # Anticausal Re(s) < -alpha (usamos alpha=1, s=-2+s_neg < -1)
        sn = -2 + s_neg
        comprobar(f"B7: anticausal -x^{k_ord-1}/(n-1)! e^{{-αx}}u(-x)",
                  sp.integrate(-x ** (k_ord - 1) / sp.factorial(k_ord - 1) * sp.exp(-(sn + 1) * x), (x, -sp.oo, 0)),
                  1 / (sn + 1) ** k_ord)
    w0 = sp.Symbol("xi0", real=True)
    comprobar("B7: e^{-αx} cos(ξ0 x) u(x)",
              sp.integrate(sp.exp(-(al + s_pos) * x) * sp.cos(w0 * x), (x, 0, sp.oo)),
              (s_pos + al) / ((s_pos + al) ** 2 + w0 ** 2))
    comprobar("B7: e^{-αx} sin(ξ0 x) u(x)",
              sp.integrate(sp.exp(-(al + s_pos) * x) * sp.sin(w0 * x), (x, 0, sp.oo)),
              w0 / ((s_pos + al) ** 2 + w0 ** 2))

    # 8. Transformada Z bilateral (causal y anticausal)
    # Causal |z| > |a|: a=1/2, z=2
    comprobar("B8: a^n u(n) en z=2", sp.summation((sp.Rational(1, 2) / 2) ** n, (n, 0, sp.oo)), 1 / (1 - sp.Rational(1, 4)))
    comprobar("B8: n a^n u(n) en z=2", sp.summation(n * (sp.Rational(1, 2) / 2) ** n, (n, 0, sp.oo)),
              sp.Rational(1, 4) / (1 - sp.Rational(1, 4)) ** 2)
    # Anticausal |z| < |a|: a=2, z=1/2
    comprobar("B8: -a^n u(-n-1) en z=1/2", -sp.summation((2 / sp.Rational(1, 2)) ** (-n), (n, 1, sp.oo)),
              1 / (1 - 2 / sp.Rational(1, 2)))
    comprobar("B8: -n a^n u(-n-1) en z=1/2", -sp.summation((-n) * (2 / sp.Rational(1, 2)) ** (-n), (n, 1, sp.oo)),
              (2 / sp.Rational(1, 2)) / (1 - 2 / sp.Rational(1, 2)) ** 2)
    # Sinusoides amortiguadas: a=1/2, Omega0=pi/3, z=2
    Om0_v = sp.pi / 3
    a_v, z_v = sp.Rational(1, 2), sp.Integer(2)
    comprobar("B8: a^n cos(Ω0 n) u(n)",
              sp.summation((a_v / z_v) ** n * sp.cos(Om0_v * n), (n, 0, sp.oo)),
              (1 - a_v / z_v * sp.cos(Om0_v)) / (1 - 2 * a_v / z_v * sp.cos(Om0_v) + (a_v / z_v) ** 2))
    comprobar("B8: a^n sin(Ω0 n) u(n)",
              sp.summation((a_v / z_v) ** n * sp.sin(Om0_v * n), (n, 0, sp.oo)),
              (a_v / z_v * sp.sin(Om0_v)) / (1 - 2 * a_v / z_v * sp.cos(Om0_v) + (a_v / z_v) ** 2))

    raise SystemExit(resumen())


if __name__ == "__main__":
    main()
