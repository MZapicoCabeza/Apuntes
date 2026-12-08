---
name: generar-evaluacion
description: >-
  Genera o amplía bloques de evaluación práctica en LaTeX para cualquier tema de una asignatura:
  bancos de preguntas tipo test con análisis de distractores, preguntas de desarrollo con guion de puntuación
  máxima y respuesta modelo, o casos reales resueltos con la caja de herramientas de la teoría.
  Úsala tanto dentro del cierre de redactar-tema como cuando el usuario pida más tests, preguntas o casos.
---

# Skill: Generación de Bancos de Tests, Desarrollo y Casos Reales (`generar-evaluacion`)

Esta skill estandariza la creación de material de entrenamiento y simulacro de examen usando los entornos de `plantillas/mod_evaluacion.tex` y `plantillas/mod_casos.tex`.

## Requisitos Previos
1. Asegúrate de que `<Asignatura>/preambulo.tex` incluye `\input{../plantillas/mod_evaluacion}` y/o `\input{../plantillas/mod_casos}`.
2. Lee los recortes del tema en `<Asignatura>/build/recortes/<temaNN>/` y `<Asignatura>/INDISPENSABLES_EXAMEN.md` (si existe) para alinear el estilo de preguntas con el profesor real.

---

## 1. Bancos de Preguntas Tipo Test (`preguntatest` + `soluciontest`)

Reglas de diseño psicométrico para que el test entrene de verdad:
* **Cobertura completa:** Al menos 1–2 preguntas por cada definición, excepción, condición de aplicación o matiz importante del tema.
* **Progresión:** Ordena por bloques temáticos y escala `[Básico]` (comprensión directa) $\to$ `[Medio]` (aplicación o relación entre dos conceptos) $\to$ `[Examen]` (casos límite, excepciones, doble condición o preguntas inspiradas en exámenes reales).
* **Distractores de calidad:** Las 3 opciones incorrectas **nunca** deben ser ridículas ni descartables por longitud o gramática. Construye cada distractor sobre un error conceptual real (invertir causa/efecto, omitir una hipótesis necesaria, confundir dos términos próximos, cambiar "condición necesaria" por "suficiente"). Equilibra la distribución de letras correctas (`A`, `B`, `C`, `D`).
* **Justificación completa obligatoria en `soluciontest`:** Explica brevemente por qué la opción elegida es verdadera **y refuta explícitamente cada uno de los tres distractores**.

Plantilla LaTeX exacta:
```latex
\begin{preguntatest}[Examen]{Tema 3 · Inspirada en Parcial 2024}
  Enunciado preciso e inequívoco de la cuestión...
  \begin{opciones}
    \item Enunciado de la opción A...
    \item Enunciado de la opción B...
    \item Enunciado de la opción C...
    \item Enunciado de la opción D...
  \end{opciones}
\end{preguntatest}
\begin{soluciontest}{C}
  \textbf{Justificación (C):} Es correcta porque, según \cref{def:...}, se cumple...\\[3pt]
  \textbf{Por qué fallan las demás:}
  \textbf{A)} Confunde X con Y, lo cual solo ocurre cuando...
  \textbf{B)} Omite la condición indispensable de...
  \textbf{D)} Invierte la relación entre...
\end{soluciontest}
```

---

## 2. Preguntas de Desarrollo (`preguntadesarrollo` + `respuestadesarrollo`)

Pensadas para exámenes escritos donde se valora estructura, precisión terminológica, capacidad de relación y síntesis:
* Incluye preguntas transversales (comparar dos modelos/autores/técnicas, analizar causas y consecuencias, justificar ventajas y límites) además de epígrafes puros.
* **Toda `respuestadesarrollo` DEBE abrir con `\guionrespuesta{...}`** (el esquema mental de 3–5 puntos que el estudiante memoriza para estructurar su examen en 1 minuto y asegurarse de no olvidar nada clave para el 10), seguido de la **redacción modelo desarrollada** lista para estudiar y una nota final con **qué penalizan los profesores** en esa pregunta.

Plantilla LaTeX exacta:
```latex
\begin{preguntadesarrollo}[Examen]{Convocatoria Ordinaria 2025}
  Analice comparativamente los modelos X e Y, detallando sus supuestos de partida, ámbito de validez y principales limitaciones prácticas.
\end{preguntadesarrollo}
\begin{respuestadesarrollo}
  \guionrespuesta{
    \item Definición y contexto en el que surgen ambos modelos.
    \item Tabla o contraste directo de los 3 supuestos fundamentales.
    \item Ámbito de aplicación óptimo de cada uno con un ejemplo concreto.
    \item Limitaciones críticas y criterio de elección en la práctica.
  }
  % Redacción académica completa, fluida y rigurosa...
\end{respuestadesarrollo}
```

---

## 3. Casos Reales con Herramientas de Teoría (`casoreal` + `resolucioncaso`)

Pensados para demostrar dominio aplicado: enfrentarse a una situación abierta del mundo real y resolverla usando los conceptos teóricos del tema:
* **Contexto verosímil:** Empresa, sistema técnico, paciente, expediente jurídico, arquitectura de datos o institución pública con métricas/hechos concretos, restricciones reales y algún dato irrelevante (ruido) que obligue a diagnosticar antes de aplicar recetas.
* **Puente explícito Teoría $\leftrightarrow$ Realidad:** Usa `\herramientasaplicadas{...}` citando las herramientas vistas en el capítulo (y descartando razonadamente herramientas tentadoras pero inadecuadas para ese caso).
* **Cierre ejecutivo:** Termina siempre con `\dictamencaso{...}` respondiendo directamente a cada cuestión planteada en el enunciado.

Plantilla LaTeX exacta:
```latex
\begin{casoreal}[Examen]{Caso aplicado · Sector Industrial}{Fallo recurrente en...}
  Descripción del escenario real, datos observados, restricciones presupuestarias/técnicas/legales y cuestiones:
  \begin{enumerate}
    \item Diagnostique la causa raíz a partir de los indicadores mostrados.
    \item Seleccione y aplique la herramienta teórica adecuada para dimensionar la solución.
    \item Emita una recomendación justificada valorando sus riesgos.
  \end{enumerate}
\end{casoreal}
\begin{resolucioncaso}
  \herramientasaplicadas{Herramienta A (\cref{herr:...}) y Criterio B (\cref{conc:...}). Se descarta la Herramienta C porque no se cumple la hipótesis de...}
  \textbf{1. Diagnóstico y filtrado de información:} ...

  \textbf{2. Aplicación paso a paso sobre los datos del caso:} ...

  \dictamencaso{Se recomienda implantar..., dado que garantiza... bajo la restricción de... El principal riesgo residual es..., mitigado mediante...}
\end{resolucioncaso}
```
