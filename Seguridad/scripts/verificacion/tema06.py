#!/usr/bin/env python3
"""Verificación matemática y criptográfica independiente del Capítulo 6 (X.509, DSA y RSA-PSS).

Ejecutar:
    .venv/bin/python Seguridad/scripts/verificacion/tema06.py
"""
from __future__ import annotations

import math

OK = 0
FAIL = 0


def check(nombre: str, obtenido, esperado) -> None:
    global OK, FAIL
    if obtenido == esperado:
        OK += 1
        print(f"[OK ] {nombre}: {obtenido}")
    else:
        FAIL += 1
        print(f"[ERR] {nombre}: obtenido={obtenido} != esperado={esperado}")


def dsa_sign(p: int, q: int, g: int, X: int, K: int, z: int) -> tuple[int, int]:
    r = pow(g, K, p) % q
    k_inv = pow(K, -1, q)
    s = (k_inv * (z + X * r)) % q
    return r, s


def dsa_verify(p: int, q: int, g: int, Y: int, z: int, r: int, s: int) -> tuple[int, int, int, int, bool]:
    assert 0 < r < q and 0 < s < q
    w = pow(s, -1, q)
    u1 = (z * w) % q
    u2 = (r * w) % q
    v = ((pow(g, u1, p) * pow(Y, u2, p)) % p) % q
    return w, u1, u2, v, (v == r)


