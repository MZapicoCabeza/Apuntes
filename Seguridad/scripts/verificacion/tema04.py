#!/usr/bin/env python3
"""Verificación matemática independiente del Capítulo 4 (Criptografía Asimétrica y RSA).

Ejecutar:
    .venv/bin/python Seguridad/scripts/verificacion/tema04.py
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


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def test_ejemplos_diapositivas():
    """Verifica todos los cálculos de las diapositivas de Tema2-2.pdf."""
    # Diapos 6-8: p=13, q=7, n=91, phi=72, e=5, d=29
    p, q = 13, 7
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 5
    d = pow(e, -1, phi)
    check("Diapo 6 n=91, phi=72, d=29", (n, phi, d), (91, 72, 29))
    sereno = [20, 5, 19, 5, 14, 16]
    cif = [pow(m, e, n) for m in sereno]
    dec = [pow(c, d, n) for c in cif]
    check("Diapo 7 SERENO cifrado", cif, [76, 31, 80, 31, 14, 74])
    check("Diapo 8 SERENO descifrado", dec, sereno)

    # Diapo 12: primos seguros R=1019, R'=3863
    p_seg, q_seg = 2 * 1019 + 1, 2 * 3863 + 1
    check("Diapo 12 primos seguros (2039, 7727)", (is_prime(p_seg), is_prime(q_seg), p_seg, q_seg), (True, True, 2039, 7727))
    check("Diapo 12 n y mcd(p-1,q-1)=2", (p_seg * q_seg, math.gcd(p_seg - 1, q_seg - 1)), (15755353, 2))

    # Diapo 13: F4 = 2^(2^4)+1 = 65537
    check("Diapo 13 F4 = 65537", 2 ** (2**4) + 1, 65537)

    # Diapo 19: Intercambio de claves nB=65669, eB=35, dB=53771, K=0xDA9F=55967 (errata en diapo: dice 55.969)
    check("Diapo 19 0xDA9F = 55967 (errata en diapo: escribe 55.969)", int("DA9F", 16), 55967)
    check("Diapo 19 C=55967^35 mod 65669 = 45213", pow(55967, 35, 65669), 45213)
    check("Diapo 19 K=45213^53771 mod 65669 = 55967", pow(45213, 53771, 65669), 55967)


def test_ej01_generacion_y_cifrado_rsa():
    """Ejercicio 4.1: Generación completa de claves RSA con p=17, q=11, e=7 y cifrado de M=88."""
    p, q, e = 17, 11, 7
    n = p * q
    phi = (p - 1) * (q - 1)
    check("Ej 4.1 n y phi(n)", (n, phi), (187, 160))
    check("Ej 4.1 gcd(7, 160) == 1", math.gcd(e, phi), 1)
    d = pow(e, -1, phi)
    check("Ej 4.1 d = 23 (23*7 = 161 ≡ 1 mod 160)", d, 23)
    C = pow(88, e, n)
    M = pow(C, d, n)
    check("Ej 4.1 C = 88^7 mod 187 = 11", C, 11)
    check("Ej 4.1 M = 11^23 mod 187 = 88", M, 88)


def test_ej02_parametros_primos_seguros_y_wiener():
    """Ejercicio 4.2: Primos seguros, validación de e y comprobación de cota de Wiener."""
    # Primos seguros: R=59 -> p=119 (NO primo! 7*17), R=83 -> p=167 (SÍ primo), R'=179 -> q=359 (SÍ primo)
    check("Ej 4.2 R=59 -> 2R+1=119 compuesto", is_prime(2 * 59 + 1), False)
    p, q = 2 * 83 + 1, 2 * 179 + 1
    check("Ej 4.2 p=167, q=359 primos seguros", (is_prime(p), is_prime(q), p, q), (True, True, 167, 359))
    n = p * q
    check("Ej 4.2 n=59953, gcd(p-1,q-1)=2", (n, math.gcd(p - 1, q - 1)), (59953, 2))

    # Cota de Wiener: q < p < 2q y d < n^(1/4) / 3
    # Ejemplo con n = 90581 (p=379, q=239: 239 < 379 < 478), phi = 378*238 = 89964, d = 5 -> e = 17993
    pw, qw = 379, 239
    nw = pw * qw
    phiw = (pw - 1) * (qw - 1)
    dw = 5
    ew = pow(dw, -1, phiw)
    cota_wiener = (nw ** 0.25) / 3.0
    check("Ej 4.2 Wiener n=90581, e=17993", (nw, ew), (90581, 17993))
    check("Ej 4.2 Wiener d=5 < n^(1/4)/3 (~5.78)", dw < cota_wiener and (5.7 < cota_wiener < 5.85), True)


def test_ej03_longitudes_pkcs1_y_oaep():
    """Ejercicio 4.3: Capacidad máxima y longitud de PS en PKCS#1 v1.5 y OAEP (SHA-256) para RSA-2048."""
    k_bytes = 2048 // 8  # 256 bytes
    # PKCS#1 v1.5: EM = 00 || 02 || PS || 00 || M -> len(PS) = k - len(M) - 3; con PS >= 8 -> max M = k - 11
    # Para una clave AES-256 (32 bytes):
    ps_pkcs = k_bytes - 32 - 3
    max_m_pkcs = k_bytes - 11
    check("Ej 4.3 RSA-2048 k=256 B", k_bytes, 256)
    check("Ej 4.3 PKCS#1 v1.5 len(PS) para AES-256 (32 B)", ps_pkcs, 221)
    check("Ej 4.3 PKCS#1 v1.5 max len(M) (con PS>=8)", max_m_pkcs, 245)

    # OAEP con SHA-256 (hLen = 32 bytes): EM = 00 || maskedSeed (hLen) || maskedDB (k - hLen - 1)
    # DB = lHash (hLen) || PS (ceros) || 01 || M -> len(PS) = k - 2*hLen - 2 - len(M), max len(M) = k - 2*hLen - 2
    hlen = 32
    max_m_oaep = k_bytes - 2 * hlen - 2
    ps_oaep_aes256 = k_bytes - 2 * hlen - 2 - 32
    check("Ej 4.3 OAEP(SHA-256) max len(M)", max_m_oaep, 190)
    check("Ej 4.3 OAEP(SHA-256) len(PS) para AES-256 (32 B)", ps_oaep_aes256, 158)


