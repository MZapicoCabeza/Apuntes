# Guía de Redacción — Módulo `casos` (Resolución de Casos Reales con Herramientas de Teoría)

1. **Teoría orientada a la acción (Caja de Herramientas):**
   Además de explicar el fundamento teórico, cada modelo, método, marco normativo o técnica de diseño debe presentarse como una **herramienta operativa** mediante el entorno `\begin{herramienta}{Nombre de la Herramienta}{etiqueta}` especificando siempre cuatro puntos:
   * **Cuándo aplicarla** (síntomas del problema o condiciones de contorno).
   * **Datos / Entradas requeridas**.
   * **Procedimiento de aplicación** (pasos concretos).
   * **Límites y riesgos** (cuándo NO usarla o qué sesgos tiene, y qué herramienta alternativa elegir).

2. **Diseño y Resolución de Casos Prácticos (`casoreal` + `resolucioncaso`):**
   Al final del tema (según la skill `generar-evaluacion`), incluye casos inspirados en situaciones profesionales reales o supuestos de examen:
   * **Enunciado realista (`\begin{casoreal}[Dificultad]{Fuente / Sector}{Título del Caso}`):** Incluye contexto, restricciones reales, datos relevantes (e incluso algún dato accesorio o ruido realista que el alumno deba saber filtrar) y 2–4 cuestiones concretas a dictaminar.
   * **Resolución estructurada (`\begin{resolucioncaso}`):**
     1. `\herramientasaplicadas{...}` enumerando explícitamente qué conceptos/herramientas del tema (con `\cref{...}`) resuelven el caso y **por qué se descartan otras**.
     2. **Diagnóstico y filtrado de datos:** Separar hechos críticos de información secundaria.
     3. **Aplicación rigurosa paso a paso** de cada herramienta teórica a los datos concretos del caso (incluyendo cálculos si también está activo `stem`, o subsunción normativa/estratégica si es `teorico`).
     4. `\dictamencaso{...}`: Decisión ejecutiva, recomendación técnica o dictamen final claro, accionable y consciente de sus trade-offs.
