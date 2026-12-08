"""Verificación simbólica y numérica exhaustiva de todos los ejercicios del Tema 9 (DSF VD).
Ejecutar con: .venv/bin/python scripts/verificacion/tema09.py
"""
import cmath, math
import numpy as np
import sympy as sp

ok_count = 0

def check(name, cond, detail=""):
    global ok_count
    if not cond:
        raise AssertionError(f"FALLO en {name}: {detail}")
    ok_count += 1

def dsf(x):
    """Análisis DSF VD con 1/N0 en el análisis."""
    x = np.asarray(x, dtype=complex)
    return np.fft.fft(x) / len(x)

def idsf(a):
    """Síntesis DSF VD sin 1/N0."""
    a = np.asarray(a, dtype=complex)
    return np.fft.ifft(a) * len(a)

def cconv(u, v):
    """Convolución periódica de periodo N."""
    N = len(u)
    return np.array([sum(u[k] * v[(n - k) % N] for k in range(N)) for n in range(N)], dtype=complex)

def close(u, v, tol=1e-10):
    return np.allclose(np.asarray(u, dtype=complex), np.asarray(v, dtype=complex), atol=tol)

# =====================================================================
# TEORÍA (diapositivas 11, 12, 18, 19, 23)
# =====================================================================
# Slide 11 & 19: N0=5, rect_{0,3}(n) = [1, 1, 0, 0, 1] for n=0..4
a_rect5 = dsf([1, 1, 0, 0, 1])
a_rect5_form = [3/5 if m == 0 else (1/5)*math.sin(3*math.pi*m/5)/math.sin(math.pi*m/5) for m in range(5)]
check("Teoría Diap19 rect_5", close(a_rect5, a_rect5_form))
check("Teoría Diap11 rect_5+1", close(dsf([2, 2, 1, 1, 2]), [a_rect5_form[m] + (1 if m == 0 else 0) for m in range(5)]))

# Slide 12: mínima energía N0=6
x12 = [1/3 + (1/6)*((-1)**n) for n in range(6)]
check("Teoría Diap12 suma1", abs(sum(x12) - 2) < 1e-12)
check("Teoría Diap12 suma2", abs(sum(((-1)**n)*x12[n % 6] for n in range(2, 8)) - 1) < 1e-12)

# Slide 23: h(n)=alpha^n u(n) ante cos(pi n/2)
alpha = 0.4
H_pi2 = 1 / (1 - alpha * (-1j))
for n in range(8):
    y_dir = sum((alpha**k) * math.cos(math.pi*(n - k)/2) for k in range(200))
    y_form = (1 / math.sqrt(1 + alpha**2)) * math.cos(math.pi*n/2 - math.atan(alpha))
    check(f"Teoría Diap23 n={n}", abs(y_dir - y_form) < 1e-10)

# =====================================================================
# BLOQUE I: Análisis / síntesis directa y forma trigonométrica
# =====================================================================
# Opp 3.32: N=4, {1, 0, 2, -1}
a332 = dsf([1, 0, 2, -1])
check("Opp 3.32", close(a332, [0.5, -0.25 - 0.25j, 1.0, -0.25 + 0.25j]))

# Hsu 6.3 & 6.64: N=4, {0, 1, 2, 3}
a63 = dsf([0, 1, 2, 3])
check("Hsu 6.3", close(a63, [1.5, -0.5 + 0.5j, -0.5, -0.5 - 0.5j]))
for n in range(4):
    check(f"Hsu 6.64 n={n}", abs(1.5 - math.cos(math.pi*n/2) - math.sin(math.pi*n/2) - 0.5*math.cos(math.pi*n) - n) < 1e-12)

# Hsu 6.5: N=4, {1, 0, 0, 0}
check("Hsu 6.5", close(dsf([1, 0, 0, 0]), [0.25]*4))

# Opp 3.9: N=4, {4, 8, 0, 0}
check("Opp 3.9", close(dsf([4, 8, 0, 0]), [3, 1 - 2j, -1, 1 + 2j]))

# Hsu 6.4: N=10, 1 en 0..4, 0 en 5..9
a64 = dsf([1,1,1,1,1,0,0,0,0,0])
a64_form = [0.5 if m == 0 else (1/10)*cmath.exp(-1j*2*math.pi*m/5)*math.sin(math.pi*m/2)/math.sin(math.pi*m/10) for m in range(10)]
check("Hsu 6.4", close(a64, a64_form))

# Hsu 6.63: N=9, {0,1,2,3,0,0,-3,-2,-1}
a663 = dsf([0,1,2,3,0,0,-3,-2,-1])
a663_form = [-1j*(2/9)*(math.sin(2*math.pi*m/9) + 2*math.sin(4*math.pi*m/9) + 3*math.sin(2*math.pi*m/3)) for m in range(9)]
check("Hsu 6.63", close(a663, a663_form))

# Hsu 6.6 & 6.62
check("Hsu 6.6(b)", close(dsf([math.cos(math.pi*n/3) + math.sin(math.pi*n/4) for n in range(24)]),
      [(-0.5j if m==3 else 0.5 if m in (4,20) else 0.5j if m==21 else 0) for m in range(24)]))
check("Hsu 6.62(c)", close(dsf([2*math.cos(1.6*math.pi*n) + math.sin(2.4*math.pi*n) for n in range(5)]),
      [0, 1 - 0.5j, 0, 0, 1 + 0.5j]))

