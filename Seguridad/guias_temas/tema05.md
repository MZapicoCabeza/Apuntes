# Guía del Capítulo 5 — Funciones Resumen (Hash) e Integridad: MD y Familia SHA

## 1. Fuentes
* `apuntes/Tema2-3.pdf` (18 págs.): Definición y sinonimia (*hash values, digests, checksums*), 7 propiedades (determinismo, bajo coste, uniformidad; unidireccionalidad, difusión/avalancha, resistencia débil y resistencia fuerte a colisiones), ataque MitM sobre `M + H(M)` sin proteger, 4 esquemas de autenticación con hash (cifrar todo, cifrar solo hash, secreto compartido $S$ sin cifrar, secreto $S$ + cifrado) + Firma Digital, familia MD (MD2, MD4, MD5 roto US-CERT 2010, MD6), familia SHA (SHA-0, SHA-1, SHA-2 224/256/384/512, SHA-3 Keccak 2012 FIPS 202 + SHAKE128/256), y funcionamiento interno comparado de SHA-1 (bloques 512 b, 5 palabras de 32 b, 80 rondas, `Ch`/`Parity`/`Maj`, 4 constantes $K_t$, expansión $W_t$) y SHA-512 (bloques 1024 b, 8 palabras de 64 b, 80 rondas, `Ch`/`Ma`/$\Sigma_0$/$\Sigma_1$, 80 constantes $K_t$, expansión $\sigma_0/\sigma_1$).

## 2. Orden de Secciones en `src/tema05.tex`
1. **Propiedades de las Funciones Hash Criptográficas** (Las 3 generales y las 4 criptográficas, colisiones y paradoja del cumpleaños).
2. **Integridad y Autenticación de Mensajes con Hash** (Ataque MitM sobre `M || H(M)` en claro; matriz de los 4 esquemas de autenticación + firma digital).
3. **Familias MD y SHA (FIPS 180-4 y FIPS 202)** (Evolución MD2/MD4/MD5/MD6; tabla completa de SHA-0, SHA-1, SHA-2 y SHA-3/Keccak/SHAKE).
4. **Arquitectura Interna Comparada: SHA-1 frente a SHA-512** (Preprocesamiento y ecuaciones exactas de relleno, tabla comparativa SHA-1 vs. SHA-512, diagrama `TikZ` de compresión iterativa Merkle-Damgård, funciones lógicas, constantes y expansión de 16 a 80 palabras $W_t$).
5. **Síntesis y Errores Frecuentes.**
6. **3 Problemas Técnicos Verificados en Python**, **20 Preguntas Tipo Test**, **2 Preguntas de Desarrollo** y **2 Casos Prácticos Reales**.
