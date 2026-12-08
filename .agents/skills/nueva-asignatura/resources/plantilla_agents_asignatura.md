# AGENTS.md — Asignatura: <Nombre de la Asignatura>

Libro de apuntes, teoría y práctica en LaTeX (español, licencia **CC BY-SA 4.0**) para **<Nombre de la Asignatura>** (<Titulación>, <Universidad>).

## 1. Perfil Pedagógico y Módulos Activos
Módulos declarados en `asignatura.yaml`: `[<lista de módulos: stem, teorico, test, casos>]`.

* **Alcance teórico:** Basado estrictamente en el temario de `apuntes/`, ampliado con `bibliografia/` donde aporte claridad sin introducir temas fuera de programa.
* **Enfoque de evaluación:** <Describir cómo es el examen: ej. 50% test con penalización + 2 preguntas de desarrollo + 1 caso práctico real>.
* **Lectura obligatoria previa a cada tema:** Si existe `INDISPENSABLES_EXAMEN.md`, léelo antes de redactar cualquier tema para destacar conceptos recurrentes y trampas con `\destacar`, `\destacartexto`, `\begin{nota}` o `\begin{trampatest}`.

## 2. Convenciones Terminológicas / Notación de la Asignatura
*(Completar durante la Fase 0 al inspeccionar `apuntes/`)*
| Concepto / Símbolo | Convención obligatoria en este libro | Evitar |
|---|---|---|
| ... | ... | ... |

## 3. Estructura de cada Capítulo (`src/temaNN.tex`)
1. **Objetivos y mapa del tema** (con esquema conceptual `TikZ` si ayuda a estructurar bloques).
2. **Desarrollo de secciones** siguiendo el orden de `guias_temas/temaNN.md` (o `PLAN_PROYECTO.md`).
3. **Síntesis / Resumen** (tabla de fórmulas en `stem`, cuadro `\begin{sintesis}` y tabla comparativa en `teorico`/`casos`) + **Errores y trampas frecuentes**.
4. **Bloque práctico según módulos activos:**
   * `stem`: Ejercicios graduados (`Básico` -> `Medio` -> `Examen`) verificados en `scripts/verificacion/temaNN.py`.
   * `test`: Banco de `preguntatest` con `soluciontest` justificando la correcta y refutando cada distractor.
   * `teorico`: Bloques de `preguntadesarrollo` con `\guionrespuesta` (estructura de 10) + redacción modelo.
   * `casos`: Bloques de `casoreal` resueltos en `resolucioncaso` indicando `\herramientasaplicadas` y `\dictamencaso`.

## 4. Compilación y Verificación (ejecutar desde esta carpeta)
* Python: `../.venv/bin/python`
* Con soluciones:
  `latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=Libro_con_soluciones -usepretex="\newif\ifsoluciones\solucionestrue" main.tex`
* Cuaderno de simulacro sin soluciones (si `modo_dual_soluciones: true`):
  `latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=Cuaderno_autoevaluacion -usepretex="\newif\ifsoluciones\solucionesfalse" main.tex`
