# Guía del Capítulo 3 — Criptografía Simétrica: Modos de Operación y Estándar AES

## 1. Fuentes
* `apuntes/Tema2-1.pdf` (34 págs.): Criptología/criptografía/criptoanálisis, principio de algoritmo público (Kerckhoffs), sustitución y transposición, simétrica ($K_1=K_2$) y problema de $n(n-1)/2$ claves, cifradores de flujo (síncronos vs. auto-sincronizables), cifradores de bloque y modos ECB/CBC/CFB/OFB (paralelismo, propagación de errores, IV, uso exclusivo de $E_K$ en CFB/OFB), panorama histórico (DES, 3DES, IDEA, Blowfish, RC2/RC4/RC5/RC6, CAST, Twofish, AES), selección NIST FIPS-197 (5 finalistas, Daemen & Rijmen) y arquitectura interna paso a paso de AES (matriz $4\times 4$ por columnas, expansión de clave, `Byte_Sub` S-Box confusión, `Shift_Row` difusión, `Mix_Columns` en $\mathrm{GF}(2^8)$ difusión intra-columna, `Add_Round_Key`, número de rondas 9/11/13 intermedias y descifrado inverso).

## 2. Orden de Secciones en `src/tema03.tex`
1. **Fundamentos de Criptología y Criptografía Simétrica** (Criptología/Criptografía/Criptoanálisis, $E_{K_1}/D_{K_2}$, principio de algoritmo público, sustitución y transposición, ventajas de velocidad vs. explosión cuadrática $n(n-1)/2$ y distribución de claves).
2. **Cifradores de Flujo y Modos de Operación de Cifradores de Bloque** (Flujo síncrono vs. auto-sincronizable; modos **ECB, CBC, CFB, OFB** con diagramas vectoriales `TikZ` y tabla comparativa exhaustiva de paralelismo, propagación de errores, uso de $D_K$ y precomputación; panorama histórico de cifradores simétricos).
3. **El Estándar AES (Rijndael · FIPS-197) Paso a Paso** (Historia NIST, matriz de estado $4\times 4$ por columnas, estructura de rondas según 128/192/256 bits, expansión de clave `RotWord`+`SubWord`+`Rcon`, `Byte_Sub` y confusión, `Shift_Row` y difusión, `Mix_Columns` en $\mathrm{GF}(2^8)$ con `0x1B`, `Add_Round_Key` y estructura de descifrado inverso).
4. **Síntesis y Errores Frecuentes.**
5. **5 Problemas Técnicos Verificados en Python**, **25 Preguntas Tipo Test**, **2 Preguntas de Desarrollo** y **2 Casos Prácticos Reales**.