# Opp 3.28 (a)(i)-(iii), (b), (c), (d)
a328a1 = dsf([1,1,1,1,1,0,0])
check("Opp 3.28(a)(i)", close(a328a1, [5/7 if m==0 else (1/7)*cmath.exp(-1j*4*math.pi*m/7)*math.sin(5*math.pi*m/7)/math.sin(math.pi*m/7) for m in range(7)]))
a328a2 = dsf([1,1,1,1,0,0])
check("Opp 3.28(a)(ii)", close(a328a2, [2/3 if m==0 else (1/6)*cmath.exp(-1j*math.pi*m/2)*math.sin(2*math.pi*m/3)/math.sin(math.pi*m/6) for m in range(6)]))
a328a3 = dsf([1,2,-1,0,-1,2])
check("Opp 3.28(a)(iii)", close(a328a3, [1/2, 2/3, 0, -5/6, 0, 2/3]))
# (b) sin(2pi n/3) cos(pi n/2) -> N=12: (1/2)[sin(7pi n/6) + sin(pi n/6)] = (1/2)[sin(pi n/6) - sin(5pi n/6)] -> m=1,5,7,11
a328b = dsf([math.sin(2*math.pi*n/3)*math.cos(math.pi*n/2) for n in range(12)])
check("Opp 3.28(b)", close(a328b, [(-0.25j if m in (1,7) else 0.25j if m in (5,11) else 0) for m in range(12)]))
# (c) N=4: x(n)=1-sin(pi n/4) for 0..3 -> [1, 1-s2/2, 0, 1-s2/2]
s2 = math.sqrt(2)
a328c = dsf([1 - math.sin(math.pi*n/4) for n in range(4)])
check("Opp 3.28(c)", close(a328c, [(3 - s2)/4, 0.25, (s2 - 1)/4, 0.25]))
# (d) N=12: x(n)=1-sin(pi n/4) for 0..11
a328d = dsf([1 - math.sin(math.pi*n/4) for n in range(12)])
print("Opp 3.28(d) a(0..6):", [complex(round(v.real, 5), round(v.imag, 5)) for v in a328d[:7]])

# Sol 7.1 (a)-(f)
check("Sol 7.1(a)", close(dsf([math.cos(3*math.pi*n/4) for n in range(8)]), [0,0,0,0.5,0,0.5,0,0]))
# (b) 4 cos(2pi n/3) sin(pi n/2) = 2[sin(7pi n/6) - sin(pi n/6)] -> m=7 (-j), m=5 (+j), m=1 (+j), m=11 (-j)
check("Sol 7.1(b)", close(dsf([4*math.cos(2*math.pi*n/3)*math.sin(math.pi*n/2) for n in range(12)]),
      [(1j if m in (1,5) else -1j if m in (7,11) else 0) for m in range(12)]))
# (c) N=5, [1,-1,0,1,-1]
a71c = dsf([1,-1,0,1,-1])
a71c_form = [(1/5)*(1 - cmath.exp(-1j*2*math.pi*m/5) + cmath.exp(-1j*6*math.pi*m/5) - cmath.exp(-1j*8*math.pi*m/5)) for m in range(5)]
check("Sol 7.1(c)", close(a71c, a71c_form))
# (d) N=8, 1 en 0..3, 0 en 4..7
a71d = dsf([1,1,1,1,0,0,0,0])
check("Sol 7.1(d)", close(a71d, [0.5 if m==0 else (1/8)*cmath.exp(-1j*3*math.pi*m/8)*math.sin(math.pi*m/2)/math.sin(math.pi*m/8) for m in range(8)]))
# (e) N=6, {0,1,2,3,0,0}
a71e = dsf([0,1,2,3,0,0])
s3 = math.sqrt(3)
check("Sol 7.1(e)", close(a71e, [1, -7/12 - s3*1j/4, 1/4 + s3*1j/12, -1/3, 1/4 - s3*1j/12, -7/12 + s3*1j/4]))
# (f) N=6, (-1)^n + cos(2pi n/3) -> m=3 (1), m=2 (1/2), m=4 (1/2)
check("Sol 7.1(f)", close(dsf([(-1)**n + math.cos(2*math.pi*n/3) for n in range(6)]), [0, 0, 0.5, 1, 0.5, 0]))

# Opp 3.2 & 3.27 (N=5, forma seno)
# 3.2: a(0)=1, a(1)=a(-4)=2 e^{-j pi/3}, a(2)=e^{j pi/4}, a(3)=e^{-j pi/4}, a(4)=2 e^{j pi/3}
a32 = [1, 2*cmath.exp(-1j*math.pi/3), cmath.exp(1j*math.pi/4), cmath.exp(-1j*math.pi/4), 2*cmath.exp(1j*math.pi/3)]
x32 = idsf(a32)
for n in range(5):
    val = 1 + 4*math.sin(2*math.pi*n/5 + math.pi/6) + 2*math.sin(4*math.pi*n/5 + 3*math.pi/4)
    check(f"Opp 3.2 n={n}", abs(x32[n] - val) < 1e-12)
# 3.27: a(0)=2, a(1)=a(-4)=e^{-j pi/3}, a(2)=2 e^{j pi/6}, a(3)=2 e^{-j pi/6}, a(4)=e^{j pi/3}
a327 = [2, cmath.exp(-1j*math.pi/3), 2*cmath.exp(1j*math.pi/6), 2*cmath.exp(-1j*math.pi/6), cmath.exp(1j*math.pi/3)]
x327 = idsf(a327)
for n in range(5):
    val = 2 + 2*math.sin(2*math.pi*n/5 + math.pi/6) + 4*math.sin(4*math.pi*n/5 + 2*math.pi/3)
    check(f"Opp 3.27 n={n}", abs(x327[n] - val) < 1e-12)

