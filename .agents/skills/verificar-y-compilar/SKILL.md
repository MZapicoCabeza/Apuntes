---
name: verificar-y-compilar
description: >-
  Verifica matemáticamente (SymPy/SciPy en asignaturas STEM) y documentalmente (anti-plagio por n-gramas,
  auditoría de tests/casos, notación y cobertura de hitos) un capítulo o libro completo, y compila con latexmk
  comprobando cero errores y cero referencias indefinidas en el .log. Úsala siempre tras redactar o editar cualquier .tex.
---

# Skill: Verificación Rigurosa y Compilación LaTeX (`verificar-y-compilar`)

Ningún capítulo de ninguna asignatura pasa a estado `revisión` o `cerrado` sin superar todos los controles de esta skill.

## 1. Verificación Matemática (Obligatoria si `asignatura.yaml` incluye `stem`)
1. Haz inventario de todos los `ejercicio`, `ejemplo`, `preguntatest` numérico o `casoreal` cuantitativo en `<Asignatura>/src/<tema>.tex`.
2. Crea o actualiza `<Asignatura>/scripts/verificacion/<tema>.py`:
   * En `Señales/`, importa `sys_helpers.py` (que contiene las convenciones exactas de Fourier/Laplace/Z del curso).
   * En otras asignaturas `stem`, crea funciones `test_*()` con `SymPy`, `SciPy` o `NumPy` que **calculen el resultado a partir de los datos del enunciado de forma independiente** (jamás copiando la fórmula final de la solución).
3. Ejecuta el script con el entorno compartido:
   ```bash
   .venv/bin/python "<Asignatura>/scripts/verificacion/<tema>.py"
   ```
   Si algún test falla, **corrige la derivación y el resultado en el `.tex`** (nunca debilites ni truques el test) y vuelve a ejecutar hasta obtener código de salida `0`.

## 2. Auditoría Documental, Anti-Copia y Calidad Pedagógica (TODAS las asignaturas)
Ejecuta el auditor automático incluido en esta skill sobre el capítulo:

```bash
.venv/bin/python .agents/skills/verificar-y-compilar/scripts/auditar_capitulo.py "<Asignatura>" "src/<tema>.tex" "<tema>"
```

Este script comprueba automáticamente:
1. **Control anti-plagio (8-gramas):** Cruza el texto limpio del `.tex` contra todos los `.txt` de `<Asignatura>/build/recortes/<tema>/` para detectar cualquier frase de $\ge 8$ palabras copiada literalmente de libros o apuntes. Si reporta coincidencias no triviales (más allá de nombres oficiales de teoremas o leyes), **reescribe esas frases con tus propias palabras**.
2. **Integridad de entornos prácticos:**
   * Que cada `ejercicio` vaya seguido de su `solucion`.
   * Que cada `preguntatest` tenga exactamente sus opciones y su `soluciontest` con letra válida.
   * Que cada `preguntadesarrollo` tenga `respuestadesarrollo` con `\guionrespuesta`.
   * Que cada `casoreal` tenga `resolucioncaso` con `\herramientasaplicadas` y `\dictamencaso`.

Además, revisa manualmente contra `<Asignatura>/AGENTS.md` y `guias_temas/<tema>.md` (o `PLAN_PROYECTO.md`):
* Que la terminología/notación prohibida no aparezca en el `.tex` (en `Señales/`: `[n]`, `\omega`, `e^{j\omega}`, sinc normalizada).
* Que todos los epígrafes del tema y los puntos de `INDISPENSABLES_EXAMEN.md` estén cubiertos.
* En preguntas tipo test (`mod_evaluacion`), que la opción marcada en `soluciontest` coincida al 100 % con la letra correspondiente en `\begin{opciones}` y que ningún distractor sea ambiguamente verdadero.

## 3. Compilación LaTeX y Auditoría del `.log`
Ejecuta `latexmk` desde dentro de `<Asignatura>/` según su `asignatura.yaml`:

* **Edición completa con soluciones:**
  ```bash
  cd "<Asignatura>" && latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=<JobName> main.tex
  ```
  *(En `Señales/`, usa `-jobname=SyS_con_soluciones`, o compila `tomo1.tex` / `tomo2.tex` si el usuario pidió actualizar los tomos).*
* **Si `modo_dual_soluciones: true` en `asignatura.yaml`**, compila también el cuaderno limpio de autoevaluación:
  ```bash
  cd "<Asignatura>" && latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=Cuaderno_autoevaluacion -usepretex="\newif\ifsoluciones\solucionesfalse" main.tex
  ```
* **Inspección obligatoria de errores, referencias indefinidas y cajas desbordadas:**
  ```bash
  grep -nE '^!|LaTeX Error|Undefined control|Reference .* undefined|Citation .* undefined|Overfull \\hbox' "<Asignatura>/build/<JobName>.log" || true
  ```
  * **Criterio de aceptación:** **0 errores LaTeX**, **0 referencias o citas indefinidas** y ningún `Overfull \hbox` mayor de `10pt` sin corregir.

## 4. Informe de Salida
Presenta una tabla resumen de verificación (tests ejecutados, resultado del auditor anti-copia, conteo de ejercicios/tests/desarrollo/casos y estado limpio del `.log` de LaTeX).
