---
name: nueva-asignatura
description: >-
  Inicializa una nueva asignatura en el espacio de trabajo para crear un libro de apuntes en LaTeX.
  Úsala cuando el usuario pida añadir una nueva materia, haya subido una carpeta con apuntes/diapositivas/exámenes
  de una asignatura nueva, o quiera configurar el perfil pedagógico (STEM con matemáticas, puramente teórico,
  tipo test, preguntas de desarrollo o resolución de casos reales).
---

# Skill: Inicializar Nueva Asignatura (`nueva-asignatura`)

Esta skill crea la estructura estandarizada de una nueva asignatura en `<Asignatura>/` y la conecta con el sistema editorial compartido de `plantillas/`.

## Pasos

### 1. Inspección preliminar de materiales subidos
Comprueba si el usuario ya ha creado una carpeta `<Asignatura>/` con archivos (PDFs, Markdown, Word, imágenes, exámenes) o si te pide crearla desde cero:
* Si ya subió archivos sueltos en `<Asignatura>/`, clasifícalos (moviéndolos con cuidado, sin modificar su contenido) en:
  * `<Asignatura>/apuntes/` (guía docente, diapositivas, apuntes de clase)
  * `<Asignatura>/bibliografia/` (libros o manuales de referencia, si existen)
  * `<Asignatura>/examenes/` (exámenes, tests o casos de convocatorias anteriores, si existen)
* Si aún no hay carpeta, créala con los subdirectorios `apuntes/`, `bibliografia/`, `examenes/`, `guias_temas/`, `scripts/`, `src/`, `src/figuras/` y `build/`.

### 2. Definir el Perfil Pedagógico (Módulos Componibles)
Deduce a partir de los materiales (o pregunta brevemente al usuario con `ask_question` si no está claro) qué combinación de **módulos pedagógicos** necesita la asignatura:

* **`stem`**: Tiene cálculo, álgebra, física, estadística, algoritmos o fórmulas que requieren demostraciones formales y verificación simbólica/numérica con `SymPy`/`SciPy`.
* **`teorico`**: Contenido conceptual expositivo, definiciones, comparativas entre escuelas/autores/normas, mapas conceptuales y preguntas de desarrollo con guion de puntuación máxima.
* **`test`**: El examen incluye cuestionarios de opción múltiple o V/F; requiere alertas `\begin{trampatest}` en la teoría y bancos exhaustivos de preguntas con análisis de distractores.
* **`casos`**: El examen o la práctica exige resolver supuestos o casos del mundo real seleccionando y aplicando herramientas de la teoría hasta emitir un dictamen o decisión.

Pregunta también si desea **Modo Dual (`modo_dual_soluciones: true`)** para compilar, además del libro completo con soluciones, un cuaderno limpio de autoevaluación/simulacro sin soluciones.

### 3. Generar los archivos base de la asignatura
A partir de las plantillas en [resources/](./resources/):

1. **`<Asignatura>/asignatura.yaml`**: Copia y adapta [plantilla_asignatura.yaml](./resources/plantilla_asignatura.yaml) con el nombre, titulación, módulos activos y configuración de compilación.
2. **`<Asignatura>/AGENTS.md`**: Copia y adapta [plantilla_agents_asignatura.md](./resources/plantilla_agents_asignatura.md) fijando las convenciones terminológicas o matemáticas de la materia, los módulos activos y sus reglas de verificación.
3. **`<Asignatura>/preambulo.tex`**: Importa `../plantillas/preambulo_base.tex` y únicamente los módulos `../plantillas/mod_*.tex` que correspondan a la asignatura (ver [plantilla_preambulo.tex](./resources/plantilla_preambulo.tex)), dejando espacio abajo para macros propias de la materia.
4. **`<Asignatura>/main.tex`**: Basado en [plantilla_main.tex](./resources/plantilla_main.tex), incluyendo `../plantillas/portadas_base.tex`.

### 4. Encadenar con Fase 0 (`ingestar-fuentes`)
* **REGLA ESTRICTA:** No redactes todavía ningún capítulo `src/temaNN.tex`.
* Si ya hay materiales en `apuntes/`, `bibliografia/` o `examenes/`, activa a continuación la skill **`ingestar-fuentes`** para extraer índices, detectar patrones de examen y construir `<Asignatura>/PLAN_PROYECTO.md` para validación del usuario.
* Si las carpetas de fuentes están vacías, indícale al usuario exactamente dónde soltar sus apuntes, libros y exámenes (`<Asignatura>/apuntes/`, etc.) para arrancar la ingesta.