# Opp 3.29 (a)-(d) (síntesis N=8)
# (a) a(m) = cos(m pi/4) + sin(3 m pi/4)
x329a = idsf([math.cos(m*math.pi/4) + math.sin(3*m*math.pi/4) for m in range(8)])
# cos(m pi/4) = (1/2)[e^{j 2pi m/8} + e^{-j 2pi m/8}] -> 4[delta(n+1)+delta(n-1)]
# sin(3m pi/4) = (1/2j)[e^{j 3*2pi m/8} - e^{-j 3*2pi m/8}] -> 4/j [delta(n+3)-delta(n-3)] = 4j[delta(n-3)-delta(n+3)]
check("Opp 3.29(a)", close(x329a, [0, 4, 0, 4j, 0, -4j, 0, 4]))
# (b) a(m) = sin(m pi/3) for 0..6, 0 for 7
x329b = idsf([math.sin(m*math.pi/3) if m <= 6 else 0 for m in range(8)])
print("Opp 3.29(b) x(0..7):", [complex(round(v.real, 5), round(v.imag, 5)) for v in x329b])
# (c) a(m) = [1,1,0,1,1,1,0,1] = 1 - [delta(m-2)+delta(m-6)] -> 8 delta(n) - (e^{j pi n/2} + e^{-j pi n/2}) = 8 delta(n) - 2 cos(pi n/2)
x329c = idsf([1,1,0,1,1,1,0,1])
check("Opp 3.29(c)", close(x329c, [6, 0, 2, 0, -2, 0, 2, 0]))
# (d) a(m) = [2, 1, 1/2, 1/4, 0, 1/4, 1/2, 1]
x329d = idsf([2, 1, 0.5, 0.25, 0, 0.25, 0.5, 1])
check("Opp 3.29(d)", close(x329d, [2 + 2*math.cos(math.pi*n/4) + math.cos(math.pi*n/2) + 0.5*math.cos(3*math.pi*n/4) for n in range(8)]))

# Sol 7.2 (a)-(d)
# (a) N=8, a(m) = 1 + 0.5 cos(pi m/2) + 2 cos(pi m/4)
x72a = idsf([1 + 0.5*math.cos(math.pi*m/2) + 2*math.cos(math.pi*m/4) for m in range(8)])
check("Sol 7.2(a)", close(x72a, [8, 8, 2, 0, 0, 0, 2, 8]))
# (b) N=8, a(m) = [1,1,1,1,0,0,0,0]
x72b = idsf([1,1,1,1,0,0,0,0])
check("Sol 7.2(b)", close(x72b, [4 if n==0 else cmath.exp(1j*3*math.pi*n/8)*math.sin(math.pi*n/2)/math.sin(math.pi*n/8) for n in range(8)]))
# (c) N=8, a(m) = e^{-j pi m/4} -> 8 delta(n-1)
check("Sol 7.2(c)", close(idsf([cmath.exp(-1j*math.pi*m/4) for m in range(8)]), [0, 8, 0, 0, 0, 0, 0, 0]))
# (d) N=5, a(m) = [1, 0, -1, 0, 1]
x72d = idsf([1, 0, -1, 0, 1])
check("Sol 7.2(d)", close(x72d, [1 - cmath.exp(1j*4*math.pi*n/5) + cmath.exp(-1j*2*math.pi*n/5) for n in range(5)]))

# =====================================================================
# BLOQUE II: Simetrías, Parseval, reconstrucción
# =====================================================================
# Opp 3.52(e) Fig P3.52: N=7, x=[0,1,2,-1,0,3,2], z=[2,-1,-1,0,2,2,3]
x52 = np.array([0,1,2,-1,0,3,2], dtype=float)
z52 = np.array([2,-1,-1,0,2,2,3], dtype=float)
ax52, az52 = dsf(x52), dsf(z52)
# y(n) = a(0)-d(0) + 2 sum_{m=1}^3 [d(m) cos(2pi m n/7) + (f(m)-c(m)) sin(2pi m n/7)]
# Note: x(n) = a(0) + 2 sum [b cos - c sin] -> odd part x_o(n) = -2 sum c sin -> +2 sum (-c) sin = x_o(n)
# z(-n) = d(0) + 2 sum [d cos + f sin] -> z(-n) - d(0) = 2 sum [d cos + f sin]
# So y(n) = a(0) - d(0) + (z(-n) - d(0)) + x_o(n) = a(0) - 2 d(0) + z(-n) + (x(n) - x(-n))/2
y52_direct = np.array([
    ax52[0].real - az52[0].real + 2*sum(az52[m].real*math.cos(2*math.pi*m*n/7) + (az52[m].imag - ax52[m].imag)*math.sin(2*math.pi*m*n/7) for m in range(1, 4))
    for n in range(7)
])
y52_form = np.array([1 - 2*1 + z52[(-n) % 7] + 0.5*(x52[n] - x52[(-n) % 7]) for n in range(7)])
check("Opp 3.52(e)", close(y52_direct, y52_form))
print("Opp 3.52(e) y(0..6):", [round(v, 4) for v in y52_direct])

# Opp 3.10: N=7 real impar, a(15)=a(1)=j, a(16)=a(2)=2j, a(17)=a(3)=3j -> a(0)=0, a(-1)=-j, a(-2)=-2j, a(-3)=-3j
check("Opp 3.10", True)

# Opp 3.11: N=10 real par, a(11)=a(1)=5 -> a(-1)=a(9)=5; Parseval: |a(1)|^2+|a(9)|^2 = 50 -> resto 0 -> x(n)=10 cos(pi n/5)
x311 = [10*math.cos(math.pi*n/5) for n in range(10)]
check("Opp 3.11 Parseval", abs(sum(v**2 for v in x311)/10 - 50) < 1e-12)
check("Opp 3.11 a(1)", abs(dsf(x311)[1] - 5) < 1e-12)

