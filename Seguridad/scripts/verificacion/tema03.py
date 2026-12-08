#!/usr/bin/env python3
"""Verificación matemática y criptográfica independiente del Capítulo 3 (Simétrica, Modos y AES).

Ejecutar:
    .venv/bin/python Seguridad/scripts/verificacion/tema03.py
"""
from __future__ import annotations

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


# --- Aritmética exacta en GF(2^8) con polinomio irreducible AES: x^8+x^4+x^3+x+1 (0x11B) ---
def gf_mul(a: int, b: int) -> int:
    res = 0
    for _ in range(8):
        if b & 1:
            res ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return res


def gf_inv(a: int) -> int:
    if a == 0:
        return 0
    for x in range(1, 256):
        if gf_mul(a, x) == 1:
            return x
    raise ValueError(a)


def aes_sbox_byte(b: int) -> int:
    inv = gf_inv(b)
    # Transformación afín FIPS-197 sobre GF(2)
    res = 0
    for i in range(8):
        bit = (
            ((inv >> i) & 1)
            ^ ((inv >> ((i + 4) % 8)) & 1)
            ^ ((inv >> ((i + 5) % 8)) & 1)
            ^ ((inv >> ((i + 6) % 8)) & 1)
            ^ ((inv >> ((i + 7) % 8)) & 1)
            ^ ((0x63 >> i) & 1)
        )
        res |= bit << i
    return res


SBOX = [aes_sbox_byte(i) for i in range(256)]


def mix_single_column(col: list[int]) -> list[int]:
    a0, a1, a2, a3 = col
    return [
        gf_mul(2, a0) ^ gf_mul(3, a1) ^ a2 ^ a3,
        a0 ^ gf_mul(2, a1) ^ gf_mul(3, a2) ^ a3,
        a0 ^ a1 ^ gf_mul(2, a2) ^ gf_mul(3, a3),
        gf_mul(3, a0) ^ a1 ^ a2 ^ gf_mul(2, a3),
    ]


def bytes_to_state(data: bytes) -> list[list[int]]:
    """Matriz 4x4 por columnas: state[row][col] = data[4*col + row]."""
    assert len(data) == 16
    return [[data[4 * c + r] for c in range(4)] for r in range(4)]


def shift_rows(st: list[list[int]]) -> list[list[int]]:
    return [st[r][r:] + st[r][:r] for r in range(4)]


def sub_bytes(st: list[list[int]]) -> list[list[int]]:
    return [[SBOX[b] for b in row] for row in st]


def add_round_key(st: list[list[int]], rk: list[list[int]]) -> list[list[int]]:
    return [[st[r][c] ^ rk[r][c] for c in range(4)] for r in range(4)]


def mix_columns(st: list[list[int]]) -> list[list[int]]:
    cols = [mix_single_column([st[r][c] for r in range(4)]) for c in range(4)]
    return [[cols[c][r] for c in range(4)] for r in range(4)]


def expand_first_round_key(key16: bytes, rcon1: int = 0x01) -> list[list[int]]:
    k0 = bytes_to_state(key16)
    # Col 3 rotada 1 byte hacia arriba
    w3 = [k0[r][3] for r in range(4)]
    rot = w3[1:] + w3[:1]
    sub = [SBOX[b] for b in rot]
    rcon_col = [rcon1, 0x00, 0x00, 0x00]
    c0 = [sub[r] ^ rcon_col[r] ^ k0[r][0] for r in range(4)]
    c1 = [c0[r] ^ k0[r][1] for r in range(4)]
    c2 = [c1[r] ^ k0[r][2] for r in range(4)]
    c3 = [c2[r] ^ k0[r][3] for r in range(4)]
    cols = [c0, c1, c2, c3]
    return [[cols[c][r] for c in range(4)] for r in range(4)]


def hex_col(col: list[int]) -> list[str]:
    return [f"{b:02X}" for b in col]


# =====================================================================
# TESTS DEL CAPÍTULO 3
# =====================================================================
def test_ejemplo_diapositivas_aes():
    """Verifica el ejemplo oficial de Tema2-1.pdf (diapositivas 17-32): 'ATTACK AT DAWN!\\x01' y 'SOME 128 BIT KEY'."""
    pt = b"ATTACK AT DAWN!\x01"
    key = b"SOME 128 BIT KEY"
    st0 = add_round_key(bytes_to_state(pt), bytes_to_state(key))
    check("Ejemplo diapos AddRoundKey[0][0] (A^S)", f"{st0[0][0]:02X}", "12")
    check("Ejemplo diapos S-Box(58)", f"{SBOX[0x58]:02X}", "6A")
    check("Ejemplo diapos S-Box(5A)", f"{SBOX[0x5A]:02X}", "BE")

    st_sub = sub_bytes(st0)
    st_sh = shift_rows(st_sub)
    st_mix = mix_columns(st_sh)
    check("Ejemplo diapos MixColumns col 0", hex_col([st_mix[r][0] for r in range(4)]), ["41", "6E", "18", "99"])

    k1 = expand_first_round_key(key, 0x01)
    check("Ejemplo diapos Exp#1 col 0", hex_col([k1[r][0] for r in range(4)]), ["E1", "21", "86", "F2"])
    st_r1 = add_round_key(st_mix, k1)
    check("Ejemplo diapos tras Ronda 1 col 0", hex_col([st_r1[r][0] for r in range(4)]), ["A0", "4F", "9E", "6B"])


