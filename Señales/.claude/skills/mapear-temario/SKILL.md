---
name: mapear-temario
description: Cruza los temas del profesor (guias_temas/) con los capítulos y páginas PDF exactas de los 5 libros de libros/, descarta lo que está fuera de programa y escribe scripts/mapa_libros.yaml y la tabla §3 de PLAN_PROYECTO.md. Úsala en la Fase 1 o cuando haya que revisar qué páginas corresponden a un tema.
argument-hint: "[NN | A1 | A2 | todos]"
---

# /mapear-temario $ARGUMENTS

Objetivo: para cada tema pedido (`todos` = 01–11, A1, A2), fijar **qué páginas PDF** de cada libro aportan teoría, problemas y soluciones, y **qué se excluye** y por qué. El resultado es `scripts/mapa_libros.yaml`, la única fuente que usa `scripts/extraer_paginas.py`.

Lee antes `reference.md` (en esta carpeta): reglas de frontera entre temas y particularidades de cada libro.

## Pasos

1. **Índices.** Si falta `build/indices/*.md`, ejecuta `.venv/bin/python scripts/mapear_indices.py`. Ningún PDF trae marcadores, así que hay que localizar el índice impreso:
   - `.venv/bin/python scripts/mapear_indices.py --paginas <clave> <ini> <fin>` vuelca texto de pocas páginas (OCR automático en `soliman` y `soliman_sol`, que están escaneados).
   - Lee el índice impreso (normalmente en las páginas PDF 5–25), transcribe capítulos y secciones con su **página impresa** y añádelos a `build/indices/<clave>.md` en una tabla `Capítulo | Sección | Pág. impresa | Pág. PDF`.
   - **Offset**: busca la página de inicio de 2 o 3 capítulos (al principio, en medio y al final del libro) y calcula `PDF = impresa + offset`. Si el offset no es constante (láminas, apéndices), anota los tramos.
2. **Cruce por tema.** Para cada tema, lee `guias_temas/temaNN.md` §3 (apartados), §7 (ejercicios) y §8 («Qué SÍ / Qué NO incluir»). Asigna a cada libro:
   - `teoria`: secciones que desarrollan los apartados del tema (aunque estén repartidas por varios capítulos, como la delta en Oppenheim 1.4 y 2.5).
   - `problemas`: los bloques de problemas de esos capítulos. Cita los números de problema concretos si solo sirven algunos.
   - `soluciones`: páginas del manual `soliman_sol` (o «Problemas resueltos» de Hsu) de esos problemas.
   - `excluir`: lista explícita `"<libro> <sección>: <motivo> → <tema correcto o 'fuera de programa'>"`.
3. **Comprobación.** Para cada rango, vuelca con `--paginas` la primera página y confirma que el título coincide con la sección. Corrige el offset si no cuadra.
4. **Escritura.**
   - `scripts/mapa_libros.yaml` con el formato del docstring de `scripts/extraer_paginas.py` (claves `tema01`…`tema11`, `anexo01`, `anexo02`; fuentes `profesor`, `oppenheim`, `gago`, `soliman`, `soliman_sol`, `hsu`, `excluir`). Si solo procesas un tema, conserva el resto del archivo.
   - Regenera la tabla de **§3 Mapa de libros** de `PLAN_PROYECTO.md`: una fila por tema y una columna por libro (`sección (pp. PDF a–b)`), más la columna «Excluido».
5. **Prueba.** `.venv/bin/python scripts/extraer_paginas.py NN` para un tema de muestra: el recorte debe crearse y sus `.txt` empezar por la sección esperada.
6. **Pausa.** Resume al usuario (nº de páginas por tema y libro, exclusiones dudosas) y espera su aprobación del mapa antes de procesar ningún tema.

## Reglas
- No leas libros enteros: solo índices y páginas sueltas.
- Ante la duda entre dos temas, aplica las reglas de frontera de `reference.md`. Si sigue habiendo duda, pregunta.
- No modifiques nada en `libros/` ni en `profesor/`.