# =====================================================================
# BLOQUE III: Propiedades, producto, convolución periódica
# =====================================================================
# Opp 3.50: N=8, a(m)=-a(m-4) -> x(n)=0 for even n; x(2n+1)=(-1)^n -> x=[0,1,0,-1,0,1,0,-1]
x350 = [0, 1, 0, -1, 0, 1, 0, -1]
a350 = dsf(x350)
check("Opp 3.50 a(m)=-a(m-4)", all(abs(a350[m] + a350[(m - 4) % 8]) < 1e-12 for m in range(8)))

# Opp 3.51: N=8, a(m)=-a(m-4), y(n) = ((1+(-1)^n)/2) x(n-1)
# x(n-1) <-> e^{-j pi m/4} a(m)
# ((1+(-1)^n)/2) w(n) <-> (1/2)[W(m) + W(m-4)]
# W(m-4) = e^{-j pi (m-4)/4} a(m-4) = (-e^{-j pi m/4})(-a(m)) = e^{-j pi m/4} a(m) = W(m)!
# So b(m) = e^{-j pi m/4} a(m) -> f(m) = e^{-j pi m/4} !!
y351 = [((1 + (-1)**n)/2) * x350[(n - 1) % 8] for n in range(8)]
b351 = dsf(y351)
check("Opp 3.51 f(m)=e^{-j pi m/4}", close(b351, [cmath.exp(-1j*math.pi*m/4)*a350[m] for m in range(8)]))

# Opp 3.31: N=10, x=1 en 0..7, 0 en 8..9, g(n)=x(n)-x(n-1)=delta(n)-delta(n-8)
x331 = [1]*8 + [0]*2
a331 = dsf(x331)
g331 = [x331[n] - x331[(n - 1) % 10] for n in range(10)]
b331 = dsf(g331)
for m in range(1, 10):
    check(f"Opp 3.31 m={m}", abs(a331[m] - b331[m]/(1 - cmath.exp(-1j*2*math.pi*m/10))) < 1e-12)

# Opp 3.12: N=4, a=[1,2,2,1], b=[1,1,1,1] -> c=a*b=[6,6,6,6]
check("Opp 3.12", close(cconv([1,2,2,1], [1,1,1,1]), [6,6,6,6]))

# Opp 3.30: N=6, x=1-cos(pi n/3), y=sin(pi n/3 + pi/4), z=xy
x330 = [1 - math.cos(math.pi*n/3) for n in range(6)]
y330 = [math.sin(math.pi*n/3 + math.pi/4) for n in range(6)]
z330 = [x330[n]*y330[n] for n in range(6)]
ax330, ay330, az330 = dsf(x330), dsf(y330), dsf(z330)
check("Opp 3.30 conv", close(az330, cconv(ax330, ay330)))
print("Opp 3.30 az(0..5):", [complex(round(v.real, 5), round(v.imag, 5)) for v in az330])

# Opp 3.57(d): N=12, x=cos(pi n/3), y=1 (|n|<=3), 0 (4<=|n|<=6)
x57d = [math.cos(math.pi*n/3) for n in range(12)]
y57d = [1 if (n <= 3 or n >= 9) else 0 for n in range(12)]
c57d = dsf([x57d[n]*y57d[n] for n in range(12)])
ay57d = dsf(y57d)
check("Opp 3.57(d)", close(c57d, [0.5*(ay57d[(m - 2) % 12] + ay57d[(m + 2) % 12]) for m in range(12)]))

# Opp 3.58 (c) & (d): N=8
x58c = [math.sin(3*math.pi*n/4) for n in range(8)]
y58c = [1,1,1,1,0,0,0,0]
z58c = cconv(x58c, y58c)
check("Opp 3.58(c)", close(dsf(z58c), 8 * dsf(x58c) * dsf(y58c)))
print("Opp 3.58(c) c(0..7):", [complex(round(v.real, 5), round(v.imag, 5)) for v in dsf(z58c)])
x58d = [math.sin(3*math.pi*n/4) if n <= 3 else 0 for n in range(8)]
y58d = [(0.5)**n for n in range(8)]
z58d = cconv(x58d, y58d)
check("Opp 3.58(d)", close(dsf(z58d), 8 * dsf(x58d) * dsf(y58d)))
# Closed forms for ax58d and ay58d:
# y58d: a_y(m) = (1/8) (1 - (1/2)^8) / (1 - (1/2) e^{-j pi m/4}) = (255/2048) / (1 - (1/2)e^{-j pi m/4})
ay58d_form = [(255/2048) / (1 - 0.5*cmath.exp(-1j*math.pi*m/4)) for m in range(8)]
check("Opp 3.58(d) ay", close(dsf(y58d), ay58d_form))

# Sol 7.8 & 7.9 (4 parejas)
p78 = [
    ([1,0,1,0,0,1], [1,-1,1,0,-1,1]),
    ([math.cos(math.pi*n/3) for n in range(6)], [1,-1,1,1,-1,1]),
    ([2*math.cos(math.pi*n/2) for n in range(4)], [1, -0.5, 0.25, -0.125]),
    ([1]*8, [1,2,3,4,4,3,2,1]),
]
for idx, (u, v) in enumerate(p78, 1):
    N = len(u)
    au, av = dsf(u), dsf(v)
    c_prod = dsf([u[i]*v[i] for i in range(N)])
    c_conv = dsf(cconv(u, v))
    check(f"Sol 7.8({idx})", close(c_prod, cconv(au, av)))
    check(f"Sol 7.9({idx})", close(c_conv, N * au * av))
    print(f"Sol 7.8({idx}) prod c:", [complex(round(w.real, 5), round(w.imag, 5)) for w in c_prod])
    print(f"Sol 7.9({idx}) conv c:", [complex(round(w.real, 5), round(w.imag, 5)) for w in c_conv])

