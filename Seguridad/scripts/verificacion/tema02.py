#!/usr/bin/env python3
"""Verificación matemática independiente del Capítulo 2 de Seguridad (Análisis de Riesgos).

Ejecutar:
    .venv/bin/python Seguridad/scripts/verificacion/tema02.py
"""
from __future__ import annotations

import math
from fractions import Fraction

OK = 0
FAIL = 0


def check(nombre: str, obtenido, esperado, tol: float = 1e-9) -> None:
    global OK, FAIL
    if isinstance(obtenido, (tuple, list)):
        iguales = len(obtenido) == len(esperado) and all(abs(float(a) - float(b)) <= tol for a, b in zip(obtenido, esperado))
    else:
        iguales = abs(float(obtenido) - float(esperado)) <= tol
    if iguales:
        OK += 1
        print(f"[OK ] {nombre}: {obtenido}")
    else:
        FAIL += 1
        print(f"[ERR] {nombre}: obtenido={obtenido} != esperado={esperado}")


def impacto_cia(V: tuple[float, float, float], D: tuple[float, float, float], RI: tuple[float, float, float]):
    return tuple(v * d * (1.0 - ri) for v, d, ri in zip(V, D, RI))


def riesgo_cia(imp: tuple[float, float, float], F: float, RF: float):
    return tuple(i * F * (1.0 - RF) for i in imp)


def test_ejemplo_diapositiva23():
    """Ejemplo 2.1 (Diapositivas 23-24): Servidor bajo robo hacker (A1) y fallo HW disco (A2)."""
    V = (1000, 10000, 5000)
    imp_a1 = impacto_cia(V, (1.0, 0.0, 0.0), (0.0, 0.0, 0.0))
    rie_a1 = riesgo_cia(imp_a1, F=4, RF=0.9)
    check("Ejemplo 2.1 A1 Impacto", imp_a1, (1000, 0, 0))
    check("Ejemplo 2.1 A1 Riesgo", rie_a1, (400, 0, 0))

    imp_a2 = impacto_cia(V, (0.0, 1.0, 1.0), (0.0, 0.8, 0.9))
    rie_a2 = riesgo_cia(imp_a2, F=2, RF=0.0)
    check("Ejemplo 2.1 A2 Impacto", imp_a2, (0, 2000, 500))
    check("Ejemplo 2.1 A2 Riesgo", rie_a2, (0, 4000, 1000))

    suma = tuple(a + b for a, b in zip(rie_a1, rie_a2))
    maxi = tuple(max(a, b) for a, b in zip(rie_a1, rie_a2))
    check("Ejemplo 2.1 Agregación Suma", suma, (400, 4000, 1000))
    check("Ejemplo 2.1 Agregación Máximo", maxi, (400, 4000, 1000))


def test_ej01_hoja_servidor():
    """Ejercicio 2.1 (Hoja Tema1-Problema.pdf ampliada con Riesgo Inherente vs Actual)."""
    V = (2000, 10000, 6000)
    D = (0.8, 1.0, 0.7)
    F = 6
    # Sin controles (Inherente)
    imp_inh = impacto_cia(V, D, (0.0, 0.0, 0.0))
    rie_inh = riesgo_cia(imp_inh, F, RF=0.0)
    check("Ej 2.1 Impacto inherente", imp_inh, (1600, 10000, 4200))
    check("Ej 2.1 Riesgo inherente", rie_inh, (9600, 60000, 25200))

    # Con C1 (RF=0.9) y C2 (RI=(0, 0.8, 0.9))
    imp_act = impacto_cia(V, D, (0.0, 0.8, 0.9))
    rie_act = riesgo_cia(imp_act, F, RF=0.9)
    check("Ej 2.1 Impacto actual", imp_act, (1600, 2000, 420))
    check("Ej 2.1 Riesgo actual", rie_act, (960, 1200, 252))
    check("Ej 2.1 Reducción total anual", sum(rie_inh) - sum(rie_act), 94800 - 2412)