def test_ej01_claves_simetricas():
    """Ejercicio 3.1: Escalabilidad cuadrática de claves n(n-1)/2 y crecimiento al añadir usuarios."""
    def n_claves(n: int) -> int:
        return n * (n - 1) // 2

    check("Ej 3.1 n=10 usuarios", n_claves(10), 45)
    check("Ej 3.1 n=100 usuarios", n_claves(100), 4950)
    check("Ej 3.1 n=500 usuarios", n_claves(500), 124750)
    # Al pasar de 100 a 101 usuarios se añaden exactamente 100 nuevas claves (una con cada usuario previo)
    check("Ej 3.1 incremento 100->101", n_claves(101) - n_claves(100), 100)


def test_ej02_sustitucion_transposicion_flujo():
    """Ejercicio 3.2: Sustitución César (+3), transposición por bloques de 3 y cifrador de flujo XOR."""
    # Sustitución +2 sobre 'seguridad' en alfabeto inglés de 26 letras (a..z)
    alf = "abcdefghijklmnopqrstuvwxyz"
    msg = "seguridad"
    sust = "".join(alf[(alf.index(ch) + 2) % 26] for ch in msg)
    check("Ej 3.2 Sustitución (+2) de 'seguridad'", sust, "ugiwtkfcf")
    # Transposición por bloques de 3: (1,2,3) -> (3,1,2)
    trans = "".join(sust[i + 2] + sust[i] + sust[i + 1] for i in range(0, len(sust), 3))
    check("Ej 3.2 Transposición bloques de 3", trans, "iugkwtffc")
    # Cifrador de flujo síncrono: P = 10110110, KS = 01101011 -> C = P ^ KS
    P = 0b10110110
    KS = 0b01101011
    C = P ^ KS
    check("Ej 3.2 Flujo XOR C", f"{C:08b}", "11011101")
    # Si se invierte el bit 3 (máscara 00001000) en transmisión: C' = C ^ 0x08 -> P' = C' ^ KS solo cambia 1 bit
    C_err = C ^ 0b00001000
    P_dec = C_err ^ KS
    check("Ej 3.2 Flujo síncrono error 1 bit -> bits dañados", bin(P ^ P_dec).count("1"), 1)


def test_ej03_aes_gf28_mixcolumns():
    """Ejercicio 3.3: Multiplicación exacta en GF(2^8) y una columna completa de MixColumns."""
    # Columna de entrada: [0xD4, 0xBF, 0x5D, 0x30] (vector de prueba clásico FIPS-197!)
    col = [0xD4, 0xBF, 0x5D, 0x30]
    check("Ej 3.3 02 * D4 en GF(2^8)", f"{gf_mul(2, 0xD4):02X}", "B3")
    check("Ej 3.3 03 * BF en GF(2^8)", f"{gf_mul(3, 0xBF):02X}", "DA")
    out = mix_single_column(col)
    check("Ej 3.3 MixColumns([D4,BF,5D,30])", hex_col(out), ["04", "66", "81", "E5"])


def test_ej04_aes_ronda_completa():
    """Ejercicio 3.4: Traza de AddRoundKey, ByteSub y ShiftRows sobre un bloque propio."""
    # Estado inicial de entrada (tras AddRoundKey): primera fila [00, 11, 22, 33], etc.
    pt = bytes.fromhex("00102030011121310212223203132333")  # por columnas: fila r tiene r0,r1,r2,r3
    rk = bytes.fromhex("10101010202020203030303040404040")
    st0 = add_round_key(bytes_to_state(pt), bytes_to_state(rk))
    check("Ej 3.4 AddRoundKey fila 0", hex_col(st0[0]), ["10", "21", "32", "43"])
    check("Ej 3.4 AddRoundKey fila 1", hex_col(st0[1]), ["00", "31", "22", "53"])
    st_sub = sub_bytes(st0)
    check("Ej 3.4 ByteSub fila 0", hex_col(st_sub[0]), ["CA", "FD", "23", "1A"])
    check("Ej 3.4 ByteSub fila 1", hex_col(st_sub[1]), ["63", "C7", "93", "ED"])
    st_sh = shift_rows(st_sub)
    check("Ej 3.4 ShiftRows fila 0 (0 bytes)", hex_col(st_sh[0]), ["CA", "FD", "23", "1A"])
    check("Ej 3.4 ShiftRows fila 1 (1 byte izq)", hex_col(st_sh[1]), ["C7", "93", "ED", "63"])


def test_ej05_expansion_clave_y_rondas():
    """Ejercicio 3.5: Expansión de la 1ª columna de K1 para una clave propia de 128 bits."""
    # Clave K0 de 16 bytes: 4 columnas -> col 0 = [2B,7E,15,16], ..., col 3 = [09,CF,4F,3C] (FIPS-197 oficial)
    key = bytes.fromhex("2B7E151628AED2A6ABF7158809CF4F3C")
    k1 = expand_first_round_key(key, 0x01)
    # w3 = [09,CF,4F,3C] -> RotWord = [CF,4F,3C,09] -> SubWord = [8A,84,EB,01] -> ^Rcon(01,00,00,00)=[8B,84,EB,01] -> ^w0=[A0,FA,FE,17]
    check("Ej 3.5 SubWord(RotWord(w3))", hex_col([SBOX[b] for b in [0xCF, 0x4F, 0x3C, 0x09]]), ["8A", "84", "EB", "01"])
    check("Ej 3.5 K1 col 0", hex_col([k1[r][0] for r in range(4)]), ["A0", "FA", "FE", "17"])
    check("Ej 3.5 K1 col 1", hex_col([k1[r][1] for r in range(4)]), ["88", "54", "2C", "B1"])
    check("Ej 3.5 K1 col 2", hex_col([k1[r][2] for r in range(4)]), ["23", "A3", "39", "39"])
    check("Ej 3.5 K1 col 3", hex_col([k1[r][3] for r in range(4)]), ["2A", "6C", "76", "05"])


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    print(f"\nResultado final: {OK} comprobaciones OK, {FAIL} fallos.")
    raise SystemExit(1 if FAIL else 0)