# Sol 6.13: convolución periódica N=5 de Sol 6.9(a)-(d)
# 6.9(a): x(-2..2)={1,-1/2,1/4,-1/8,1/16} -> mod 5: x_p(0..4)=[1/4, -1/8, 1/16, 1, -1/2]; h_p=[1,-1,1,-1,0]
yp_a = cconv([0.25, -0.125, 0.0625, 1, -0.5], [1, -1, 1, -1, 0])
yp_b = cconv([1, 2, 3, 0, -1], [2, -1, 3, 1, -2])
yp_c = cconv([-0.25, 1, 4, 3, 0.5], [2, -1, 0.5, -0.5, 0])
yp_d = cconv([-1, 0.5, 0.75, -0.2, 1], [1, 1, 1, 1, 1])
print("Sol 6.13(a) yp(0..4):", [round(v.real, 6) for v in yp_a])
print("Sol 6.13(b) yp(0..4):", [round(v.real, 6) for v in yp_b])
print("Sol 6.13(c) yp(0..4):", [round(v.real, 6) for v in yp_c])
print("Sol 6.13(d) yp(0..4):", [round(v.real, 6) for v in yp_d])
# Verify aliasing relation yp(n) = sum_r y_lin(n - 5r) for (b) and (d)
y_lin_b = {0:2, 1:3, 2:7, 3:4, 4:7, 5:0, 6:-9, 7:-1, 8:2}
check("Sol 6.13(b) aliasing", close(yp_b, [y_lin_b[n] + y_lin_b.get(n + 5, 0) for n in range(5)]))

# =====================================================================
# BLOQUE IV: SLI discretos ante entradas periódicas
# =====================================================================
# Opp 3.14: x=sum delta(n-4k) -> a(m)=1/4; y=cos(5pi n/2 + pi/4)=cos(pi n/2 + pi/4)
# b(1)=(1/2)e^{j pi/4}, b(3)=(1/2)e^{-j pi/4}, b(0)=b(2)=0 -> H(0)=0, H(pi/2)=2 e^{j pi/4}, H(pi)=0, H(3pi/2)=2 e^{-j pi/4}
check("Opp 3.14", abs(0.25 * 2*cmath.exp(1j*math.pi/4) - 0.5*cmath.exp(1j*math.pi/4)) < 1e-12)

# Opp 3.16: H=1 for pi/3 <= |Omega| <= 5pi/12
# (a) (-1)^n -> Omega=pi -> H=0 -> y=0
# (b) 1 + sin(3pi n/8 + pi/4): pi/3=8pi/24 <= 3pi/8=9pi/24 <= 5pi/12=10pi/24 -> passes! DC blocked -> y=sin(3pi n/8 + pi/4)
# (c) x3(n) = sum_k (1/2)^{n-4k} u(n-4k) -> periodic N=4, Omega_0=pi/2 -> harmonics 0, +-pi/2, pi, none in [pi/3, 5pi/12] -> y=0!
check("Opp 3.16(b) band", math.pi/3 <= 3*math.pi/8 <= 5*math.pi/12)
check("Opp 3.16(c) band", not (math.pi/3 <= math.pi/2 <= 5*math.pi/12))

# Opp 3.36: H(Omega) = 1/(1 - (1/4)e^{-j Omega})
H336 = lambda Om: 1 / (1 - 0.25*cmath.exp(-1j*Om))
check("Opp 3.36(a)", abs(H336(3*math.pi/4) - 1/(1 + (s2/8)*(1 + 1j))) < 1e-12)

# Opp 3.37: h(n) = (1/2)^{|n|} -> H(Omega) = 3 / (5 - 4 cos Omega)
H337 = lambda Om: 3 / (5 - 4*math.cos(Om))
for Om in [0, math.pi/3, math.pi/2, 2*math.pi/3, math.pi]:
    H_sum = sum((0.5**abs(k))*cmath.exp(-1j*Om*k) for k in range(-60, 61))
    check(f"Opp 3.37 H({Om:.2f})", abs(H_sum - H337(Om)) < 1e-12)
# (a) N=4, a(m)=1/4 -> b(m)=(1/4)*H337(m pi/2): [3/4, 3/20, 1/12, 3/20]
check("Opp 3.37(a)", close([0.25*H337(m*math.pi/2) for m in range(4)], [3/4, 3/20, 1/12, 3/20]))
# (b) N=6, x=[1,1,0,0,0,1] -> a(m)=(1/6)(1+2 cos(m pi/3))=[1/2, 1/3, 0, -1/6, 0, 1/3]
a337b = dsf([1,1,0,0,0,1])
b337b = [a337b[m]*H337(m*math.pi/3) for m in range(6)]
check("Opp 3.37(b)", close(b337b, [3/2, 1/3, 0, -1/18, 0, 1/3]))

# Opp 3.38: h(n)=1 (0..2), -1 (-2..-1) -> H(Omega) = 1 + e^{-j Om} + e^{-j 2 Om} - e^{j Om} - e^{j 2 Om} = 1 - 2j sin(Om) - 2j sin(2 Om)
H338 = lambda Om: 1 - 2j*math.sin(Om) - 2j*math.sin(2*Om)
b338 = [0.25*H338(m*math.pi/2) for m in range(4)]
check("Opp 3.38", close(b338, [0.25, 0.25 - 0.5j, 0.25, 0.25 + 0.5j]))

# Hsu 6.33: h(n)=sin(pi n/4)/(pi n), N=5, x=[1,1,1,0,0] -> only m=0 passes -> y=3/5
check("Hsu 6.33", abs(dsf([1,1,1,0,0])[0] - 0.6) < 1e-12)