def test_ej04_ataque_factorizacion_y_hibrido():
    """Ejercicio 4.4: Ataque estándar rompiendo clave pública pequeña (n=3233, e=17) y sobre híbrido."""
    # Factorizar n=3233 -> 61 * 53
    n, e = 3233, 17
    p, q = 61, 53
    check("Ej 4.4 61 * 53 == 3233", p * q, n)
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    check("Ej 4.4 phi=3120, d=2753", (phi, d), (3120, 2753))
    # Si interceptamos C = 2790 (cifrado de una clave simétrica K), recuperamos K:
    K_rec = pow(2790, d, n)
    check("Ej 4.4 clave K recuperada = 65", K_rec, 65)
    check("Ej 4.4 comprobación directa 65^17 mod 3233 = 2790", pow(65, e, n), 2790)


def test_ej05_firma_digital_rsa():
    """Ejercicio 4.5: Firma digital RSA (operación inversa) y detección de alteración del mensaje."""
    # Claves de Alicia: p=23, q=19 -> n=437, phi=396, e=5, d=317
    p, q, e = 23, 19, 5
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    check("Ej 4.5 Claves Alicia (n=437, phi=396, d=317)", (n, phi, d), (437, 396, 317))
    # Resumen del contrato h(M) = 120 -> Firma S = h(M)^d mod n
    h_m = 120
    S = pow(h_m, d, n)
    check("Ej 4.5 Firma S = 120^317 mod 437 = 264", S, 264)
    # Verificación legítima de Benito: S^e mod n == h(M)
    check("Ej 4.5 Verificación S^5 mod 437 == 120", pow(S, e, n), h_m)
    # Si un atacante altera el contrato y el hash del mensaje modificado es h'(M') = 121 != 120 -> firma rechazada


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    print(f"\nResultado final: {OK} comprobaciones OK, {FAIL} fallos.")
    raise SystemExit(1 if FAIL else 0)
