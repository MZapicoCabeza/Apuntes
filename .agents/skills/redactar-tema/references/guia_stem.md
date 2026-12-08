# Guía de Redacción — Módulo `stem` (Matemáticas, Física, Señales, Ingeniería)

1. **Secuencia pedagógica por apartado:**
   * **Motivación e intuición** (2–4 frases: qué problema resuelve este concepto y qué significado físico, geométrico o algorítmico tiene).
   * **Formalización:** `\begin{definicion}{Título}{etiqueta} ... \end{definicion}` con todas las hipótesis y dominios explícitos.
   * **Resultados principales:** `\begin{teorema}` o `\begin{propiedad}` seguidos de `\begin{demostracion}` **completa, paso a paso**, justificando cada cambio de variable, convergencia o identidad algebraica. Prohibido usar «es inmediato ver» o saltar pasos intermedios.
   * **Fórmulas memorizables:** Usa `\[ \destacar{...} \]` con moderación únicamente para resultados o pares fundamentales de examen.
   * ** Aplicación inmediata:** `\begin{ejemplo}{Título}{}` resuelto con gráfica vectorial (`TikZ`/`pgfplots` usando estilos `senal`, `discreta`, `series`, o script `matplotlib` en `src/figuras/`).
   * **Matices y trampas:** `\begin{nota}[Clave de examen: ...] ... \end{nota}` advirtiendo sobre hipótesis que suelen olvidarse.

2. **Ejercicios (`\begin{ejercicio}[Dificultad]{Fuente}` + `\begin{solucion}`):**
   * Traduce toda notación de libros externos a la tabla de notación de `<Asignatura>/AGENTS.md`.
   * Reformula los enunciados manteniendo la dificultad y estructura matemática; cita siempre la fuente con el segundo argumento.
   * Agrupa seguidos los ejercicios que entrenan la misma técnica, progresando de `Básico` a `Medio` y `Examen`.
   * Termina cada cálculo cerrado con `\boxed{...}` e incluye una breve interpretación del resultado.
   * **Todo resultado simbólico o numérico debe verificarse con un test independiente en `scripts/verificacion/temaNN.py`.**
