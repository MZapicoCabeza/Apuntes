---
name: redactar-tema
description: >-
  Redacta un capítulo completo en LaTeX (src/temaNN.tex o anexo) para cualquier asignatura del repositorio
  (incluida Señales/ o asignaturas nuevas matemáticas, teóricas, tipo test o de casos prácticos) a partir
  de los recortes del tema, AGENTS.md local y los módulos declarados en asignatura.yaml.
---

# Skill: Redactar Capítulo / Tema (`redactar-tema`)

Esta skill construye `src/temaNN.tex` dentro de la carpeta `<Asignatura>/` trabajando **estrictamente tema por tema** y adaptando la pedagogía a los módulos activos en `<Asignatura>/asignatura.yaml`.

## Precondiciones (Si falla alguna, detente y avisa al usuario)
1. `<Asignatura>/PLAN_PROYECTO.md` existe y su estructura/mapa de páginas fue aprobado por el usuario.
2. `<Asignatura>/main.tex` y `<Asignatura>/preambulo.tex` existen.

## Flujo de Trabajo

### 1. Generar o Cargar los Recortes del Tema
* Si trabajas en `Señales/`:
  `cd Señales && ../.venv/bin/python scripts/extraer_paginas.py <NN|A1|A2>`
* En cualquier otra asignatura:
  `.venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py recortar "<Asignatura>" <temaNN>`
* **Regla de memoria:** Lee únicamente los `.txt` (y páginas puntuales de los PDFs recortados cuando haya fórmulas escaneadas con `[OCR]`) dentro de `<Asignatura>/build/recortes/<temaNN>/`. Nunca abras libros enteros.

### 2. Lectura de Contexto Obligatorio
Lee en este orden dentro de `<Asignatura>/`:
1. `asignatura.yaml` y `AGENTS.md` (notación/terminología obligatoria y módulos activos: `stem`, `teorico`, `test`, `casos`).
2. `INDISPENSABLES_EXAMEN.md` (si existe): localiza todas las preguntas recurrentes, demostraciones o trampas de examen asociadas a este tema para destacarlas explícitamente en el capítulo.
3. `guias_temas/temaNN.md` (si existe) o la sección correspondiente de `PLAN_PROYECTO.md`.
4. Lee únicamente las guías de estilo de redacción de [references/](./references/) que coincidan con los módulos de `asignatura.yaml`:
   * Si tiene **`stem`** $\rightarrow$ lee [guia_stem.md](./references/guia_stem.md).
   * Si tiene **`teorico`** $\rightarrow$ lee [guia_teorico.md](./references/guia_teorico.md).
   * Si tiene **`casos`** $\rightarrow$ lee [guia_casos.md](./references/guia_casos.md).
   * Si tiene **`test`** o preguntas de evaluación $\rightarrow$ apóyate en la skill **`generar-evaluacion`**.

### 3. Estructura Modular del Capítulo (`<Asignatura>/src/temaNN.tex`)
Redacta por secciones, guardando avances para no perder trabajo, siguiendo la anatomía correspondiente:

1. **Apertura del capítulo:** `\chapter{...}\label{cap:temaNN}` + **Objetivos de aprendizaje** (y, en asignaturas `teorico`/`casos`, un mapa conceptual `TikZ` panorámico del tema).
2. **Secciones del temario (en el orden exacto de los apuntes del profesor):**
   * Exposición propia desde cero (jamás copies frases literales de apuntes o libros).
   * Usa la jerarquía visual de cajas (`definicion`, `teorema`/`propiedad` + `demostracion` en `stem`; `conceptoclave`, `citaautor`, `sintesis` en `teorico`; `herramienta` en `casos`; `ejemplo`, `nota` y `trampatest`).
   * Corrige erratas de los apuntes del profesor, añadiendo una `\begin{nota}` explicativa si el estudiante podría confundirse al contrastar con las diapositivas.
   * Ilustra con figuras vectoriales en código (`TikZ`/`pgfplots` o scripts en `src/figuras/`).
3. **Cierre teórico de fijación:**
   * En `stem`: **Resumen de fórmulas** (tabla limpia `booktabs`) + **Errores frecuentes**.
   * En `teorico` / `casos`: **Cuadro comparativo / Síntesis global** (`\begin{sintesis}`) + **Errores y confusiones frecuentes**.
4. **Bloque práctico y de evaluación (al final del tema):**
   * Genera los bloques correspondientes a todos los módulos activos en `asignatura.yaml` (`ejercicio`+`solucion`, `preguntatest`+`soluciontest`, `preguntadesarrollo`+`respuestadesarrollo`, `casoreal`+`resolucioncaso`), graduados de `[Básico]` $\to$ `[Medio]` $\to$ `[Examen]`.

### 4. Verificación y Cierre
1. Invoca siempre la skill **`verificar-y-compilar`** antes de presentar el tema al usuario.
2. Actualiza la fila del tema a `revisión` en `<Asignatura>/PLAN_PROYECTO.md` (§0) indicando el conteo exacto de ejercicios/tests/preguntas/casos y comprobaciones superadas.
3. Presenta un resumen conciso al usuario y **espera su visto bueno** antes de pasar al siguiente tema.
