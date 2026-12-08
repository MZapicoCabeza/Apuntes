---
name: procesar-tema
description: Redacta un tema completo del libro (src/temaNN.tex o anexo) a partir de las diapositivas del profesor, la guía de guias_temas/ y los recortes de los libros. Unifica la teoría, desarrolla las demostraciones y reformula o referencia los ejercicios con soluciones propias. Úsala en la Fase 3, de tema en tema y solo con el mapa de libros aprobado.
argument-hint: "NN | A1 | A2"
---

# /procesar-tema $ARGUMENTS

Archivo de salida: `src/temaNN.tex` (o `src/anexo01_laplace.tex` / `src/anexo02_z.tex`).

## Precondiciones (si alguna falla, para y avisa)
- `scripts/mapa_libros.yaml` contiene el tema y el usuario aprobó el mapa (PLAN §3).
- En PLAN §0, el tema anterior está «cerrado», salvo que el usuario indique otro orden.
- `main.tex` y `preambulo.tex` existen y compilan (Fase 2).

## Pasos

1. **Recortes.** `.venv/bin/python scripts/extraer_paginas.py $ARGUMENTS` → `build/recortes/<tema>/`. Lee los `.txt`, nunca los libros enteros. Son OCR (marcados `[OCR]`) los de Soliman, su manual y los cuadernos `profesor/EJERCICIOS *.pdf`, que son imágenes de enunciados de Oppenheim en inglés. En ellos las fórmulas no son fiables: míralas en el PDF del recorte. La primera ejecución de un tema tarda varios minutos por el OCR.
2. **Contexto obligatorio**, en este orden:
   - `CLAUDE.md` (notación y reglas).
   - `INDISPENSABLES_EXAMEN.md` (**imprescindible**: patrones repetitivos de examen, demostraciones exigidas desde primeros principios, trampas de hipótesis y ejercicios tipo que debes destacar con `\destacar` y `\begin{nota}` en este tema). Aplica la ficha del tema en su §3 y comprueba la lista §6 antes de cerrarlo.
   - `guias_temas/<tema>.md` **completo**: §3 da el orden de secciones, §4 las fórmulas, §5 las erratas que hay que corregir, §6 los hitos que hay que cubrir y §7 los ejercicios del profesor.
   - Las diapositivas y la hoja de ejercicios del tema (recortes `profesor_*`).
2b. **Catalogar los ejercicios de los libros** en `scripts/catalogo_ejercicios.yaml` (formato en su cabecera):
   - Recorre los recortes `*_problemas.txt` del tema (y en Soliman, el PDF del recorte cuando el OCR sea dudoso).
   - Por cada problema del bloque: decide su tema con las reglas de frontera de `.claude/skills/mapear-temario/reference.md` y su apartado con `guias_temas/<tema>.md` §3. Anota tipo, dificultad estimada, si está en la hoja del profesor y si el libro da la respuesta.
   - Antes de añadir, comprueba si ya está catalogado: los bloques se comparten entre temas, y un problema ya clasificado por otro tema no se repite salvo que tenga partes de este. Los que no son de ningún tema van con `tema: "fuera"`.
   - Si hay muchos problemas (más de 60), reparte la lectura por libros entre subagentes `Explore`, pasándoles la lista de apartados y las reglas de frontera, y revisa sus propuestas antes de escribir.
   - Resultado: una tabla «apartado → nº de ejercicios disponibles». Úsala en el paso 5 para elegir complementos y detectar apartados sin ejercicios.
3. **Esquema.** Construye el índice de secciones a partir de las diapositivas (si el tema no tiene, de la guía) sobre `plantilla_tema.tex`. Si hay diapositivas ausentes (correlación en T3, DEE y ancho de banda en T7), cúbrelas con Gago-Ribas. Presenta el esquema al usuario en 10–15 líneas solo si se aparta de la guía. Si no, continúa.
4. **Redacción** con el Prompt Maestro (`prompt_maestro.md`). Hazla por secciones y guarda tras cada una para no perder trabajo. Las figuras, en TikZ/pgfplots dentro del `.tex`; si son complejas, con matplotlib en `src/figuras/temaNN_*.py` → `.pdf`.
5. **Ejercicios (cobertura máxima — regla del usuario).**
   - (a) **Todos** los de la hoja del profesor (guía §7), reformulados, con `\fuente{Hoja TNN, Ej. k; Oppenheim x.y}`.
   - (b) **Todos** los ejercicios del catálogo de **todos los libros** (`Oppenheim`, `Hsu` —tanto resueltos como complementarios— y `Soliman`) asignados al tema, **aunque sean repetitivos**. Solo se descartan los marcados `tema: "fuera"` (circuitos eléctricos, filtros analógicos fuera de programa, etc.). Al incluir cada uno, rellena su campo `usado` con la etiqueta del ejercicio.
   - (c) **Ordenación y agrupación:** agrupar los ejercicios **parecidos seguidos** (por apartado/técnica) y dentro de cada bloque ordenar de Básico → Medio → Examen. Cada uno lleva su `solucion` propia y comentada.
   - (d) Mientras resuelves, apunta cada resultado calculable para la verificación.
6. **Verificación.** Ejecuta `/verificar-ejercicios $ARGUMENTS`. El tema no está terminado hasta que todos los tests pasen y compilen ambos modos.
7. **Control de salida.** Repasa `checklist.md` punto por punto.
8. **Cierre.** Pon el tema en «revisión» en PLAN §0 (nº de ejercicios, nº verificados, fecha). Resume al usuario: secciones, ejercicios por dificultad, erratas corregidas y dudas abiertas. **Pausa** hasta que el usuario dé el visto bueno; entonces márcalo «cerrado».

## Reglas innegociables
- Nada de copiar frases de libros o diapositivas: lee, cierra la fuente mentalmente y escribe con tus palabras.
- La notación del curso siempre (CLAUDE.md): $\xi$, $x(n)$, $\Omega$, $a(m)$, sinc no normalizada, $1/2\pi$ en la síntesis.
- Ningún resultado numérico o simbólico sin test.
- No toques los `.tex` de otros temas salvo para `\label` o `\ref` cruzados, y avisando.