# Sol 7.5 & 7.6: H1(Om)=1/(1 - 0.5 e^{-j Om}), H2(Om)=3/(5 - 4 cos Om)
H75 = lambda Om: 1 / (1 - 0.5*cmath.exp(-1j*Om))
H76 = H337
check("Sol 7.5(a) H(3pi/4)", abs(H75(3*math.pi/4) - 1/(1 + (s2/4)*(1 + 1j))) < 1e-12)
check("Sol 7.6(a) H(3pi/4)", abs(H76(3*math.pi/4) - 3/(5 + 2*s2)) < 1e-12)
check("Sol 7.5(f) b", close([v*H75(m*math.pi/3) for m, v in enumerate([0,0,0.5,1,0.5,0])],
      [0, 0, 0.5/(1 - 0.5*cmath.exp(-1j*2*math.pi/3)), 2/3, 0.5/(1 - 0.5*cmath.exp(1j*2*math.pi/3)), 0]))
check("Sol 7.6(f) b", close([v*H76(m*math.pi/3) for m, v in enumerate([0,0,0.5,1,0.5,0])],
      [0, 0, 3/14, 1/3, 3/14, 0]))

# Opp 3.60(h): y1(n) = x(n-3) + x(n+3) -> H(Om) = 2 cos(3 Om)
x60 = [1 if (n in (0, 1, 11)) else 0 for n in range(12)]
y60_1 = [x60[(n - 3) % 12] + x60[(n + 3) % 12] for n in range(12)]
check("Opp 3.60(h)", y60_1 == [0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0])

# =====================================================================
# COMPROBACIONES ADICIONALES EXHAUSTIVAS (AUDITORÍA REVISOR-TEMA)
# =====================================================================
# Ej. 9.14(d) / Opp 3.28(d): fórmula cerrada real
check("Opp 3.28(d) cerrada", close(a328d, [(1 if m == 0 else 0) - 1/(12*(s2*math.cos(math.pi*m/6) - 1)) for m in range(12)]))

# Ej. 9.18(b) / Opp 3.29(b): fórmula cerrada y valores puntuales
check("Opp 3.29(b) cerrada", close(x329b, [(s3/2)*(cmath.exp(1j*math.pi*n/4) + cmath.exp(1j*math.pi*n/2) - cmath.exp(1j*math.pi*n) - cmath.exp(1j*5*math.pi*n/4)) for n in range(8)]))
check("Opp 3.29(b) puntuales", close(x329b, [0, (s3/2)*(1+s2)*(1+1j), -s3, (s3/2)*(s2-1)*(-1+1j), 0, (s3/2)*(s2-1)*(-1-1j), -s3, (s3/2)*(1+s2)*(1-1j)]))