def test_ej02_escalas_frecuencia():
    """Ejercicio 2.2: Uso de las tablas cualitativas de frecuencias (Naturales 4 niv vs Intencionadas 5 niv)."""
    V = (5000, 20000, 15000)
    # Amenaza 1: Inundación natural de probabilidad Media (1 cada 5 años -> F = 0.2/año)
    # D = (0, 0.5, 1.0), Backup remoto RI = (0, 0.9, 0.6), RF = 0
    imp1 = impacto_cia(V, (0.0, 0.5, 1.0), (0.0, 0.9, 0.6))
    rie1 = riesgo_cia(imp1, F=1 / 5, RF=0.0)
    check("Ej 2.2 Inundación Impacto", imp1, (0, 1000, 6000))
    check("Ej 2.2 Inundación Riesgo", rie1, (0, 200, 1200))

    # Amenaza 2: Intento de intrusión Frecuente (F: 1 cada mes -> F = 12/año)
    # D = (1.0, 0.4, 0.2), Firewall+IAM RF = 0.75, RI = (0, 0, 0)
    imp2 = impacto_cia(V, (1.0, 0.4, 0.2), (0.0, 0.0, 0.0))
    rie2 = riesgo_cia(imp2, F=12, RF=0.75)
    check("Ej 2.2 Intrusión Impacto", imp2, (5000, 8000, 3000))
    check("Ej 2.2 Intrusión Riesgo", rie2, (15000, 24000, 9000))

    # Agregación Opción 1 (Suma) vs Opción 2 (Máximo)
    suma = tuple(a + b for a, b in zip(rie1, rie2))
    maxi = tuple(max(a, b) for a, b in zip(rie1, rie2))
    check("Ej 2.2 Total Suma", suma, (15000, 24200, 10200))
    check("Ej 2.2 Total Máximo", maxi, (15000, 24000, 9000))


def test_ej03_rentabilidad_salvaguardas():
    """Ejercicio 2.3: Selección racional Fase 8 entre dos salvaguardas bajo umbral de riesgo residual."""
    V = (30000, 40000, 10000)
    D = (0.5, 0.8, 1.0)
    F = 5  # ataques/año
    # Controles actuales: RF_act = 0.6, RI_act = (0, 0.5, 0.5)
    imp_act = impacto_cia(V, D, (0.0, 0.5, 0.5))
    rie_act = riesgo_cia(imp_act, F, RF=0.6)
    check("Ej 2.3 Impacto actual", imp_act, (15000, 16000, 5000))
    check("Ej 2.3 Riesgo actual", rie_act, (30000, 32000, 10000))
    # Umbral objetivo: ninguna dimensión puede superar 10000 €/año.
    # Propuesta S_A (MFA + EDR preventivo): sustituye/eleva RF a 0.90, coste anual 12000 €
    rie_sa = riesgo_cia(imp_act, F, RF=0.90)
    ahorro_sa = sum(rie_act) - sum(rie_sa)
    beneficio_neto_sa = ahorro_sa - 12000
    check("Ej 2.3 Riesgo con S_A", rie_sa, (7500, 8000, 2500))
    check("Ej 2.3 Ahorro bruto S_A", ahorro_sa, 72000 - 18000)
    check("Ej 2.3 Beneficio neto S_A", beneficio_neto_sa, 42000)

    # Propuesta S_B (Clúster replicado pasivo): eleva RI a (0, 0.9, 0.9), mantiene RF=0.6, coste anual 9000 €
    imp_sb = impacto_cia(V, D, (0.0, 0.9, 0.9))
    rie_sb = riesgo_cia(imp_sb, F, RF=0.6)
    check("Ej 2.3 Riesgo con S_B (falla en C=30000 > 10000)", rie_sb, (30000, 6400, 2000))


def test_ej04_controles_en_serie():
    """Ejercicio 2.4: Composición de dos controles preventivos independientes en defensa en profundidad."""
    V = (25000, 50000, 20000)
    D = (1.0, 0.6, 0.5)
    F = 10
    # Control perimetral RF1 = 0.80 y control interno IAM RF2 = 0.75 independientes
    # Factor penetración = (1 - 0.80)*(1 - 0.75) = 0.20 * 0.25 = 0.05 -> RF_eq = 0.95
    rf_eq = 1.0 - (1.0 - 0.80) * (1.0 - 0.75)
    check("Ej 2.4 RF equivalente", rf_eq, 0.95)
    imp = impacto_cia(V, D, (0.2, 0.7, 0.8))  # Cifrado parcial RI_C=0.2 + Backup RI_I=0.7, RI_A=0.8
    rie = riesgo_cia(imp, F, rf_eq)
    check("Ej 2.4 Impacto", imp, (20000, 9000, 2000))
    check("Ej 2.4 Riesgo residual", rie, (10000, 4500, 1000))