def test_ejemplo_diapositivas_dsa():
    """Diapositivas 12-15 de Tema2-5.pdf: p=223, q=37, beta=19 -> g=17, X=25 -> Y=30, K=12, z=30."""
    p, q, beta = 223, 37, 19
    g = pow(beta, (p - 1) // q, p)
    X = 25
    Y = pow(g, X, p)
    check("Diapo 13 DSA g=17, Y=30", (g, Y), (17, 30))
    r, s = dsa_sign(p, q, g, X, K=12, z=30)
    check("Diapo 14 DSA firma (r,s)=(23,35)", (r, s), (23, 35))
    w, u1, u2, v, valido = dsa_verify(p, q, g, Y, z=30, r=r, s=s)
    check("Diapo 15 DSA verificación (w=18, u1=22, u2=7, v=23, True)", (w, u1, u2, v, valido), (18, 22, 7, 23, True))


def test_ej01_dsa_completo():
    """Ejercicio 6.1: Generación completa de parámetros DSA, firma y verificación propios."""
    # p = 307 (primo), p-1 = 306 = 2 * 9 * 17 -> q = 17 (primo divisor de p-1)
    p, q, beta = 307, 17, 2
    assert (p - 1) % q == 0
    g = pow(beta, (p - 1) // q, p)  # 2^18 mod 307
    assert g != 1 and pow(g, q, p) == 1
    X = 9  # 1 <= X <= 16
    Y = pow(g, X, p)
    check("Ej 6.1 DSA g=273, Y=102", (g, Y), (273, 102))
    # Firmar z=11 con K=5
    r, s = dsa_sign(p, q, g, X, K=5, z=11)
    check("Ej 6.1 DSA firma (r,s)=(14, 7)", (r, s), (14, 7))
    # Verificar firma
    w, u1, u2, v, valido = dsa_verify(p, q, g, Y, z=11, r=r, s=s)
    check("Ej 6.1 DSA verificación (w=5, u1=4, u2=2, v=14, True)", (w, u1, u2, v, valido), (5, 4, 2, 14, True))


def test_ej02_dsa_ataque_reutilizacion_K():
    """Ejercicio 6.2: Recuperación de la clave privada X en DSA al reutilizar el mismo efímero K."""
    p, q, g, X, K = 223, 37, 17, 25, 12
    r1, s1 = dsa_sign(p, q, g, X, K, z=30)
    r2, s2 = dsa_sign(p, q, g, X, K, z=19)
    check("Ej 6.2 mismo r al reutilizar K", (r1, r2), (23, 23))
    check("Ej 6.2 firmas s1=35, s2=31", (s1, s2), (35, 31))
    # Atacante recupera K = (z1 - z2) * (s1 - s2)^(-1) mod q
    K_rec = ((30 - 19) * pow((s1 - s2) % q, -1, q)) % q
    # Atacante recupera X = (s1 * K_rec - z1) * r^(-1) mod q
    X_rec = ((s1 * K_rec - 30) * pow(r1, -1, q)) % q
    check("Ej 6.2 K recuperado == 12", K_rec, 12)
    check("Ej 6.2 Clave privada X recuperada == 25", X_rec, 25)


def test_ej03_base64_y_x509():
    """Ejercicio 6.3: Expansión de tamaño DER -> Base64/PEM y número de líneas de 64 caracteres."""
    # Certificado DER de 960 bytes -> 960 * 8 = 7680 bits -> 7680 / 6 = 1280 caracteres Base64 -> 1280/64 = 20 líneas
    der_bytes = 960
    b64_chars = 4 * math.ceil(der_bytes / 3)
    lineas_64 = math.ceil(b64_chars / 64)
    check("Ej 6.3 DER 960 B -> 1280 chars Base64, 20 líneas", (b64_chars, lineas_64), (1280, 20))
    # Certificado DER de 961 bytes (no múltiplo de 3) -> 1284 chars (con '==' al final), 21 líneas
    der2 = 961
    b64_2 = 4 * math.ceil(der2 / 3)
    check("Ej 6.3 DER 961 B -> 1284 chars (sufijo ==), 21 líneas", (b64_2, math.ceil(b64_2 / 64)), (1284, 21))


def test_ej04_rsassa_pkcs1_vs_pss_longitudes():
    """Ejercicio 6.4: Dimensionamiento de RSASSA-PSS y MGF1 para RSA-2048 con SHA-256."""
    mod_bits = 2048
    em_len = math.ceil((mod_bits - 1) / 8)  # ceil(2047/8) = 256 bytes
    h_len = 32  # SHA-256
    s_len = 32  # salt = hLen
    check("Ej 6.4 emLen = 256 bytes", em_len, 256)
    check("Ej 6.4 condición emLen >= hLen+sLen+2 (256 >= 66)", em_len >= h_len + s_len + 2, True)
    # En EM = maskedDB || H (hLen) || 0xBC (1 byte) -> len(maskedDB) = emLen - hLen - 1 = 223 bytes
    mask_len = em_len - h_len - 1
    # MGF1: k = ceil(maskLen / hLen) - 1 -> iteraciones C = 0..k (k+1 llamadas a Hash)
    k_mgf = math.ceil(mask_len / h_len) - 1
    llamadas_hash = k_mgf + 1
    # len(DB) = mask_len = 223; DB = padding2 (ceros + 0x01) || salt (32 B) -> ceros en padding2 = 223 - 32 - 1 = 190 bytes
    ceros_pad2 = mask_len - s_len - 1
    check("Ej 6.4 maskLen=223 B, k_mgf=6 (7 llamadas a SHA-256)", (mask_len, k_mgf, llamadas_hash), (223, 6, 7))
    check("Ej 6.4 ceros en padding2 = 190 bytes", ceros_pad2, 190)


def test_ej05_rsassa_pkcs1_padding_ff():
    """Ejercicio 6.5: Longitud del relleno 0xFF en RSASSA-PKCS1-v1.5 para RSA-2048 y DigestInfo SHA-256 (51 bytes)."""
    # EM = 0x00 || 0x01 || PS (0xFF...) || 0x00 || T (DigestInfo ASN.1 para SHA-256 = 19 B prefijo + 32 B hash = 51 B)
    k_bytes = 256
    t_len = 51
    ps_len = k_bytes - t_len - 3
    check("Ej 6.5 RSASSA-PKCS1 len(PS de 0xFF) = 202 bytes", ps_len, 202)
    check("Ej 6.5 suma total EM = 3 + 202 + 51 = 256 bytes", 3 + ps_len + t_len, 256)


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    print(f"\nResultado final: {OK} comprobaciones OK, {FAIL} fallos.")
    raise SystemExit(1 if FAIL else 0)
