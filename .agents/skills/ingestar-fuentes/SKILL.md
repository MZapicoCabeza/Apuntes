---
name: ingestar-fuentes
description: >-
  Extrae índices, aplica OCR cuando hay PDFs escaneados, analiza apuntes/diapositivas/libros/exámenes de una asignatura,
  construye scripts/mapa_fuentes.yaml (o mapa_libros.yaml), genera guias_temas/, INDISPENSABLES_EXAMEN.md y
  PLAN_PROYECTO.md, y recorta las páginas exactas por tema. Úsala en la Fase 0 de cualquier asignatura nueva o
  cuando el usuario añada nuevos apuntes, libros o exámenes a una asignatura existente.
---

# Skill: Ingesta de Fuentes y Mapeo de Temario (`ingestar-fuentes`)

Esta skill ejecuta la **Fase 0 obligatoria** de cualquier asignatura sin cargar PDFs enteros en la ventana de contexto.

> **Nota para `Señales/`:** `Señales/` ya conserva sus scripts propios (`Señales/scripts/mapear_indices.py` y `Señales/scripts/extraer_paginas.py` con `mapa_libros.yaml`). Para **cualquier nueva asignatura** (o documentos adicionales), utiliza el script universal parametrizado [herramienta_pdf.py](./scripts/herramienta_pdf.py) incluido en esta skill.

## Pasos

### 1. Inventario y Extracción Ligera de Índices
Ejecuta el inspector universal con el entorno `.venv` de la raíz sobre la carpeta de la asignatura:

```bash
.venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py inventario "<Asignatura>"
```

* Esto escanea `apuntes/` (o `profesor/`), `bibliografia/` (o `libros/`) y `examenes/` (o `Examenes/`), detecta número de páginas, marcadores TOC y si algún PDF es escaneado (sin capa de texto, activando OCR con Tesseract automáticamente cuando se vuelquen páginas), y guarda un resumen en `<Asignatura>/build/indices/inventario.md`.
* Para leer el índice impreso o inspeccionar páginas concretas sin abrir el PDF entero:
  ```bash
  .venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py paginas "<Asignatura>/bibliografia/manual.pdf" 1 20
  ```
* Si hay archivos `.md`, `.txt` o `.docx` en `apuntes/`, léelos o conviértelos a texto plano en `build/indices/`.

### 2. Análisis de Exámenes Reales (si existen en `examenes/`)
Si el usuario ha subido exámenes, parciales, tests o casos de años anteriores:
1. Vuelca su texto con `herramienta_pdf.py paginas` (aplicará OCR si son fotos/escaneos).
2. Destila en **`<Asignatura>/INDISPENSABLES_EXAMEN.md`**:
   * Estructura exacta del examen (peso de test, desarrollo, problemas o casos, penalizaciones).
   * Conceptos y preguntas que se repiten convocatoria tras convocatoria.
   * Trampas frecuentes, errores típicos y demostraciones o herramientas exigidas.

### 3. Cruce del Temario y Mapa de Fuentes (`scripts/mapa_fuentes.yaml`)
1. Identifica la lista oficial y ordenada de temas a partir de la guía docente o de `apuntes/`.
2. Si la asignatura es densa o tiene múltiples fuentes por tema, crea fichas breves por capítulo en `<Asignatura>/guias_temas/temaNN.md` (orden de epígrafes, terminología/notación, erratas detectadas en apuntes, qué incluir y qué excluir de la bibliografía).
3. Escribe `<Asignatura>/scripts/mapa_fuentes.yaml` con el formato:
   ```yaml
   tema01:
     titulo: "Introducción a..."
     apuntes:
       - {archivo: "Tema01_diapositivas.pdf", pdf_ini: 1, pdf_fin: 38, tipo: teoria}
     bibliografia:
       - {archivo: "Manual_Referencia.pdf", pdf_ini: 15, pdf_fin: 44, tipo: teoria}
       - {archivo: "Manual_Referencia.pdf", pdf_ini: 45, pdf_fin: 52, tipo: practica}
     excluir:
       - "Manual §1.6: Contenido avanzado fuera de programa"
   ```
4. Prueba el recorte de un tema de muestra:
   ```bash
   .venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py recortar "<Asignatura>" tema01
   ```
   Comprueba que en `<Asignatura>/build/recortes/tema01/` se generan los `.pdf` y `.txt` y que empiezan en el epígrafe correcto (corrigiendo cualquier offset entre página impresa y página PDF).

### 4. Generación de `<Asignatura>/PLAN_PROYECTO.md` y Pausa de Validación
Crea `<Asignatura>/PLAN_PROYECTO.md` con:
* **§0 Tabla de Estado** (`pendiente` -> `en curso` -> `revisión` -> `cerrado`) con contadores de contenido práctico (ejercicios / tests / preguntas de desarrollo / casos).
* **§1 Desglose detallado de todos los temas y sus apartados.**
* **§2 Guía de estilo, terminología o notación detectada** (y actualizada en `<Asignatura>/AGENTS.md`).
* **§3 Tabla cruzada de correspondencia con apuntes y bibliografía** (incluyendo exclusiones explícitas).
* **§4 Plan de evaluación práctica por tema** según los módulos activos (`stem`, `teorico`, `test`, `casos`).

**PAUSA OBLIGATORIA:** Presenta un resumen ejecutivo al usuario y **espera su aprobación explícita** de `PLAN_PROYECTO.md` antes de pasar a `redactar-tema`.
