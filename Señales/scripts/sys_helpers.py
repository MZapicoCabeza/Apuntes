"""Utilidades de verificación con las CONVENCIONES DEL CURSO (ver CLAUDE.md).

    from sys_helpers import *

- VC: variable x, pulsación xi.  TF: F(xi) = ∫ f(x) e^{-j xi x} dx  (1/2π en síntesis)
- DSF VC: a(m) = (1/X0) ∫_{<X0>} f0(x) e^{-j m xi0 x} dx
- VD: n, Omega.  TF VD: X(Ω) = Σ x(n) e^{-jΩn};  DSF VD: a(m) = (1/N0) Σ_{<N0>} ...
- DFT: X_d(m) = Σ_{n=0}^{N-1} x(n) e^{-j m 2π n / N}  (1/N en síntesis)
- sinc(u) = sin(u)/u  (NO normalizada)
- Laplace y Z bilaterales.

Cada test de scripts/verificacion/temaNN.py debe usar `comprobar(...)` para que
el informe final sea uniforme.
"""
from __future__ import annotations

import numpy as np
import sympy as sp
from scipy import integrate, signal

# --- Símbolos estándar -------------------------------------------------------
x, xp, xi, tau = sp.symbols("x x' xi tau", real=True)
s = sp.Symbol("s")
z = sp.Symbol("z")
n, m, k = sp.symbols("n m k", integer=True)
Omega = sp.Symbol("Omega", real=True)
j = sp.I
u = sp.Heaviside  # escalón u(x)
delta = sp.DiracDelta


def sinc(arg):
    """sinc NO normalizada del curso: sin(u)/u (vale 1 en 0)."""
    return sp.sinc(arg)  # sympy.sinc ya es sin(u)/u


def Pi(arg):
    """Pulso rectangular Π(arg): 1 si |arg| < 1/2."""
    return sp.Piecewise((1, sp.Abs(arg) < sp.Rational(1, 2)), (0, True))


def Lambda(arg):
    """Pulso triangular Λ(arg): base total 1 (|arg| < 1/2), altura 1.
    Así Λ(x/Δ) tiene base Δ, como en el curso."""
    return sp.Piecewise((1 - 2 * sp.Abs(arg), sp.Abs(arg) < sp.Rational(1, 2)), (0, True))


# --- Comparación robusta -----------------------------------------------------
def iguales(a, b, vars_=None, muestras=12, tol=1e-8) -> bool:
    """True si a == b simbólicamente o, si no se puede decidir, numéricamente
    en puntos aleatorios de las variables libres."""
    a, b = sp.sympify(a), sp.sympify(b)
    # Valores lógicos (p. ej. sp.And(...) frente a sp.true): comparación directa
    if isinstance(a, sp.logic.boolalg.Boolean) or isinstance(b, sp.logic.boolalg.Boolean):
        return bool(sp.simplify(a) == sp.simplify(b))
    # Matrices / vectores: elemento a elemento
    if isinstance(a, sp.MatrixBase) or isinstance(b, sp.MatrixBase):
        a, b = sp.Matrix(a), sp.Matrix(b)
        return a.shape == b.shape and all(iguales(p, q, vars_, muestras, tol) for p, q in zip(a, b))
    try:
        if sp.simplify(a - b) == 0:
            return True
    except Exception:
        pass
    libres = sorted((a.free_symbols | b.free_symbols) if vars_ is None else vars_, key=str)
    rng = np.random.default_rng(0)
    for _ in range(muestras):
        sub = {v: (int(rng.integers(-7, 8)) if v.is_integer else rng.uniform(0.3, 2.7)) for v in libres}
        try:
            va, vb = complex(sp.N(a.subs(sub))), complex(sp.N(b.subs(sub)))
        except TypeError:  # expresión sin evaluar (integral/transformada no resuelta)
            return False
        if not np.isclose(va, vb, rtol=tol, atol=tol):
            return False
    return True


_RESULTADOS: list[tuple[str, bool, str]] = []


def comprobar(nombre: str, obtenido, esperado, **kw) -> bool:
    ok = iguales(obtenido, esperado, **kw)
    _RESULTADOS.append((nombre, ok, "" if ok else f"obtenido={obtenido}  esperado={esperado}"))
    print(f"[{'OK ' if ok else 'FALLO'}] {nombre}" + ("" if ok else f"\n       obtenido: {obtenido}\n       esperado: {esperado}"))
    return ok


