#!/usr/bin/env python3
"""Verificación matemática del Capítulo 8 (Autenticación: Entropía, Salt y Biometría FAR/FRR/CER)."""
import math
from scipy.stats import norm

ok = 0
total = 0

def check(name, cond, detail=""):
    global ok, total
    total += 1
    assert cond, f"FALLO en {name}: {detail}"
    ok += 1
    print(f"[OK] {name} -> {detail}")

# ---------------------------------------------------------------------
# Ejercicio 8.1: Espacio de claves, entropía y tiempo de fuerza bruta
# ---------------------------------------------------------------------
N_weak = 26 ** 6
H_weak = math.log2(N_weak)
R_fast = 1e10  # 10^10 hashes/s (GPU sobre hash rápido sin KDF)
t_weak_avg = N_weak / (2 * R_fast)  # segundos

N_strong = 94 ** 10
H_strong = math.log2(N_strong)
t_strong_fast_s = N_strong / (2 * R_fast)
sec_per_year = 365.25 * 86400
t_strong_fast_yr = t_strong_fast_s / sec_per_year

R_bcrypt = 1e4  # 10^4 hashes/s (bcrypt adaptativo)
t_strong_bcrypt_yr = (N_strong / (2 * R_bcrypt)) / sec_per_year

check("Ej8.1 N_weak = 26^6", N_weak == 308_915_776, f"N={N_weak:,}")
check("Ej8.1 H_weak", abs(H_weak - 28.2026) < 1e-3, f"H={H_weak:.4f} bits")
check("Ej8.1 t_weak_avg (10^10 H/s)", abs(t_weak_avg - 0.015446) < 1e-4, f"t={t_weak_avg*1000:.2f} ms")
check("Ej8.1 H_strong (94^10)", abs(H_strong - 65.5459) < 1e-3, f"H={H_strong:.4f} bits")
check("Ej8.1 t_strong_fast_yr", abs(t_strong_fast_yr - 85.338) < 0.1, f"t={t_strong_fast_yr:,.2f} años")
check("Ej8.1 t_strong_bcrypt_yr", abs(t_strong_bcrypt_yr - 8.5338e7) < 1e5, f"t={t_strong_bcrypt_yr:.3e} años")

# ---------------------------------------------------------------------
# Ejercicio 8.2: Efecto del SALT en ataque de diccionario
# ---------------------------------------------------------------------
U = 50_000        # usuarios en fichero robado
D = 10_000_000    # palabras en diccionario (10^7)
R_dict = 1e8      # 10^8 hashes/s
hashes_no_salt = D
t_no_salt = hashes_no_salt / R_dict

hashes_with_salt = U * D
t_with_salt_s = hashes_with_salt / R_dict
t_with_salt_h = t_with_salt_s / 3600
factor = hashes_with_salt / hashes_no_salt

check("Ej8.2 sin salt", abs(t_no_salt - 0.1) < 1e-9, f"{hashes_no_salt:,} hashes -> {t_no_salt:.2f} s")
check("Ej8.2 con salt", hashes_with_salt == 500_000_000_000 and abs(t_with_salt_s - 5000.0) < 1e-6,
      f"{hashes_with_salt:,} hashes -> {t_with_salt_s:.0f} s ({t_with_salt_h:.2f} h)")
check("Ej8.2 factor multiplicador", factor == U, f"x{int(factor):,}")

# ---------------------------------------------------------------------
# Ejercicio 8.3: Biometría (FAR, FRR, CER/EER y umbrales)
# ---------------------------------------------------------------------
mu_imp, sigma = 0.30, 0.10
mu_gen = 0.70

def far(tau):
    # Probabilidad de que un impostor obtenga puntuación >= tau
    return 1.0 - norm.cdf((tau - mu_imp) / sigma)

def frr(tau):
    # Probabilidad de que un usuario genuino obtenga puntuación < tau
    return norm.cdf((tau - mu_gen) / sigma)

tau_eer = 0.50
far_eer, frr_eer = far(tau_eer), frr(tau_eer)
check("Ej8.3 CER/EER en tau=0.50", abs(far_eer - frr_eer) < 1e-12 and abs(far_eer - 0.02275013) < 1e-6,
      f"FAR=FRR={far_eer*100:.3f}%")

tau_high = 0.65
far_high, frr_high = far(tau_high), frr(tau_high)
check("Ej8.3 Alta seguridad tau=0.65", abs(far_high - 0.00023263) < 1e-6 and abs(frr_high - 0.3085375) < 1e-5,
      f"FAR={far_high*100:.4f}%, FRR={frr_high*100:.2f}%")

tau_low = 0.40
far_low, frr_low = far(tau_low), frr(tau_low)
check("Ej8.3 Uso civil/forense tau=0.40", abs(far_low - 0.1586553) < 1e-5 and abs(frr_low - 0.0013499) < 1e-6,
      f"FAR={far_low*100:.2f}%, FRR={frr_low*100:.3f}%")

print(f"\nTOTAL VERIFICACIONES CAP. 8: {ok}/{total} PASSED")
