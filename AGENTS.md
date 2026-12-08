# Plataforma Editorial Multi-Asignatura (LaTeX + Automatización)

## 1. Propósito del Espacio de Trabajo
Este repositorio es una **fábrica multi-asignatura de libros universitarios en LaTeX** bajo licencia libre **Creative Commons CC BY-SA 4.0**. Cada subdirectorio de primer nivel (p. ej. `Señales/`, `<Nueva_Asignatura>/`) constituye un libro auto-contenido generado a partir de los apuntes, diapositivas, libros de apoyo y exámenes que el usuario suba para esa materia.

El sistema soporta asignaturas de cualquier naturaleza combinando **módulos pedagógicos** en el archivo `asignatura.yaml` de cada materia:
* **`stem`**: Asignaturas matemáticas, físicas o de ingeniería con demostraciones paso a paso, gráficas vectoriales (`TikZ`/`pgfplots`/`matplotlib`) y verificación simbólica/numérica obligatoria en Python (`SymPy`/`SciPy`/`NumPy`).
* **`teorico`**: Asignaturas conceptuales, jurídicas, históricas, de gestión o arquitectura con desarrollo expositivo riguroso, mapas conceptuales `TikZ`, cuadros de síntesis y preguntas de desarrollo con guion de puntuación máxima.
* **`test`**: Preparación intensiva de exámenes tipo test (opción múltiple o V/F) con alertas de trampas frecuentes y justificación razonada tanto de la opción correcta como de cada distractor.
* **`casos`**: Resolución de casos reales y supuestos prácticos aplicando explícitamente la caja de herramientas teóricas vista en cada tema hasta llegar a un dictamen o decisión justificada.

---

## 2. Arquitectura del Repositorio

```text
.
├── AGENTS.md                        # Reglas globales de la plataforma (este archivo)
├── .venv/                           # Entorno Python compartido (pymupdf, sympy, scipy, numpy, matplotlib, pyyaml)
├── .agents/                         # Customizaciones nativas de Antigravity
│   └── skills/                      # Skills reutilizables para todas las asignaturas
│       ├── nueva-asignatura/        # Inicializa carpeta, asignatura.yaml, AGENTS.md local y preámbulo
│       ├── ingestar-fuentes/        # OCR, extracción de índices, análisis de exámenes y PLAN_PROYECTO.md
│       ├── redactar-tema/           # Redacción modular tema a tema según los módulos de la asignatura
│       ├── generar-evaluacion/      # Creación de bancos de test, preguntas de desarrollo y casos reales
│       └── verificar-y-compilar/    # Verificación SymPy/documental, detector anti-copia y compilación latexmk
├── plantillas/                      # Sistema de diseño LaTeX compartido
│   ├── preambulo_base.tex           # Paleta, tipografía Heros 10pt, cajas base y modo dual \ifsoluciones
│   ├── mod_stem.tex                 # Teoremas, propiedades, demostraciones, pgfplots y macros matemáticas
│   ├── mod_teorico.tex              # Conceptos clave, síntesis, citas de autor y nodos TikZ conceptuales
│   ├── mod_evaluacion.tex           # Entornos preguntatest/soluciontest y preguntadesarrollo/respuestadesarrollo
│   ├── mod_casos.tex                # Entornos herramienta, casoreal y resolucioncaso con dictamen
│   └── portadas_base.tex            # Portadas vectoriales TikZ parametrizables
├── Señales/                         # Libro Maestro de Señales y Sistemas (con su propio Señales/AGENTS.md)
└── <Asignatura>/                    # Cualquier nueva asignatura añadida por el usuario
```

**Entorno Python:** Ejecuta siempre los scripts con el entorno virtual de la raíz (`/home/mar-a-zapico/Documentos/SyS/.venv/bin/python` o ruta relativa `../.venv/bin/python` desde dentro de una asignatura).

---

## 3. Reglas Globales Innegociables (Aplican a TODAS las Asignaturas)

1. **Jerarquía de Reglas:**
   * Las instrucciones directas del usuario en el chat tienen máxima prioridad.
   * Las reglas locales de `<Asignatura>/AGENTS.md` y `<Asignatura>/PLAN_PROYECTO.md` detallan la notación, convenciones y alcance específicos de esa materia.
   * Nunca mezcles materiales, recortes, macros ni convenciones entre distintas carpetas de asignaturas.

2. **Protocolo de Inicio por Asignatura (Prohibido redactar `.tex` sin plan aprobado):**
   * Cuando el usuario suba apuntes de una nueva asignatura o pida crear un nuevo libro, activa las skills **`nueva-asignatura`** e **`ingestar-fuentes`**.
   * Inspecciona los materiales subidos (`apuntes/` o `profesor/`, `bibliografia/` o `libros/`, `examenes/`), genera `<Asignatura>/PLAN_PROYECTO.md` (y `INDISPENSABLES_EXAMEN.md` si hay exámenes reales) y **detente para pedir la validación explícita del usuario** antes de redactar capítulos `.tex`.

3. **Propiedad Intelectual y Originalidad (Licencia CC BY-SA 4.0):**
   * **Cero copia literal:** Está terminantemente prohibido copiar párrafos o frases literales de libros, apuntes o diapositivas. Lee las fuentes, asimila las ideas y redacta toda la teoría y las soluciones desde cero con voz propia, clara, didáctica y rigurosa.
   * **Enunciados reformulados y trazables:** Todo ejercicio, test, pregunta o caso basado en material externo debe reformular su redacción e indicar su procedencia con `\fuente{...}`.
   * **Cero capturas de pantalla:** Prohibido recortar o incrustar imágenes de los PDFs fuente. Todas las gráficas, esquemas, mapas conceptuales y diagramas deben generarse mediante código (`TikZ`, `pgfplots` o scripts `matplotlib` exportados a PDF vectorial).
   * **Fuentes intocables:** Los directorios de materiales originales (`apuntes/`, `profesor/`, `bibliografia/`, `libros/`, `examenes/`, `Examenes/`) son **estrictamente de solo lectura**.

4. **Gestión de Memoria con PDFs Grandes:**
   * Nunca cargues PDFs completos de libros o manuales extensos en el contexto. Usa siempre los scripts de extracción de índices y recortes por tema (`build/indices/` y `build/recortes/temaNN/`) gestionados por la skill `ingestar-fuentes`.

5. **Trabajo Tema a Tema y Calidad de Compilación:**
   * Procesa y cierra **un tema cada vez** (usando las skills `redactar-tema`, `generar-evaluacion` y `verificar-y-compilar`).
   * Ningún tema se da por válido sin: (a) verificación aprobada (tests `SymPy`/`SciPy` en asignaturas `stem`, auditoría de distractores/cobertura y anti-plagio en todas), y (b) compilación LaTeX con `latexmk` con **0 errores y 0 referencias o citas indefinidas** en el `.log`.