def comprobar_num(nombre: str, obtenido, esperado, tol=1e-6) -> bool:
    ok = bool(np.allclose(np.asarray(obtenido, dtype=complex), np.asarray(esperado, dtype=complex), atol=tol, rtol=tol))
    _RESULTADOS.append((nombre, ok, ""))
    print(f"[{'OK ' if ok else 'FALLO'}] {nombre}" + ("" if ok else f"\n       obtenido: {obtenido}\n       esperado: {esperado}"))
    return ok


def resumen() -> int:
    """Imprime el resumen y devuelve el código de salida (0 si todo pasa)."""
    fallos = [r for r in _RESULTADOS if not r[1]]
    print(f"\n{len(_RESULTADOS) - len(fallos)}/{len(_RESULTADOS)} comprobaciones correctas")
    for nombre, _, det in fallos:
        print(f"  FALLO: {nombre} {det}")
    return 1 if fallos else 0


# --- Variable continua -------------------------------------------------------
_K = sp.Symbol("K", real=True)  # frecuencia ordinaria interna de sympy (ξ = 2πK)


def tf_vc(f, var=x, w=xi):
    """TF del curso: F(ξ) = ∫ f(x) e^{-jξx} dx.
    sympy usa ∫ f e^{-j2πKx} dx, así que basta con K = ξ/2π."""
    return sp.simplify(sp.fourier_transform(f, var, _K).subs(_K, w / (2 * sp.pi)))


def itf_vc(F, w=xi, var=x):
    """TF inversa del curso: f(x) = (1/2π) ∫ F(ξ) e^{jξx} dξ = ∫ F(2πK) e^{j2πKx} dK."""
    res = sp.inverse_fourier_transform(F.subs(w, 2 * sp.pi * _K), _K, var)
    if res.has(sp.InverseFourierTransform):
        raise ValueError("sympy no resuelve esta TF inversa: comprueba en sentido directo "
                         "(tf_vc del resultado propuesto) o numéricamente.")
    return sp.simplify(res)


def tf_vc_num(f, xi_val, lim=np.inf):
    """TF numérica en un punto (f: función numpy de x real)."""
    re = integrate.quad(lambda t: (f(t) * np.exp(-1j * xi_val * t)).real, -lim, lim, limit=400)[0]
    im = integrate.quad(lambda t: (f(t) * np.exp(-1j * xi_val * t)).imag, -lim, lim, limit=400)[0]
    return re + 1j * im


def dsf_vc(f0, X0, mm=m, var=x, x_ini=0):
    """Coeficiente a(m) = (1/X0) ∫_{x_ini}^{x_ini+X0} f0(x) e^{-j m ξ0 x} dx."""
    xi0 = 2 * sp.pi / X0
    return sp.simplify(sp.integrate(f0 * sp.exp(-j * mm * xi0 * var), (var, x_ini, x_ini + X0)) / X0)


def conv_vc(f, g, var=x):
    """(f*g)(x) = ∫ f(x') g(x - x') dx'."""
    return sp.simplify(sp.integrate(f.subs(var, xp) * g.subs(var, var - xp), (xp, -sp.oo, sp.oo)))


def correlacion_vc(f, g, var=x):
    """R_fg(x) = ∫ f(x + x') g*(x') dx'  (convención del curso)."""
    return sp.simplify(sp.integrate(f.subs(var, var + xp) * sp.conjugate(g.subs(var, xp)), (xp, -sp.oo, sp.oo)))


def energia_vc(f, var=x):
    return sp.simplify(sp.integrate(sp.Abs(f) ** 2, (var, -sp.oo, sp.oo)))


def laplace_bilateral(f, var=x):
    """F(s) = ∫_{-∞}^{∞} f(x) e^{-sx} dx. Devuelve (F, condición que da sympy).
    OJO: la condición de sympy NO es una ROC fiable; la ROC se deduce a mano
    (polos + lado del soporte) y se comprueba evaluando la integral numéricamente
    en un punto s0 dentro y otro fuera de la ROC propuesta."""
    res = sp.integrate(f * sp.exp(-s * var), (var, -sp.oo, sp.oo), conds="separate")
    return (res[0], res[1]) if isinstance(res, tuple) else (res, True)


def fracciones_simples(F, var=s):
    return sp.apart(sp.together(F), var)


def residuos(num, den):
    """Fracciones simples numéricas (scipy.signal.residue): (r, p, k)."""
    return signal.residue(num, den)