def test_ej05_grafo_dependencias():
    """Ejercicio 2.5: Propagación de valor e impacto en grafo Red -> Servidor -> BD -> Servicio Web."""
    # Valor propio intrínseco (reposición HW/SW) vs valor acumulado por dependencia total (100%) en Disponibilidad (A)
    v_propio = {"Red": 1500, "Servidor": 4500, "BD": 8000, "Servicio": 86000}
    # Cadena lineal Red -> Servidor -> BD -> Servicio: si cae Red, cae todo lo que depende de ella
    v_acum_red = sum(v_propio.values())
    v_acum_srv = v_propio["Servidor"] + v_propio["BD"] + v_propio["Servicio"]
    check("Ej 2.5 Valor acumulado en Servidor (A)", v_acum_srv, 98500)
    check("Ej 2.5 Valor acumulado en Red (A)", v_acum_red, 100000)

    # Si un corte en el switch de Red ocurre F=2/año con D_A=1.0, sin redundancia (RF=0, RI=0):
    riesgo_ingenuo = v_propio["Red"] * 1.0 * 2
    riesgo_real = v_acum_red * 1.0 * 2
    check("Ej 2.5 Riesgo ingenuo aislado", riesgo_ingenuo, 3000)
    check("Ej 2.5 Riesgo real en cascada", riesgo_real, 200000)
    # Con doble switch redundante (coste 3000 €/año) que aporta RI_A = 0.95 y RF = 0.80:
    riesgo_mitigado = v_acum_red * 1.0 * (1 - 0.95) * 2 * (1 - 0.80)
    check("Ej 2.5 Riesgo mitigado con redundancia", riesgo_mitigado, 2000)


def test_ej06_iteracion_umbral_y_mss():
    """Ejercicio 2.6: Iteración Fase 8 para bajar del objetivo de riesgo y comparación in-house vs MSS."""
    # Riesgo actual en dimensión C sobre repositorio I+D: V_C = 120000, D_C = 1.0, RI_C = 0 (sin cifrar)
    # Amenaza MF (Muy Frecuente = 54/año en escala curso), firewall actual RF1 = 0.90 -> F_ef = 5.4/año
    v_c = 120000
    f = 54
    riesgo_actual = v_c * 1.0 * f * (1 - 0.90)
    check("Ej 2.6 Riesgo actual (MF=54)", riesgo_actual, 648000)

    # Objetivo máximo asumible por dirección: 5000 €/año.
    # Iteración 1: Contratar SOC/MSS 24x7 que añade filtro activo RF2 = 0.90 en serie -> (1-RF)=(0.1*0.1)=0.01
    riesgo_iter1 = v_c * 1.0 * f * 0.01
    check("Ej 2.6 Riesgo tras Iteración 1 (>5000, requiere iterar)", riesgo_iter1, 64800)

    # Iteración 2: Añadir además cifrado fuerte de ficheros con gestión HSM que reduce exposición efectiva RI_C = 0.95
    riesgo_iter2 = v_c * 1.0 * (1 - 0.95) * f * 0.01
    check("Ej 2.6 Riesgo tras Iteración 2 (<=5000, cumple objetivo)", riesgo_iter2, 3240)

    # Comparación de TCO a 3 años: SOC propio (110000 €/año) vs MSS externo (42000 €/año) + HSM (8000 €/año)
    ahorro_3y_mss = 3 * (110000 - 42000)
    check("Ej 2.6 Ahorro trianual externalizando a MSS", ahorro_3y_mss, 204000)


def test_casos_practicos_cap2():
    """Verifica todos los números de los Casos Prácticos 2.C1 y 2.C2."""
    # Caso 2.C1: ERP Industrial V=(40000, 100000, 50000), Ransomware F=4/año, D=(0.6, 1.0, 1.0)
    # Estado actual: Antivirus básico RF=0.5, Backup en red alcanzable por malware RI=(0, 0.2, 0.2)
    V = (40000, 100000, 50000)
    D = (0.6, 1.0, 1.0)
    imp_act = impacto_cia(V, D, (0.0, 0.2, 0.2))
    rie_act = riesgo_cia(imp_act, F=4, RF=0.5)
    check("Caso 2.C1 Impacto actual", imp_act, (24000, 80000, 40000))
    check("Caso 2.C1 Riesgo actual", rie_act, (48000, 160000, 80000))  # suma = 288000 €/año

    # Plan propuesto: EDR+MFA+Segmentación (eleva RF a 0.90) + Backup inmutable offline + DLP cifrado (RI=(0.75, 0.95, 0.90))
    imp_res = impacto_cia(V, D, (0.75, 0.95, 0.90))
    rie_res = riesgo_cia(imp_res, F=4, RF=0.90)
    check("Caso 2.C1 Impacto residual", imp_res, (6000, 5000, 5000))
    check("Caso 2.C1 Riesgo residual", rie_res, (2400, 2000, 2000))  # suma = 6400 €/año


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            fn()
    print(f"\nResultado final: {OK} comprobaciones OK, {FAIL} fallos.")
    raise SystemExit(1 if FAIL else 0)
