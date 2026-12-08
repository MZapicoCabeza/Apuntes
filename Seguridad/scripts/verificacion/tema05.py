#!/usr/bin/env python3
"""Verificación matemática y criptográfica independiente del Capítulo 5 (Funciones Hash, MD y SHA).

Ejecutar:
    .venv/bin/python Seguridad/scripts/verificacion/tema05.py
"""
from __future__ import annotations

import hashlib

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


def padding_sha1(L_bits: int) -> tuple[int, int]:
    """Devuelve (K_ceros, num_bloques_512) para L + 1 + K ≡ 448 (mod 512)."""
    K = (448 - (L_bits + 1)) % 512
    total = L_bits + 1 + K + 64
    assert total % 512 == 0
    return K, total // 512


def padding_sha512(L_bits: int) -> tuple[int, int]:
    """Devuelve (K_ceros, num_bloques_1024) para L + 1 + K ≡ 896 (mod 1024)."""
    K = (896 - (L_bits + 1)) % 1024
    total = L_bits + 1 + K + 128
    assert total % 1024 == 0
    return K, total // 1024


def rol32(x: int, n: int) -> int:
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


def test_ejemplos_diapositivas_padding():
    """Diapositivas 9 y 14: M='abc' (L=24 bits) en SHA-1 y SHA-512."""
    check("Diapo 9 SHA-1 'abc' (L=24)", padding_sha1(24), (423, 1))
    check("Diapo 14 SHA-512 'abc' (L=24)", padding_sha512(24), (871, 1))


def test_ej01_padding_sha1_y_sha512_casos_limite():
    """Ejercicio 5.1: Padding de mensajes de 100 bytes (800 bits) y caso límite exacto L=448 (SHA-1) / L=896 (SHA-512)."""
    # M1: 100 bytes = 800 bits
    check("Ej 5.1 SHA-1 L=800 bits -> K=159, 2 bloques", padding_sha1(800), (159, 2))
    check("Ej 5.1 SHA-512 L=800 bits -> K=95, 1 bloque", padding_sha512(800), (95, 1))
    # Caso límite trampa: L=448 bits en SHA-1 (NO cabe el bit '1' + longitud en el 1er bloque -> K=511, 2 bloques!)
    check("Ej 5.1 SHA-1 caso límite L=448 -> K=511, 2 bloques", padding_sha1(448), (511, 2))
    # Caso límite trampa: L=896 bits en SHA-512 -> K=1023, 2 bloques!
    check("Ej 5.1 SHA-512 caso límite L=896 -> K=1023, 2 bloques", padding_sha512(896), (1023, 2))


def test_ej02_funciones_ronda_y_expansion_sha1():
    """Ejercicio 5.2: Evaluación de Ch, Parity, Maj sobre H0 de SHA-1 y cálculo de W_16."""
    B = 0xEFCDAB89
    C = 0x98BADCFE
    D = 0x10325476
    ch = ((B & C) ^ ((~B & 0xFFFFFFFF) & D)) & 0xFFFFFFFF
    parity = (B ^ C ^ D) & 0xFFFFFFFF
    maj = ((B & C) ^ (B & D) ^ (C & D)) & 0xFFFFFFFF
    check("Ej 5.2 Ch(B,C,D)", f"{ch:08X}", "98BADCFE")
    check("Ej 5.2 Parity(B,C,D)", f"{parity:08X}", "67452301")
    check("Ej 5.2 Maj(B,C,D)", f"{maj:08X}", "98BADCFE")

    # Expansión W_16 = ROL1(W_13 ^ W_8 ^ W_2 ^ W_0) para M='abc' en SHA-1:
    # W_0 = 'abc\x80' = 0x61626380; W_1..W_14 = 0; W_15 = 24 = 0x00000018
    W0, W2, W8, W13 = 0x61626380, 0, 0, 0
    W16 = rol32(W13 ^ W8 ^ W2 ^ W0, 1)
    check("Ej 5.2 SHA-1 W_16 para 'abc'", f"{W16:08X}", "C2C4C700")


def test_ej03_avalancha_y_cumpleanos():
    """Ejercicio 5.3: Efecto avalancha real (1 bit cambiado) en SHA-256 y cotas de colisión (cumpleaños)."""
    h1 = hashlib.sha256(b"Transferencia: 1000 EUR").digest()
    h2 = hashlib.sha256(b"Transferencia: 1001 EUR").digest()  # '0'=0x30 vs '1'=0x31 -> difiere en exactamente 1 bit!
    diff_in = sum(bin(a ^ b).count("1") for a, b in zip(b"Transferencia: 1000 EUR", b"Transferencia: 1001 EUR"))
    diff_out = sum(bin(a ^ b).count("1") for a, b in zip(h1, h2))
    check("Ej 5.3 bits cambiados en entrada", diff_in, 1)
    check("Ej 5.3 bits cambiados en SHA-256 (de 256, ~50%)", diff_out, 134)
    # Cotas de complejidad de colisión fuerte (paradoja del cumpleaños ~ 2^(n/2)):
    # MD5 (128 b) -> 2^64; SHA-1 (160 b) -> 2^80; SHA-256 -> 2^128; SHA-512 -> 2^256
    check("Ej 5.3 exponentes cumpleaños (MD5, SHA-1, SHA-256, SHA-512)", (128 // 2, 160 // 2, 256 // 2, 512 // 2), (64, 80, 128, 256))


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    print(f"\nResultado final: {OK} comprobaciones OK, {FAIL} fallos.")
    raise SystemExit(1 if FAIL else 0)
