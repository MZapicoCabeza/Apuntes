# Guía de Redacción — Módulo `teorico` (Asignaturas Conceptuales, Jurídicas, Humanidades, Gestión, Arquitectura)

1. **Objetivo pedagógico:**
   Transformar apuntes esquemáticos, diapositivas telegráficas o textos dispersos en un **capítulo de libro universitario claro, hilado, estructurado y fácil de memorizar**, sin relleno vacío y con rigor académico.

2. **Secuencia pedagógica por apartado:**
   * **Contextualización:** Por qué surge el concepto, escuela, norma o arquitectura y con qué bloque anterior conecta.
   * **Definiciones precisas:** `\begin{definicion}{Concepto}{etiqueta}` distinguiendo claramente términos que suelen confundirse.
   * **Tesis o ejes vertebradores:** `\begin{conceptoclave}{Principio / Tesis}{etiqueta}` para las ideas nucleares que articulan el tema.
   * **Estructura visual para la memoria:**
     * Siempre que haya clasificaciones, etapas históricas/procesales, jerarquías o comparativas entre autores/modelos, inserta **tablas comparativas (`booktabs`/`tabularx`)** y **mapas conceptuales en `TikZ`** (usando los estilos `nodoconcepto`, `nodoclave`, `nododetalle`, `flechaconcepto` de `mod_teorico.tex`).
   * **Fuentes primarias / Doctrina (cuando aplique):** `\begin{citaautor}{Autor / Artículo / Norma}` para anclar citas breves o artículos clave comentados a continuación con tus propias palabras.
   * **Fijación al cierre de bloques largos:** `\begin{sintesis}[Puntos clave del apartado]` con 3–5 viñetas de alta densidad conceptual.

3. **Conexión con el examen:**
   * Si la asignatura incluye preguntas de desarrollo, redacta la teoría de modo que cada epígrafe importante proporcione argumentos, comparativas y limitaciones listas para estructurar una respuesta de máxima calificación (complementado al final del capítulo con `preguntadesarrollo` + `respuestadesarrollo`).