# --- Variable discreta -------------------------------------------------------
def dtft_finita(valores: dict[int, object], W=Omega):
    """X(Ω) = Σ x(n) e^{-jΩn} para secuencias de soporte finito {n: x(n)}."""
    return sp.simplify(sum(v * sp.exp(-j * W * nn) for nn, v in valores.items()))


def dtft(xn, var=n, W=Omega, ini=-sp.oo, fin=sp.oo):
    """X(Ω) = Σ_{n=ini}^{fin} x(n) e^{-jΩn} (suma simbólica)."""
    return sp.simplify(sp.summation(xn * sp.exp(-j * W * var), (var, ini, fin)))


def dsf_vd(periodo: list, mm=None):
    """a(m) = (1/N0) Σ_{n=0}^{N0-1} x0(n) e^{-j m Ω0 n}. Devuelve la lista de a(0..N0-1)
    (numérico, exacto vía sympy si los valores son simbólicos)."""
    N0 = len(periodo)
    idx = range(N0) if mm is None else [mm]
    return [sp.nsimplify(sp.simplify(sum(periodo[q] * sp.exp(-j * 2 * sp.pi * mi * q / N0) for q in range(N0)) / N0))
            for mi in idx]


def dft(xs):
    """DFT del curso (= numpy.fft.fft): sin factor en el análisis."""
    return np.fft.fft(np.asarray(xs, dtype=complex))


def idft(X):
    return np.fft.ifft(np.asarray(X, dtype=complex))


def conv_vd(a, b):
    """Convolución lineal de secuencias finitas (listas desde su primer índice)."""
    return np.convolve(a, b)


def conv_circular(a, b):
    N = max(len(a), len(b))
    return np.real_if_close(np.fft.ifft(np.fft.fft(a, N) * np.fft.fft(b, N)))


def z_bilateral(xn, var=n, ini=-sp.oo, fin=sp.oo):
    """X(z) = Σ x(n) z^{-n}. Devuelve la suma (sympy indica la condición de convergencia
    en forma Piecewise cuando la conoce)."""
    return sp.summation(xn * z ** (-var), (var, ini, fin))


def energia_vd(xn, var=n):
    return sp.simplify(sp.summation(sp.Abs(xn) ** 2, (var, -sp.oo, sp.oo)))


if __name__ == "__main__":
    # Prueba de humo de las convenciones.
    a = sp.Symbol("a", positive=True)
    comprobar("TF e^{-ax}u(x) = 1/(a+jξ)", tf_vc(sp.exp(-a * x) * u(x)), 1 / (a + j * xi))
    comprobar("TF inversa (ida y vuelta) de e^{-x²}", itf_vc(tf_vc(sp.exp(-x**2))), sp.exp(-x**2))
    comprobar("TF e^{-a|x|} = 2a/(a²+ξ²)", tf_vc(sp.exp(-a * sp.Abs(x))), 2 * a / (a**2 + xi**2))
    comprobar_num("TF Π(x/2) en ξ=1.3 = 2 sinc(1.3)",
                  tf_vc_num(lambda t: 1.0 * (abs(t) < 1), 1.3, lim=1), 2 * np.sin(1.3) / 1.3)
    comprobar("DSF onda cuadrada (X0=2π, m=1) = 1/π",
              dsf_vc(sp.Piecewise((1, x < sp.pi / 2), (0, x < 3 * sp.pi / 2), (1, True)), 2 * sp.pi, 1), 1 / sp.pi)
    comprobar("DTFT de a^n u(n) = 1/(1-a e^{-jΩ})",
              dtft(sp.Rational(1, 2) ** n, ini=0), 1 / (1 - sp.exp(-j * Omega) / 2))
    comprobar_num("Convolución discreta [1,1]*[1,2,1]", conv_vd([1, 1], [1, 2, 1]), [1, 3, 3, 1])
    comprobar("DSF VD de [1,0,0,0]: a(m)=1/4", dsf_vd([1, 0, 0, 0])[2], sp.Rational(1, 4))
    F, roc = laplace_bilateral(sp.exp(-2 * x) * u(x))
    comprobar("Laplace e^{-2x}u(x) = 1/(s+2)", F, 1 / (s + 2))
    comprobar("Fracciones simples", fracciones_simples(1 / ((s + 1) * (s + 2))), 1 / (s + 1) - 1 / (s + 2))
    comprobar("Correlación de e^{-|x|} consigo misma en x=0 = 1",
              correlacion_vc(sp.exp(-sp.Abs(x)), sp.exp(-sp.Abs(x))).subs(x, 0), 1)
    raise SystemExit(resumen())