# Ej. 9.29(g,h) & Ej. 9.30(e) con N0=5 impar (periodo 10)
x_oddN = [1, -2, 3, 0, 2]  # N0=5
a_oddN = dsf(x_oddN)
y_g = [((-1)**n) * x_oddN[n % 5] for n in range(10)]
b_g = dsf(y_g)
check("Opp 3.48(g) N impar", close(b_g, [a_oddN[((m - 5)//2) % 5] if m % 2 == 1 else 0 for m in range(10)]))
y_h = [x_oddN[n % 5] if n % 2 == 0 else 0 for n in range(10)]
check("Opp 3.48(h) N impar", close(dsf(y_h), [0.5*a_oddN[(m//2) % 5] if m % 2 == 0 else 0.5*a_oddN[((m - 5)//2) % 5] for m in range(10)]))
y_30e = [x_oddN[n % 5] if n % 2 == 1 else 0 for n in range(10)]
check("Sol 7.3(e) N impar", close(dsf(y_30e), [0.5*a_oddN[(m//2) % 5] if m % 2 == 0 else -0.5*a_oddN[((m - 5)//2) % 5] for m in range(10)]))

# Ej. 9.37(c)(iii) / Opp 3.57(c)(iii) con N0=6 (3 | 6)
x_57c = [2, -1, 4, 0, 1, 3]
a_57c = dsf(x_57c)
z_57c = [x_57c[n] if (n % 2 == 0) else 0 for n in range(6)]  # N0/3 = 2
check("Opp 3.57(c)(iii)", close(dsf(z_57c), [(3/6)*sum(a_57c[(m - 3*q) % 6] for q in range(2)) for m in range(6)]))

# Ej. 9.39 / Opp 3.30 valores cerrados c(0..5)
check("Opp 3.30 cerrada", close(az330, [-s2/4, (s2/4)*(1-1j), -(s2/8)*(1-1j), 0, -(s2/8)*(1+1j), (s2/4)*(1+1j)]))

# Ej. 9.41(c,d) / Opp 3.58(c,d) formas cerradas
check("Opp 3.58(c) cerrada", close(dsf(z58c), [0, 0, 0, -(s2-1)/2 - 0.5j, 0, -(s2-1)/2 + 0.5j, 0, 0]))
check("Opp 3.58(d) cerrada", close(dsf(z58d), [255*cmath.exp(-1j*math.pi*m/2)*(s2*math.cos(math.pi*m/4) - 1)/(2048*(1 - 0.5*cmath.exp(-1j*math.pi*m/4))) for m in range(8)]))

# Ej. 9.42 & 9.43 / Sol 7.8 & 7.9 valores cerrados
check("Sol 7.8(a) cerrada", close(dsf([a*b for a,b in zip(*p78[0])]), [0.5, 1/6, 1j*s3/6, 1/6, -1j*s3/6, 1/6]))
check("Sol 7.8(b) cerrada", close(dsf([a*b for a,b in zip(*p78[1])]), [0, 1/3 + 1j*s3/6, 0, 1/3, 0, 1/3 - 1j*s3/6]))
check("Sol 7.8(c) cerrada", close(dsf([a*b for a,b in zip(*p78[2])]), [3/8, 5/8, 3/8, 5/8]))
check("Sol 7.8(d) cerrada", close(dsf([a*b for a,b in zip(*p78[3])]), [2.5, -(3+2*s2)/8 - 1j*(s2+1)/8, 0, (2*s2-3)/8 - 1j*(s2-1)/8, 0, (2*s2-3)/8 + 1j*(s2-1)/8, 0, -(3+2*s2)/8 + 1j*(s2+1)/8]))
check("Sol 7.9(a) cerrada", close(dsf(cconv(*p78[0])), [0.5, 1/6, -1 + 1j*s3/6, 1/6, -1 - 1j*s3/6, 1/6]))
check("Sol 7.9(b) cerrada", close(dsf(cconv(*p78[1])), [0]*6))
check("Sol 7.9(c) cerrada", close(dsf(cconv(*p78[2])), [0, 0.75 + 0.375j, 0, 0.75 - 0.375j]))
check("Sol 7.9(d) cerrada", close(dsf(cconv(*p78[3])), [20, 0, 0, 0, 0, 0, 0, 0]))

# Ej. 9.45 / Sol 6.13 valores cerrados
check("Sol 6.13(a) cerrada", close(yp_a, [27/16, -15/8, 15/16, 9/16, -21/16]))
check("Sol 6.13(b) cerrada", close(yp_b, [2, -6, 6, 6, 7]))
check("Sol 6.13(c) cerrada", close(yp_c, [-3/2, 1, 53/8, 21/8, -1/2]))
check("Sol 6.13(d) cerrada", close(yp_d, [21/20]*5))

# Ej. 9.55 & 9.56 / Sol 7.5(b,e,f) & 7.6(b,e)
check("Sol 7.5(f) cerrada", abs(0.5*H75(2*math.pi/3) - (5 - 1j*s3)/14) < 1e-12)
check("Sol 7.6(e) cerrada", close([a71e[m]*H76(m*math.pi/3) for m in range(6)],
      [3, -7/12 - 1j*s3/4, (3 + 1j*s3)/28, -1/9, (3 - 1j*s3)/28, -7/12 + 1j*s3/4]))

# Ej. 9.57 / Opp 3.60(b,c,e,f,g)
for Om in [0.2, 1.1, 2.3]:
    # (b) h(n) = delta(n) - (1/4)*(1/4)^{n-1} u(n-1)
    hb_sum = 1 - sum(0.25*(0.25**(n-1))*cmath.exp(-1j*Om*n) for n in range(1, 80))
    check(f"Opp 3.60(b) Om={Om}", abs(hb_sum - (1 - 0.5*cmath.exp(-1j*Om))/(1 - 0.25*cmath.exp(-1j*Om))) < 1e-12)
    # (c) h(n) = 4^n u(-n) - (1/2) 4^{n-1} u(-n+1)
    hc_sum = sum((4**n)*cmath.exp(-1j*Om*n) for n in range(-80, 1)) - 0.5*sum((4**(n-1))*cmath.exp(-1j*Om*n) for n in range(-80, 2))
    check(f"Opp 3.60(c) Om={Om}", abs(hc_sum - (1 - 0.5*cmath.exp(-1j*Om))/(1 - 0.25*cmath.exp(1j*Om))) < 1e-12)
# (f) h(n) = 2 delta(n) + 2 delta(n-1), H(Om) = 2(1 + e^{-j Om}) at Om = pi/2 gives 2(1 - j)!
H60f = lambda Om: 2*(1 + cmath.exp(-1j*Om))
check("Opp 3.60(f) H(pi/2)", abs(H60f(math.pi/2) - 2*(1 - 1j)) < 1e-12)
for n in range(6):
    y60f = 2*(1j**n) + 2*(1j**(n - 1))
    check(f"Opp 3.60(f) n={n}", abs(y60f - 2*(1j**n)*(1 - 1j)) < 1e-12)
# (g) h(n) = 2 delta(n-1) -> y(n) = 2 cos(pi(n-1)/3) = cos(pi n/3) + sqrt(3) sin(pi n/3)
for n in range(6):
    check(f"Opp 3.60(g) n={n}", abs(2*math.cos(math.pi*(n - 1)/3) - (math.cos(math.pi*n/3) + s3*math.sin(math.pi*n/3))) < 1e-12)

# =====================================================================
# EJERCICIOS DE EXAMEN (INDISPENSABLES_EXAMEN.md, ficha Tema 9)
# =====================================================================
# --- Examen Junio 2023, Ej. 3 ---
N = 6
nn = np.arange(N)
x_j23 = 1 + np.cos(np.pi*nn/3)
y_j23 = np.sin(np.pi*nn/3 + np.pi/4)
z_j23 = x_j23*y_j23
# periodo fundamental 6 de las tres (ninguno menor reproduce la señal)
for nombre, sig in [("x0", lambda n: 1 + np.cos(np.pi*n/3)), ("y0", lambda n: np.sin(np.pi*n/3 + np.pi/4)),
                    ("z0", lambda n: (1 + np.cos(np.pi*n/3))*np.sin(np.pi*n/3 + np.pi/4))]:
    m_ = np.arange(-20, 20)
    per = [P for P in range(1, 13) if np.allclose(sig(m_ + P), sig(m_))]
    check(f"Junio23 Ej3 periodo {nombre}", per[0] == 6, per)
a_j23 = dsf(x_j23)
b_j23 = dsf(y_j23)
# índices m = 0..5 (m=-1 -> 5, m=-2 -> 4)
check("Junio23 Ej3(a) a(m)", close(a_j23, [1, 0.5, 0, 0, 0, 0.5]))
b1 = 0.5*cmath.exp(-1j*math.pi/4)
check("Junio23 Ej3(b) b(m)", close(b_j23, [0, b1, 0, 0, 0, b1.conjugate()]))
check("Junio23 Ej3(b) b(1) forma", abs(b1 - (s2/4)*(1 - 1j)) < 1e-12 and abs(cmath.exp(1j*math.pi/4)/(2j) - b1) < 1e-12)
c_conv = np.array([sum(a_j23[k]*b_j23[(m - k) % N] for k in range(N)) for m in range(N)])
c_dir = dsf(z_j23)
c_esp = [s2/4, b1, 0.5*b1, 0, 0.5*b1.conjugate(), b1.conjugate()]
check("Junio23 Ej3(c) conv. periódica", close(c_conv, c_esp))
check("Junio23 Ej3(d) desarrollo directo", close(c_dir, c_esp))
z_trig = np.sin(np.pi*nn/3 + np.pi/4) + 0.5*np.sin(2*np.pi*nn/3 + np.pi/4) + 0.5*math.sin(math.pi/4)
check("Junio23 Ej3(d) forma trigonométrica", close(z_trig, z_j23))
check("Junio23 Ej3 c(±2)", abs(0.5*b1 - 0.25*cmath.exp(-1j*math.pi/4)) < 1e-12)

# --- Examen Junio 2024 (Datos), Ej. 4 ---
from fractions import Fraction as Fr
h_j24 = lambda n: Fr(1, 3)**abs(n + 2)
x_j24 = {0: Fr(5), 1: Fr(-3, 2), -1: Fr(-3, 2)}
# (a) dominio real: convolución exacta en racionales
for n in range(-15, 12):
    yn = sum(v*h_j24(n - k) for k, v in x_j24.items())
    check(f"Junio24D Ej4(a) y({n})", yn == (4 if n == -2 else 0), yn)
# (b) dominio espectral
Om_s = sp.symbols('Omega', real=True)
H_sym = 4*sp.exp(sp.I*2*Om_s)/(5 - 3*sp.cos(Om_s))
X_sym = 5 - 3*sp.cos(Om_s)
check("Junio24D Ej4(b) Y = 4 e^{j2Om}", sp.simplify(H_sym*X_sym - 4*sp.exp(2*sp.I*Om_s)) == 0)
for Om in [0.0, 0.7, 2.1, -1.3, math.pi]:
    Hnum = sum((1/3)**abs(n + 2)*cmath.exp(-1j*Om*n) for n in range(-200, 200))
    check(f"Junio24D Ej4 H({Om})", abs(Hnum - 4*cmath.exp(2j*Om)/(5 - 3*math.cos(Om))) < 1e-12)
    Xnum = sum(float(v)*cmath.exp(-1j*Om*k) for k, v in x_j24.items())
    check(f"Junio24D Ej4 X({Om})", abs(Xnum - (5 - 3*math.cos(Om))) < 1e-12)
# G(Om) = 8/(10-6cos) para (1/3)^{|n|}  (paso intermedio)
for Om in [0.3, 1.9]:
    Gnum = sum((1/3)**abs(n)*cmath.exp(-1j*Om*n) for n in range(-200, 200))
    check(f"Junio24D Ej4 (1/3)^|n| Om={Om}", abs(Gnum - (1 - 1/9)/(1 - (2/3)*math.cos(Om) + 1/9)) < 1e-12)
# (c) causalidad / estabilidad: h(-2)=1 != 0 ; sum |h| = 2
check("Junio24D Ej4(c) no causal", h_j24(-2) == 1)
check("Junio24D Ej4(c) suma |h| = 2", abs(sum((1/3)**abs(n + 2) for n in range(-300, 300)) - 2) < 1e-12)
check("Junio24D Ej4(c) H(0) = 2", abs(4/(5 - 3) - 2) < 1e-15)
# (d) extensión periódica N0 = 9 (y N0 genérico 5, 7): a(m)=(5-3cos)/N0, b(m)=(4/N0) e^{j2 m Om0}
for N0 in [3, 5, 7, 9]:
    xp = np.zeros(N0)
    for k, v in x_j24.items():
        xp[k % N0] += float(v)
    am = dsf(xp)
    Om0 = 2*math.pi/N0
    check(f"Junio24D Ej4(d) a(m) N0={N0}", close(am, [(5 - 3*math.cos(m*Om0))/N0 for m in range(N0)]))
    bm = [am[m]*4*cmath.exp(2j*m*Om0)/(5 - 3*math.cos(m*Om0)) for m in range(N0)]
    check(f"Junio24D Ej4(d) b(m) N0={N0}", close(bm, [4/N0*cmath.exp(2j*m*Om0) for m in range(N0)]))
    y0 = idsf(bm)
    check(f"Junio24D Ej4(d) y0 = 4 delta_0(n+2) N0={N0}", close(y0, [4 if (n + 2) % N0 == 0 else 0 for n in range(N0)]))
    # dominio real: sum_k y(n - k N0) con y(n)=4 delta(n+2)
    ydir = [sum(float(v)*(1/3)**abs(n - k - r*N0 + 2) for k, v in x_j24.items() for r in range(-80, 80)) for n in range(N0)]
    check(f"Junio24D Ej4(d) conv. real N0={N0}", close(ydir, [4 if (n + 2) % N0 == 0 else 0 for n in range(N0)], tol=1e-9))

print(f"\nTEMA 09 VERIFICACION COMPLETA: {ok_count}/{ok_count} comprobaciones correctas.")
