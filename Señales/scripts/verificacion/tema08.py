"""Verificación simbólica y numérica exhaustiva de todos los ejercicios del Tema 8.
Ejecutar con: .venv/bin/python scripts/verificacion/tema08.py
"""
import math
from fractions import Fraction
import sympy as sp

n, k, m, a, b, alpha, beta, K, z = sp.symbols("n k m a b alpha beta K z")
ok_count = 0

def check(name, cond, detail=""):
    global ok_count
    if not cond:
        raise AssertionError(f"FALLO en {name}: {detail}")
    ok_count += 1

def conv_dict(d1, d2):
    out = {}
    for i, v1 in d1.items():
        for j, v2 in d2.items():
            out[i + j] = out.get(i + j, 0) + v1 * v2
    return {k: v for k, v in sorted(out.items()) if v != 0}

# =====================================================================
# BLOQUE I: Transformaciones y series geométricas
# =====================================================================
# Sol 6.1
x61 = {-2: -3, -1: 1, 0: 2, 1: -2, 2: 3, 3: -1}
f61 = lambda idx: x61.get(idx, 0)
check("Sol 6.1(a)", {i: f61(2 - i) for i in range(-1, 5)} == {-1: -1, 0: 3, 1: -2, 2: 2, 3: 1, 4: -3})
check("Sol 6.1(b)", {i: f61(3*i - 4) for i in range(-5, 6) if f61(3*i - 4) != 0} == {1: 1, 2: 3})
check("Sol 6.1(c)", {i: f61((2*i)//3 + 1) for i in range(-10, 11) if (2*i) % 3 == 0 and f61((2*i)//3 + 1) != 0} == {-3: 1, 0: -2, 3: -1})
check("Sol 6.1(d)", {i: f61(-(i + 8)//4) for i in range(-30, 15) if (i + 8) % 4 == 0 and f61(-(i + 8)//4) != 0} == {-20: -1, -16: 3, -12: -2, -8: 2, -4: 1, 0: -3})
check("Sol 6.1(e)", {i: f61(i**3) for i in range(-5, 6) if f61(i**3) != 0} == {-1: 1, 0: 2, 1: -2})
check("Sol 6.1(f)", {i: Fraction(f61(i) + f61(-i), 2) for i in range(-3, 4)} == {-3: Fraction(-1, 2), -2: 0, -1: Fraction(-1, 2), 0: 2, 1: Fraction(-1, 2), 2: 0, 3: Fraction(-1, 2)})
check("Sol 6.1(g)", {i: Fraction(f61(i) - f61(-i), 2) for i in range(-3, 4)} == {-3: Fraction(1, 2), -2: -3, -1: Fraction(3, 2), 0: 0, 1: Fraction(-3, 2), 2: 3, 3: Fraction(-1, 2)})
check("Sol 6.1(h)", {i: f61(2 - i) + f61(3*i - 4) for i in range(-1, 5)} == {-1: -1, 0: 3, 1: -1, 2: 5, 3: 1, 4: -3})

# Sol 6.2
x62 = {-1: Fraction(-1), 0: Fraction(1, 3), 1: Fraction(0), 2: Fraction(1), 3: Fraction(-3, 2), 4: Fraction(-1)}
f62 = lambda idx: x62.get(idx, Fraction(0))
check("Sol 6.2(a)", {i: f62(2 - i) for i in range(-2, 4)} == {-2: -1, -1: Fraction(-3, 2), 0: 1, 1: 0, 2: Fraction(1, 3), 3: -1})
check("Sol 6.2(b)", {i: f62(3*i - 4) for i in range(-5, 6) if f62(3*i - 4) != 0} == {1: -1, 2: 1})
check("Sol 6.2(c)", {i: f62((2*i)//3 + 1) for i in range(-10, 11) if (2*i) % 3 == 0 and f62((2*i)//3 + 1) != 0} == {-3: -1, 3: Fraction(-3, 2)})
check("Sol 6.2(d)", {i: f62(-(i + 8)//4) for i in range(-30, 10) if (i + 8) % 4 == 0 and f62(-(i + 8)//4) != 0} == {-24: -1, -20: Fraction(-3, 2), -16: 1, -8: Fraction(1, 3), -4: -1})
check("Sol 6.2(e)", {i: f62(i**3) for i in range(-5, 6) if f62(i**3) != 0} == {-1: -1, 0: Fraction(1, 3)})
check("Sol 6.2(f)", {i: (f62(i) + f62(-i))/2 for i in range(-4, 5)} == {-4: Fraction(-1, 2), -3: Fraction(-3, 4), -2: Fraction(1, 2), -1: Fraction(-1, 2), 0: Fraction(1, 3), 1: Fraction(-1, 2), 2: Fraction(1, 2), 3: Fraction(-3, 4), 4: Fraction(-1, 2)})
check("Sol 6.2(g)", {i: (f62(i) - f62(-i))/2 for i in range(-4, 5)} == {-4: Fraction(1, 2), -3: Fraction(3, 4), -2: Fraction(-1, 2), -1: Fraction(-1, 2), 0: 0, 1: Fraction(1, 2), 2: Fraction(1, 2), 3: Fraction(-3, 4), 4: Fraction(-1, 2)})
check("Sol 6.2(h)", {i: f62(2 - i) + f62(3*i - 4) for i in range(-2, 4)} == {-2: -1, -1: Fraction(-3, 2), 0: 1, 1: -1, 2: Fraction(4, 3), 3: -1})

# Opp 1.12
for idx in range(-5, 10):
    lhs = 1 - (1 if idx >= 4 else 0)
    rhs = 1 if (-idx + 3) >= 0 else 0
    check(f"Opp 1.12 n={idx}", lhs == rhs)

# =====================================================================
# BLOQUE II: Periodicidad
# =====================================================================
def check_period(name, fn, N0):
    for idx in range(-10, 20):
        check(f"{name} per N0={N0} n={idx}", abs(fn(idx + N0) - fn(idx)) < 1e-11)
    for d in range(1, N0):
        if N0 % d == 0:
            if all(abs(fn(idx + d) - fn(idx)) < 1e-11 for idx in range(0, 2*N0)):
                raise AssertionError(f"{name} tiene periodo menor {d} < {N0}")

check_period("Diap16(4)", lambda i: sp.N(sp.exp(sp.I*sp.Rational(18, 100)*sp.pi*i)), 100)
check_period("Diap16(5)", lambda i: math.cos(4*math.pi*i/5) + math.sin(4*math.pi*i/3), 15)
check_period("Opp 1.9(c)", lambda i: (-1)**i, 2)
check_period("Opp 1.9(d)", lambda i: 3*complex(sp.N(sp.exp(sp.I*3*sp.pi*(i + sp.Rational(1, 2))/5))), 10)
check_period("Opp 1.11", lambda i: 1 + complex(sp.N(sp.exp(sp.I*4*sp.pi*i/7))) - complex(sp.N(sp.exp(sp.I*2*sp.pi*i/5))), 35)
check_period("Opp 1.26(a)", lambda i: math.sin(6*math.pi*i/7 + 1), 7)
check_period("Opp 1.26(c) / Hsu 1.51(f)", lambda i: math.cos(math.pi*(i**2)/8), 8)
check_period("Opp 1.26(d)", lambda i: math.cos(math.pi*i/2)*math.cos(math.pi*i/4), 8)
check_period("Opp 1.26(e)", lambda i: 2*math.cos(math.pi*i/4) + math.sin(math.pi*i/8) - 2*math.cos(math.pi*i/2 + math.pi/6), 16)
check_period("Hsu 1.16(i)", lambda i: math.cos(math.pi*i/3) + math.sin(math.pi*i/4), 24)
check_period("Hsu 1.16(j)", lambda i: math.cos(math.pi*i/8)**2, 8)
check_period("Hsu 1.51(h)", lambda i: math.cos(math.pi*i/4) + math.sin(math.pi*i/8) - 2*math.cos(math.pi*i/2), 16)
check_period("Sol 6.3(c)", lambda i: math.sin(3*math.pi*i/4)*math.sin(math.pi*i/3), 24)
check_period("Sol 6.3(e)", lambda i: complex(sp.N(sp.exp(sp.I*5*sp.pi*i/6))), 12)
check_period("Sol 6.3(f)", lambda i: (1 if i % 2 == 0 else 0) + (2 if i % 3 == 0 else 0), 6)
check_period("Hsu 1.13(b)", lambda i: math.cos(15*0.1*math.pi*i), 4)

# =====================================================================
# BLOQUE III: Convoluciones discretas
# =====================================================================
# Hsu 2.47(a): u(n) * 2^n u(-n)
for nv in range(-6, 7):
    # sum_{k=0}^{inf} 2^{nv - k} u(k - nv) -> k >= max(0, nv)
    k0 = max(0, nv)
    # sum_{k=k0}^{inf} 2^{nv - k} = 2^{nv - k0} * 2 = 2^{nv - k0 + 1}
    val = Fraction(2)**(nv - k0 + 1)
    expected = Fraction(2)**(nv + 1) if nv <= 0 else Fraction(2)
    check(f"Hsu 2.47(a) n={nv}", val == expected)

# Hsu 2.30
check("Hsu 2.30", conv_dict({0:1, 1:1, 2:1, 3:1}, {0:1, 1:1, 2:1}) == {0:1, 1:2, 2:3, 3:3, 4:2, 5:1})

# Sol 6.8 (i)-(vi)
x68i = {i: (-1 if -5 <= i <= -1 else 1) for i in range(-5, 5)}
for nv in range(-7, 8):
    s = sum(2*x68i.get(kv, 0) for kv in range(-10, nv + 1))
    if -5 <= nv <= -1:
        exp = 2*(-nv - 6)
    elif 0 <= nv <= 4:
        exp = 2*(nv - 4)
    else:
        exp = 0
    check(f"Sol 6.8(i) n={nv}", s == exp)

for nv in range(0, 12):
    # (ii) (1/2)^n u * [delta(n)+delta(n-1)+(1/3)^n u]
    s = Fraction(1, 2)**nv + (Fraction(1, 2)**(nv - 1) if nv >= 1 else 0) + sum(Fraction(1, 2)**kv * Fraction(1, 3)**(nv - kv) for kv in range(0, nv + 1))
    exp = 4*Fraction(1, 2)**nv + (Fraction(1, 2)**(nv - 1) if nv >= 1 else 0) - 2*Fraction(1, 3)**nv
    check(f"Sol 6.8(ii) n={nv}", s == exp)
    # (iv)
    s4 = Fraction(1, 3)**nv + sum(Fraction(1, 3)**nv for _ in range(0, nv + 1))
    check(f"Sol 6.8(iv) n={nv}", s4 == (nv + 2)*Fraction(1, 3)**nv)
    # (v)
    s5 = Fraction(1, 3)**nv + sum(Fraction(1, 3)**kv * Fraction(1, 2)**(nv - kv) for kv in range(0, nv + 1))
    check(f"Sol 6.8(v) n={nv}", s5 == 3*Fraction(1, 2)**nv - Fraction(1, 3)**nv)
    # (vi)
    s6 = sum(kv for kv in range(max(0, nv - 9), nv + 1))
    exp6 = nv*(nv + 1)//2 if nv <= 9 else 10*nv - 45
    check(f"Sol 6.8(vi) n={nv}", s6 == exp6)

# Sol 6.9 (a)-(d)
check("Sol 6.9(a)", conv_dict({-2:1, -1:Fraction(-1,2), 0:Fraction(1,4), 1:Fraction(-1,8), 2:Fraction(1,16)}, {0:1, 1:-1, 2:1, 3:-1}) ==
      {-2:1, -1:Fraction(-3,2), 0:Fraction(7,4), 1:Fraction(-15,8), 2:Fraction(15,16), 3:Fraction(-7,16), 4:Fraction(3,16), 5:Fraction(-1,16)})
check("Sol 6.9(b)", conv_dict({0:1, 1:2, 2:3, 4:-1}, {0:2, 1:-1, 2:3, 3:1, 4:-2}) ==
      {0:2, 1:3, 2:7, 3:4, 4:7, 6:-9, 7:-1, 8:2})
check("Sol 6.9(c)", conv_dict({-2:3, -1:Fraction(1,2), 0:Fraction(-1,4), 1:1, 2:4}, {0:2, 1:-1, 2:Fraction(1,2), 3:Fraction(-1,2)}) ==
      {-2:6, -1:-2, 0:Fraction(1,2), 1:1, 2:Fraction(53,8), 3:Fraction(-27,8), 4:Fraction(3,2), 5:-2})
check("Sol 6.9(d)", conv_dict({0:-1, 1:Fraction(1,2), 2:Fraction(3,4), 3:Fraction(-1,5), 4:1}, {0:1, 1:1, 2:1, 3:1, 4:1}) ==
      {0:-1, 1:Fraction(-1,2), 2:Fraction(1,4), 3:Fraction(1,20), 4:Fraction(21,20), 5:Fraction(41,20), 6:Fraction(31,20), 7:Fraction(4,5), 8:1})

# =====================================================================
# BLOQUE IV: SLI, respuesta al escalón, interconexiones, deconvolución, singulares
# =====================================================================
# Hoja Ej.6 / Opp 2.24
h2 = {0: 1, 1: 1}
h1 = {0: 1, 1: 3, 2: 3, 3: 2, 4: 1}
h_tot = conv_dict(conv_dict(h1, h2), h2)
check("Hoja Ej.6 / Opp 2.24(a)", h_tot == {0:1, 1:5, 2:10, 3:11, 4:8, 5:4, 6:1})
y224b = conv_dict(h_tot, {0:1, 1:-1})
check("Hoja Ej.6 / Opp 2.24(b)", y224b == {0:1, 1:4, 2:5, 3:1, 4:-3, 5:-4, 6:-3, 7:-1})

# Hoja Ej.13 / Opp 2.52
for nv in range(0, 8):
    s_direct = sum((kv + 1)*alpha**kv for kv in range(0, nv + 1))
    s_form = 1/(alpha - 1)**2 - alpha**2/(alpha - 1)**2*alpha**nv + alpha/(alpha - 1)*(nv + 2)*alpha**nv
    check(f"Opp 2.52 n={nv}", sp.simplify(s_direct - s_form) == 0)

# Sol 6.10 (a) & (b)
h610 = []
for nv in range(0, 12):
    # h1*h2 = (n+1)(1/3)^n, - h4 = -(1/2)^n, convolved with u(n) = sum_{k=0}^n [(k+1)(1/3)^k - (1/2)^k]
    val = sum((kv + 1)*Fraction(1, 3)**kv - Fraction(1, 2)**kv for kv in range(0, nv + 1))
    form_h = Fraction(-1, 2)*nv*Fraction(1, 3)**nv - Fraction(5, 4)*Fraction(1, 3)**nv + Fraction(1, 4) + Fraction(1, 2)**nv
    check(f"Sol 6.10(a) n={nv}", val == form_h)
    h610.append(val)
    s_val = sum(h610)
    form_s = Fraction(1, 4)*nv + (1 + Fraction(1, 4)*nv)*Fraction(1, 3)**nv - Fraction(1, 2)**nv
    check(f"Sol 6.10(b) n={nv}", s_val == form_s)

# Sol 6.11 (a) & (b)
h611 = []
for nv in range(0, 12):
    # [h1*h2 - h4]*h3 = [(1/2)^n - (1/3)^n] * (1/3)^n
    val = sum((Fraction(1, 2)**kv - Fraction(1, 3)**kv)*Fraction(1, 3)**(nv - kv) for kv in range(0, nv + 1))
    form_h = 3*Fraction(1, 2)**nv - 3*Fraction(1, 3)**nv - nv*Fraction(1, 3)**nv
    check(f"Sol 6.11(a) n={nv}", val == form_h)
    h611.append(val)
    s_val = sum(h611)
    form_s = Fraction(3, 4) - 3*Fraction(1, 2)**nv + Fraction(9, 4)*Fraction(1, 3)**nv + Fraction(nv, 2)*Fraction(1, 3)**nv
    check(f"Sol 6.11(b) n={nv}", s_val == form_s)

# Hoja Ej.14 / Opp 2.70
d1 = {0: 1, 1: -1}
dk = d1
for kk in range(1, 6):
    exp = {i: ((-1)**i)*math.comb(kk, i) for i in range(0, kk + 1)}
    check(f"Opp 2.70(e) k={kk}", dk == exp)
    dk = conv_dict(dk, d1)

# =====================================================================
# BLOQUE V: Ecuaciones en diferencias, homogénea+particular, h(n), hipoteca, discretización
# =====================================================================
# Hoja Ej.5 / Opp 2.19
for nv in range(0, 10):
    val = sum(Fraction(1, 2)**kv * Fraction(1, 4)**(nv - kv) for kv in range(0, nv + 1))
    check(f"Opp 2.19 n={nv}", val == 2*Fraction(1, 2)**nv - Fraction(1, 4)**nv)

# Hoja Ej.9 / Opp 2.32
y = {-1: Fraction(0)}
for nv in range(0, 10):
    y[nv] = Fraction(1, 2)*y[nv - 1] + Fraction(1, 3)**nv
    check(f"Opp 2.32 n={nv}", y[nv] == 3*Fraction(1, 2)**nv - 2*Fraction(1, 3)**nv)

# Opp 2.31
x231 = {-2: 1, -1: 2, 0: 3, 1: 2, 2: 2, 3: 1}
y231 = {-3: 0}
for nv in range(-2, 9):
    y231[nv] = -2*y231[nv - 1] + x231.get(nv, 0) + 2*x231.get(nv - 2, 0)
check("Opp 2.31", [y231[i] for i in range(-2, 8)] == [1, 0, 5, -4, 16, -27, 58, -114, 228, -456])

# Opp 2.54(c) (i)-(iv)
# (i) y(n)+3/4 y(n-1)+1/8 y(n-2)=0, y(0)=1, y(-1)=-6 -> roots -1/2, -1/4
# y(n) = A(-1/2)^n + B(-1/4)^n; n=0: A+B=1; n=-1: -2A-4B=-6 -> A+2B=3 -> B=2, A=-1
y54i = {-1: Fraction(-6), 0: Fraction(1)}
for nv in range(1, 8):
    y54i[nv] = -Fraction(3, 4)*y54i[nv - 1] - Fraction(1, 8)*y54i[nv - 2]
    check(f"Opp 2.54(c)(i) n={nv}", y54i[nv] == -Fraction(-1, 2)**nv + 2*Fraction(-1, 4)**nv)
# (ii) y(n)-2y(n-1)+y(n-2)=0, y(0)=1, y(1)=0 -> y(n)=1-n
for nv in range(-2, 8):
    f = lambda i: 1 - i
    check(f"Opp 2.54(c)(ii) n={nv}", f(nv) - 2*f(nv - 1) + f(nv - 2) == 0)
# (iii) y(0)=1, y(10)=21 -> y(n)=1+2n
check("Opp 2.54(c)(iii)", (1 + 2*0 == 1) and (1 + 2*10 == 21))
# (iv) y(n) - sqrt(2)/2 y(n-1) + 1/4 y(n-2)=0, y(0)=0, y(-1)=1 -> roots (1/2)e^{+-j pi/4}
# y(n) = (1/2)^n [A cos(pi n/4) + B sin(pi n/4)], y(0)=0 -> A=0; y(-1)=2 B (-sqrt(2)/2) = -sqrt(2) B = 1 -> B=-1/sqrt(2)
y54iv = {-1: sp.Integer(1), 0: sp.Integer(0)}
for nv in range(1, 8):
    y54iv[nv] = sp.simplify(sp.sqrt(2)/2*y54iv[nv - 1] - sp.Rational(1, 4)*y54iv[nv - 2])
    form = sp.simplify(-(sp.Rational(1, 2)**nv)/sp.sqrt(2)*sp.sin(sp.pi*nv/4))
    check(f"Opp 2.54(c)(iv) n={nv}", sp.simplify(y54iv[nv] - form) == 0)

# Opp 2.55(f) (i)-(iv)
# (i) y(n)-y(n-2)=x(n) -> h(n) = (1/2)[1+(-1)^n]u(n)
h55i = {-2: 0, -1: 0}
for nv in range(0, 10):
    h55i[nv] = h55i[nv - 2] + (1 if nv == 0 else 0)
    check(f"Opp 2.55(f)(i) n={nv}", h55i[nv] == (1 + (-1)**nv)//2)
# (ii) y(n)-y(n-2)=x(n)+2x(n-1) -> h(n)=h55i(n)+2h55i(n-1) = (3/2 - (1/2)(-1)^n)u(n)
for nv in range(0, 10):
    val = h55i[nv] + 2*(h55i[nv - 1] if nv >= 1 else 0)
    check(f"Opp 2.55(f)(ii) n={nv}", val == Fraction(3 - (-1)**nv, 2))
# (iii) y(n)-y(n-2)=2x(n)-3x(n-4) -> 2 h55i(n) - 3 h55i(n-4)
for nv in range(0, 10):
    val = 2*h55i[nv] - 3*(h55i[nv - 4] if nv >= 4 else 0)
    exp = (1 + (-1)**nv) if nv < 4 else -Fraction(1 + (-1)**nv, 2)
    check(f"Opp 2.55(f)(iii) n={nv}", val == exp)
# (iv) y(n) - (sqrt(3)/2)y(n-1) + (1/4)y(n-2) = x(n) -> r=(1/2)e^{+-j pi/6}
# h(n) = 2 (1/2)^n sin(pi(n+1)/6) u(n)
h55iv = {-2: sp.Integer(0), -1: sp.Integer(0)}
for nv in range(0, 10):
    h55iv[nv] = sp.simplify(sp.sqrt(3)/2*h55iv[nv - 1] - sp.Rational(1, 4)*h55iv[nv - 2] + (1 if nv == 0 else 0))
    form = sp.simplify(2*(sp.Rational(1, 2)**nv)*sp.sin(sp.pi*(nv + 1)/6))
    check(f"Opp 2.55(f)(iv) n={nv}", sp.simplify(h55iv[nv] - form) == 0)

# Opp 2.63 (Hipoteca)
gamma = 1.01
D_mort = 100000 * (gamma - 1) * (gamma**360) / (gamma**360 - 1)
check("Opp 2.63(c)", abs(D_mort - 1028.612597) < 1e-4, f"D={D_mort}")
check("Opp 2.63(d)", abs(360*D_mort - 370300.535) < 1e-2)

# Hsu 2.45(b) & (c)
h245b = {-1: 0}
for nv in range(0, 8):
    h245b[nv] = -2*h245b[nv - 1] + (1 if nv == 0 else 0) + (1 if nv == 1 else 0)
    exp = 1 if nv == 0 else ((-1)**nv)*(2**(nv - 1))
    check(f"Hsu 2.45(b) n={nv}", h245b[nv] == exp)
h245c = {-2: 0, -1: 0}
for nv in range(0, 8):
    h245c[nv] = Fraction(1, 2)*h245c[nv - 2] + (2 if nv == 0 else 0) - (1 if nv == 2 else 0)
    check(f"Hsu 2.45(c) n={nv}", h245c[nv] == (2 if nv == 0 else 0))

# Sol 6.17 (i)-(v)
y17i = {-2: Fraction(1), -1: Fraction(0)}
for nv in range(0, 6):
    y17i[nv] = -y17i[nv - 1] - Fraction(1, 4)*y17i[nv - 2] + 1
check("Sol 6.17(i)", [y17i[i] for i in range(6)] == [Fraction(3,4), Fraction(1,4), Fraction(9,16), Fraction(3,8), Fraction(31,64), Fraction(27,64)])

y17ii = {-2: Fraction(0), -1: Fraction(1)}
for nv in range(0, 6):
    y17ii[nv] = -Fraction(3,4)*y17ii[nv - 1] - Fraction(1,8)*y17ii[nv - 2] + Fraction(1,3)**nv
check("Sol 6.17(ii)", [y17ii[i] for i in range(4)] == [Fraction(1,4), Fraction(1,48), Fraction(37,576), Fraction(-95,6912)])

y17iii = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 6):
    y17iii[nv] = -Fraction(3,4)*y17iii[nv - 1] - Fraction(1,8)*y17iii[nv - 2] + Fraction(1,2)**nv
check("Sol 6.17(iii)", [y17iii[i] for i in range(6)] == [Fraction(1), Fraction(-1,4), Fraction(5,16), Fraction(-5,64), Fraction(21,256), Fraction(-21,1024)])

# Sol 6.18 (i)-(v) homogéneas
# (i) y(n)-y(n-1)+1/2 y(n-2)=0, y(-1)=0, y(-2)=1
y18i = {-2: sp.Integer(1), -1: sp.Integer(0)}
for nv in range(0, 8):
    y18i[nv] = sp.simplify(y18i[nv - 1] - sp.Rational(1, 2)*y18i[nv - 2])
    form = sp.simplify(-(sp.Integer(1)/sp.sqrt(2))**(nv + 1) * sp.cos(sp.pi*(nv - 1)/4))
    check(f"Sol 6.18(i) n={nv}", sp.simplify(y18i[nv] - form) == 0)
# (ii) y(n)-1/6 y(n-1)-1/6 y(n-2)=0, y(-1)=1, y(-2)=0
y18ii = {-2: Fraction(0), -1: Fraction(1)}
for nv in range(0, 8):
    y18ii[nv] = Fraction(1,6)*y18ii[nv - 1] + Fraction(1,6)*y18ii[nv - 2]
    check(f"Sol 6.18(ii) n={nv}", y18ii[nv] == Fraction(-2,15)*Fraction(-1,3)**nv + Fraction(3,10)*Fraction(1,2)**nv)
# (iii) y(n)-y(n-1)+1/4 y(n-2)=0, y(-1)=1, y(-2)=1
y18iii = {-2: Fraction(1), -1: Fraction(1)}
for nv in range(0, 8):
    y18iii[nv] = y18iii[nv - 1] - Fraction(1,4)*y18iii[nv - 2]
    check(f"Sol 6.18(iii) n={nv}", y18iii[nv] == (Fraction(3,4) + Fraction(1,4)*nv)*Fraction(1,2)**nv)
# (iv) y(n)-3/2 y(n-1)+1/2 y(n-2)=0, y(-1)=2, y(-2)=0
y18iv = {-2: Fraction(0), -1: Fraction(2)}
for nv in range(0, 8):
    y18iv[nv] = Fraction(3,2)*y18iv[nv - 1] - Fraction(1,2)*y18iv[nv - 2]
    check(f"Sol 6.18(iv) n={nv}", y18iv[nv] == 4 - Fraction(1,2)**nv)
# (v) y(n)-1/4 y(n-1)-1/8 y(n-2)=0, y(-1)=1, y(-2)=-1
y18v = {-2: Fraction(-1), -1: Fraction(1)}
for nv in range(0, 8):
    y18v[nv] = Fraction(1,4)*y18v[nv - 1] + Fraction(1,8)*y18v[nv - 2]
    check(f"Sol 6.18(v) n={nv}", y18v[nv] == Fraction(-1,8)*Fraction(-1,4)**nv + Fraction(1,4)*Fraction(1,2)**nv)

# Sol 6.19 (a)-(e) soluciones totales
# (a) y(n) + 1/6 y(n-1) - 1/6 y(n-2) = x(n) + 1/2 x(n-1), y(-1)=1, y(-2)=0, x(n)=2 cos(3pi n/4)
# Note: in Sol 6.19(a), x(n) = 2 cos(3pi n/4) for all n (including x(-1)=-sqrt(2)), check both x(-1)=-sqrt(2) and causal x(n)u(n)!
# Compute exact particular solution first: H(e^{j 3pi/4})
ej = (-1 + sp.I)/sp.sqrt(2)
H_19a = sp.simplify((1 + sp.Rational(1, 2)/ej) / (1 + sp.Rational(1, 6)/ej - sp.Rational(1, 6)/ej**2))
H_19a_simp = sp.radsimp(sp.expand_complex(1 / (1 - sp.Rational(1, 3)/ej)))
check("Sol 6.19(a) cancelacion", sp.simplify(H_19a - H_19a_simp) == 0)
C1_19a = sp.radsimp(2*sp.re(H_19a_simp))
C2_19a = sp.radsimp(-2*sp.im(H_19a_simp))
# Evaluate y(0), y(1) for bilateral x(n)=2 cos(3pi n/4) (so x(-1)=-sqrt(2), x(0)=2, x(1)=-sqrt(2)):
x19a = lambda i: 2*sp.cos(3*sp.pi*i/4)
y19a = {-2: sp.Integer(0), -1: sp.Integer(1)}
for nv in range(0, 8):
    y19a[nv] = sp.simplify(-sp.Rational(1,6)*y19a[nv-1] + sp.Rational(1,6)*y19a[nv-2] + x19a(nv) + sp.Rational(1,2)*x19a(nv-1))
# Solve A*(1/3)^n + B*(-1/2)^n + C1*cos(3pi n/4) + C2*sin(3pi n/4) matching y19a[0], y19a[1]:
A_s, B_s = sp.symbols("A_s B_s")
yp19a = lambda i: C1_19a*sp.cos(3*sp.pi*i/4) + C2_19a*sp.sin(3*sp.pi*i/4)
sol19a = sp.solve([A_s + B_s + yp19a(0) - y19a[0], A_s/3 - B_s/2 + yp19a(1) - y19a[1]], [A_s, B_s])
A19a, B19a = sp.simplify(sol19a[A_s]), sp.simplify(sol19a[B_s])
for nv in range(0, 8):
    form = sp.simplify(A19a*(sp.Rational(1,3)**nv) + B19a*(sp.Rational(-1,2)**nv) + yp19a(nv))
    check(f"Sol 6.19(a) n={nv}", sp.simplify(y19a[nv] - form) == 0)
print(f"Sol 6.19(a): C1={sp.simplify(C1_19a)}, C2={sp.simplify(C2_19a)}, A={sp.simplify(A19a)}, B={sp.simplify(B19a)}")

# (b) y(n)+1/2 y(n-1)=(-1/2)^n u(n), y(-1)=0
y19b = {-1: Fraction(0)}
for nv in range(0, 8):
    y19b[nv] = -Fraction(1,2)*y19b[nv-1] + Fraction(-1,2)**nv
    check(f"Sol 6.19(b) n={nv}", y19b[nv] == (nv + 1)*Fraction(-1,2)**nv)
# (c) y(n)+1/2 y(n-1)=(1/2)^n u(n), y(-1)=1
y19c = {-1: Fraction(1)}
for nv in range(0, 8):
    y19c[nv] = -Fraction(1,2)*y19c[nv-1] + Fraction(1,2)**nv
    check(f"Sol 6.19(c) n={nv}", y19c[nv] == Fraction(1,2)**(nv + 1))
# (d) y(n)+8/15 y(n-1)+1/15 y(n-2)=(1/3)^n, y(-1)=y(-2)=1
y19d = {-2: Fraction(1), -1: Fraction(1)}
for nv in range(0, 8):
    y19d[nv] = -Fraction(8,15)*y19d[nv-1] - Fraction(1,15)*y19d[nv-2] + Fraction(1,3)**nv
    check(f"Sol 6.19(d) n={nv}", y19d[nv] == Fraction(-13,80)*Fraction(-1,5)**nv + Fraction(1,4)*Fraction(-1,3)**nv + Fraction(5,16)*Fraction(1,3)**nv)
# (e) y(n+2)-1/12 y(n+1)-1/12 y(n) = x(n)+1/4 x(n+1), y(0)=y(1)=0, x(n)=(1/4)^n
y19e = {0: Fraction(0), 1: Fraction(0)}
for nv in range(0, 8):
    y19e[nv + 2] = Fraction(1,12)*y19e[nv + 1] + Fraction(1,12)*y19e[nv] + Fraction(1,4)**nv + Fraction(1,4)*Fraction(1,4)**(nv + 1)
for nv in range(0, 10):
    check(f"Sol 6.19(e) n={nv}", y19e[nv] == Fraction(153,7)*Fraction(1,3)**nv + Fraction(51,14)*Fraction(-1,4)**nv - Fraction(51,2)*Fraction(1,4)**nv)

# Sol 6.20 (i)-(v): h(n) of 6.18
# (i)
h20i = {-2: sp.Integer(0), -1: sp.Integer(0)}
for nv in range(0, 8):
    h20i[nv] = sp.simplify(h20i[nv-1] - sp.Rational(1,2)*h20i[nv-2] + (1 if nv == 0 else 0))
    form = sp.simplify(sp.sqrt(2)*(1/sp.sqrt(2))**nv * sp.cos(sp.pi*(nv - 1)/4))
    check(f"Sol 6.20(i) n={nv}", sp.simplify(h20i[nv] - form) == 0)
# (ii)
h20ii = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h20ii[nv] = Fraction(1,6)*h20ii[nv-1] + Fraction(1,6)*h20ii[nv-2] + (1 if nv == 0 else 0) + (Fraction(1,2) if nv == 1 else 0)
    check(f"Sol 6.20(ii) n={nv}", h20ii[nv] == Fraction(-1,5)*Fraction(-1,3)**nv + Fraction(6,5)*Fraction(1,2)**nv)
# (iii)
h20iii = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h20iii[nv] = h20iii[nv-1] - Fraction(1,4)*h20iii[nv-2] + (1 if nv == 0 else 0)
    check(f"Sol 6.20(iii) n={nv}", h20iii[nv] == (nv + 1)*Fraction(1,2)**nv)
# (iv)
h20iv = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h20iv[nv] = Fraction(3,2)*h20iv[nv-1] - Fraction(1,2)*h20iv[nv-2] + (1 if nv == 0 else 0)
    check(f"Sol 6.20(iv) n={nv}", h20iv[nv] == 2 - Fraction(1,2)**nv)
# (v)
h20v = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h20v[nv] = Fraction(1,4)*h20v[nv-1] + Fraction(1,8)*h20v[nv-2] + (1 if nv == 0 else 0)
    check(f"Sol 6.20(v) n={nv}", h20v[nv] == Fraction(1,3)*Fraction(-1,4)**nv + Fraction(2,3)*Fraction(1,2)**nv)

# Sol 6.21 (a)-(e): h(n) of 6.19
h21a = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h21a[nv] = -Fraction(1,6)*h21a[nv-1] + Fraction(1,6)*h21a[nv-2] + (1 if nv == 0 else 0) + (Fraction(1,2) if nv == 1 else 0)
    check(f"Sol 6.21(a) n={nv}", h21a[nv] == Fraction(1,3)**nv)
h21d = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h21d[nv] = -Fraction(8,15)*h21d[nv-1] - Fraction(1,15)*h21d[nv-2] + (1 if nv == 0 else 0)
    check(f"Sol 6.21(d) n={nv}", h21d[nv] == Fraction(-3,2)*Fraction(-1,5)**nv + Fraction(5,2)*Fraction(-1,3)**nv)
h21e = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    # y(n) - 1/12 y(n-1) - 1/12 y(n-2) = 1/4 x(n-1) + x(n-2)
    h21e[nv] = Fraction(1,12)*h21e[nv-1] + Fraction(1,12)*h21e[nv-2] + (Fraction(1,4) if nv == 1 else 0) + (1 if nv == 2 else 0)
    exp = Fraction(0) if nv == 0 else Fraction(13,7)*Fraction(1,3)**(nv-1) - Fraction(45,28)*Fraction(-1,4)**(nv-1)
    check(f"Sol 6.21(e) n={nv}", h21e[nv] == exp)

# Sol 6.24(b) (Ejemplo 6.5.6 2ª ed.: y(n)-5/4 y(n-1)+1/2 y(n-2)-1/16 y(n-3)=x(n)+1/3 x(n-1))
# Polinomio característico: z^3 - 5/4 z^2 + 1/2 z - 1/16 = (z - 1/2)^2 (z - 1/4)
p656 = sp.factor(z**3 - sp.Rational(5,4)*z**2 + sp.Rational(1,2)*z - sp.Rational(1,16))
check("Sol 6.24(b) factor", sp.expand(p656 - (z - sp.Rational(1,4))*(z - sp.Rational(1,2))**2) == 0)
h0_656 = {-3: Fraction(0), -2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 10):
    h0_656[nv] = Fraction(5,4)*h0_656[nv-1] - Fraction(1,2)*h0_656[nv-2] + Fraction(1,16)*h0_656[nv-3] + (1 if nv == 0 else 0)
    # h0(n) = [A + B n](1/2)^n + C (1/4)^n -> n=0: 1, n=1: 5/4, n=2: 17/16
    form_h0 = (2*nv)*Fraction(1,2)**nv + Fraction(1,4)**nv  # wait let's check exact A, B, C!
A0, B0, C0 = sp.symbols("A0 B0 C0")
sol656 = sp.solve([A0 + C0 - 1, (A0 + B0)/2 + C0/4 - sp.Rational(5,4), (A0 + 2*B0)/4 + C0/16 - sp.Rational(17,16)], [A0, B0, C0])
print("Sol 6.24(b) h0(n) coeffs (A+Bn)(1/2)^n + C(1/4)^n:", sol656)
for nv in range(0, 10):
    val_h0 = (sol656[A0] + sol656[B0]*nv)*sp.Rational(1,2)**nv + sol656[C0]*sp.Rational(1,4)**nv
    check(f"Sol 6.24(b) h0 n={nv}", h0_656[nv] == val_h0)

# Sol 6.24(c): h(n) de Sol 6.17 (i)-(v)
# (i) y(n)+y(n-1)+1/4 y(n-2)=x(n) -> (n+1)(-1/2)^n u(n)
h24c1 = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h24c1[nv] = -h24c1[nv-1] - Fraction(1,4)*h24c1[nv-2] + (1 if nv == 0 else 0)
    check(f"Sol 6.24(c)(i) n={nv}", h24c1[nv] == (nv + 1)*Fraction(-1,2)**nv)
# (ii) & (iii) y(n)+3/4 y(n-1)+1/8 y(n-2)=x(n) -> [2(-1/2)^n - (-1/4)^n] u(n)
h24c2 = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 8):
    h24c2[nv] = -Fraction(3,4)*h24c2[nv-1] - Fraction(1,8)*h24c2[nv-2] + (1 if nv == 0 else 0)
    check(f"Sol 6.24(c)(ii-iii) n={nv}", h24c2[nv] == 2*Fraction(-1,2)**nv - Fraction(-1,4)**nv)
# (iv) y(n) + 1/2 y(n-2) = x(n-1) - 1/2 x(n-2)
# h0(n) of y(n)+1/2 y(n-2)=x(n): h0(2m)=(-1/2)^m, h0(2m+1)=0
h0_iv = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 10):
    h0_iv[nv] = -Fraction(1,2)*h0_iv[nv-2] + (1 if nv == 0 else 0)
    exp0 = Fraction(-1,2)**(nv//2) if nv % 2 == 0 else 0
    check(f"Sol 6.24(c)(iv) h0 n={nv}", h0_iv[nv] == exp0)
# h(n) = h0(n-1) - (1/2)h0(n-2): n=0->0; n=2m+1->(-1/2)^m; n=2m (m>=1)->(-1/2)^m
h24c4 = {-2: Fraction(0), -1: Fraction(0)}
for nv in range(0, 10):
    h24c4[nv] = -Fraction(1,2)*h24c4[nv-2] + (1 if nv == 1 else 0) - (Fraction(1,2) if nv == 2 else 0)
    exp4 = (h0_iv[nv-1] if nv >= 1 else 0) - Fraction(1,2)*(h0_iv[nv-2] if nv >= 2 else 0)
    check(f"Sol 6.24(c)(iv) h n={nv}", h24c4[nv] == exp4)

# Sol 6.15 & 6.16 (integradores discretos)
def x_p615(t):
    if 0 <= t <= 1 + 1e-12:
        return 1.0
    if 1 < t <= 2 + 1e-12:
        return 2.0 - t
    return 0.0

for T in [0.02, 0.01]:
    Nsteps = int(round(3.0 / T))
    yB, yF, yT = 0.0, 0.0, 0.0
    res = {}
    for step in range(1, Nsteps + 1):
        t_cur = step * T
        t_prev = (step - 1) * T
        yB += T * x_p615(t_cur)
        yF += T * x_p615(t_prev)
        yT += 0.5 * T * (x_p615(t_cur) + x_p615(t_prev))
        if abs(t_cur - round(t_cur)) < 1e-9:
            res[int(round(t_cur))] = (yB, yF, yT)
    check(f"Sol 6.15 T={T} t=1", abs(res[1][0] - 1.0) < 1e-9 and abs(res[1][1] - 1.0) < 1e-9)
    check(f"Sol 6.15 T={T} t=2", abs(res[2][0] - (1.5 - T/2)) < 1e-9 and abs(res[2][1] - (1.5 + T/2)) < 1e-9)
    check(f"Sol 6.16 T={T}", abs(res[1][2] - 1.0) < 1e-9 and abs(res[2][2] - 1.5) < 1e-9 and abs(res[3][2] - 1.5) < 1e-9)

# Sol 6.32(f)
check("Sol 6.32(f) z=1", (1**4 - sp.Rational(2,3)*1 - sp.Rational(1,3)) == 0)

# ---------------------------------------------------------------- ficha de examen
# Exponenciales truncadas: sumabilidad absoluta
for av in [sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(-3, 4)]:
    nn = sp.Symbol("nn", integer=True)
    s1 = sp.summation(sp.Abs(av)**nn, (nn, 0, sp.oo))
    check(f"Prop exp-truncadas (1) a={av}", sp.simplify(s1 - 1 / (1 - sp.Abs(av))) == 0)
    s3 = 1 + 2 * sp.summation(sp.Abs(av)**nn, (nn, 1, sp.oo))
    check(f"Prop exp-truncadas (3) a={av}", sp.simplify(s3 - (1 + sp.Abs(av)) / (1 - sp.Abs(av))) == 0)
for av in [sp.Integer(2), sp.Integer(3), sp.Rational(-5, 2)]:
    kk = sp.Symbol("kk", integer=True, positive=True)
    s2 = sp.summation(sp.Abs(av)**(-kk), (kk, 1, sp.oo))
    check(f"Prop exp-truncadas (2) a={av}", sp.simplify(s2 - 1 / (sp.Abs(av) - 1)) == 0)
check("Prop exp-truncadas (3) a=1/3 -> 2",
      sum(Fraction(1, 3)**abs(q) for q in range(-200, 201)) - 2 < Fraction(1, 10**80))

# Sinc discreta (Omega_c/pi) sinc(Omega_c n)
def sinc_d(Oc, q):
    return Oc / math.pi if q == 0 else math.sin(Oc * q) / (math.pi * q)
check("Sinc discreta Oc=pi -> delta(n)", all(abs(sinc_d(math.pi, q) - (1.0 if q == 0 else 0.0)) < 1e-12 for q in range(-20, 21)))
esp = [0.5, 1 / math.pi, 0.0, -1 / (3 * math.pi), 0.0, 1 / (5 * math.pi)]
check("Sinc discreta Oc=pi/2 muestras", all(abs(sinc_d(math.pi / 2, q) - e) < 1e-12 for q, e in enumerate(esp)))
check("Sinc discreta Oc=pi/2 = (1/2) sinc(pi n/2)",
      all(abs(sinc_d(math.pi / 2, q) - 0.5 * (1.0 if q == 0 else math.sin(math.pi * q / 2) / (math.pi * q / 2))) < 1e-12
          for q in range(-30, 31)))
check("Sinc discreta par", all(abs(sinc_d(0.7, q) - sinc_d(0.7, -q)) < 1e-14 for q in range(1, 50)))
# Energía finita: sum (Oc/pi sinc)^2 = Oc/pi (Parseval, T10)
Oc = 0.9
Etot = sinc_d(Oc, 0)**2 + 2 * sum(sinc_d(Oc, q)**2 for q in range(1, 2000001))
check("Sinc discreta energía finita (= Oc/pi)", abs(Etot - Oc / math.pi) < 1e-6)

# Examen Junio 2023 Ej. 3: periodos y linealización
nS = sp.Symbol("n", integer=True)
x0 = 1 + sp.cos(sp.pi * nS / 3)
y0 = sp.sin(sp.pi * nS / 3 + sp.pi / 4)
z0 = x0 * y0
z0_lin = sp.sqrt(2) / 4 + sp.sin(sp.pi * nS / 3 + sp.pi / 4) + sp.Rational(1, 2) * sp.sin(2 * sp.pi * nS / 3 + sp.pi / 4)
check("Junio23 Ej3 z0 linealizada", all(sp.simplify((z0 - z0_lin).subs(nS, q)) == 0 for q in range(-6, 13)))
def periodo_fund(expr):
    vals = [sp.nsimplify(sp.simplify(expr.subs(nS, q))) for q in range(0, 60)]
    for N in range(1, 30):
        if all(sp.simplify(vals[q + N] - vals[q]) == 0 for q in range(0, 30)):
            return N
check("Junio23 Ej3 N0[x0]=6", periodo_fund(x0) == 6)
check("Junio23 Ej3 N0[y0]=6", periodo_fund(y0) == 6)
check("Junio23 Ej3 N0[z0]=6", periodo_fund(z0) == 6)
check("Junio23 Ej3 x0(0..5)", [sp.simplify(x0.subs(nS, q)) for q in range(6)] ==
      [2, sp.Rational(3, 2), sp.Rational(1, 2), 0, sp.Rational(1, 2), sp.Rational(3, 2)])
check("Junio23 Ej3 z0(0)=sqrt2", sp.simplify(z0.subs(nS, 0) - sp.sqrt(2)) == 0)
check("Junio23 Ej3 z0(1)=3(sqrt6+sqrt2)/8", sp.simplify(z0.subs(nS, 1) - 3 * (sp.sqrt(6) + sp.sqrt(2)) / 8) == 0)
check("Junio23 Ej3 z0(2)=(sqrt6-sqrt2)/8", sp.simplify(z0.subs(nS, 2) - (sp.sqrt(6) - sp.sqrt(2)) / 8) == 0)
check("Junio23 Ej3 z0(3)=0", sp.simplify(z0.subs(nS, 3)) == 0)

print(f"\nTEMA 08 VERIFICACION COMPLETA: {ok_count}/{ok_count} comprobaciones correctas.")
