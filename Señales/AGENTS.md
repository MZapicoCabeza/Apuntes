# AGENTS.md — Asignatura: Señales y Sistemas (`Señales/`)

Libro de apuntes en LaTeX (español, licencia **CC BY-SA 4.0**) para *Señales y Sistemas* (Universidad de Oviedo, GCINGD01-2-004, Grado en Ciencia e Ingeniería de Datos): Formulario + 11 temas + Anexo A (Laplace) + Anexo B (Transformada Z) + Apéndice C (13 convocatorias de exámenes 2022–2025 resueltas).

> **Nota sobre rutas:** Esta asignatura vive dentro del subdirectorio `Señales/`. Para compilar LaTeX ejecuta los comandos desde `Señales/`, y para Python usa el entorno virtual compartido de la raíz (`../.venv/bin/python`).

## 1. Precedencia Documental en `Señales/`
1. Instrucciones del usuario en la conversación.
2. Este `Señales/AGENTS.md` y `Señales/PLAN_PROYECTO.md`.
3. `Señales/INDISPENSABLES_EXAMEN.md`: **lectura obligatoria antes de tocar cualquier tema o anexo** (destilado de los 13 exámenes reales 2022–2025).
4. `Señales/guias_temas/*.md`: fuente detallada por tema (estructura de las diapositivas, notación, **erratas**, mapa de ejercicios, qué incluir o excluir de los libros). Léela entera antes de redactar o editar un tema.

## 2. Estructura Interna de `Señales/`
```text
Señales/
├── AGENTS.md                      # Reglas y notación de Señales y Sistemas
├── asignatura.yaml                # Metadatos y módulos activos (stem, examenes)
├── PLAN_PROYECTO.md               # Estado tema a tema (§0) y mapa aprobado de libros (§3)
├── INDISPENSABLES_EXAMEN.md       # Patrones, trampas y demostraciones exigidas en examen
├── main.tex, tomo1.tex, tomo2.tex # Documentos maestros (completo y edición en 2 tomos)
├── preambulo.tex                  # Preámbulo específico del curso con macros propias
├── libros/                        # 5 PDFs de referencia (SOLO LECTURA)
├── profesor/                      # Diapositivas y hojas de ejercicios (SOLO LECTURA)
├── Examenes/                      # Exámenes reales 2022–2025 (SOLO LECTURA)
├── guias_temas/                   # Guías detalladas por tema (tema01.md..tema11.md, anexo01_laplace.md, examenes.md)
├── scripts/                       # mapear_indices.py, extraer_paginas.py, sys_helpers.py, mapa_libros.yaml, catalogo_ejercicios.yaml
│   └── verificacion/              # Tests SymPy/SciPy obligatorios (temaNN.py, anexo*.py, formulario.py)
├── src/                           # formulario.tex, portada.tex, tema01..11.tex, anexos, examenes/, figuras/
└── build/                         # Auxiliares, índices, recortes por tema y PDFs compilados
```

## 3. Libros de Referencia (`Señales/libros/`)
| Clave | Archivo | Libro |
|---|---|---|
| `oppenheim` | `Libro.pdf` | Oppenheim, Willsky y Nawab, *Signals & Systems*, 2.ª ed. (inglés). Las hojas del profesor siguen su numeración. |
| `gago` | `Senales y sistemas escalares unidimensionales de variable real.pdf` | E. Gago-Ribas, *Vol. ST-I* (notación oficial del curso) |
| `soliman` | `pdf-senales-y-sistemas-soliman-ferchus_compress.pdf` | Soliman y Srinath, *Señales y sistemas continuos y discretos* (escaneado, OCR) |
| `soliman_sol` | `ilide.info-...solution-manual...pdf` | Manual de soluciones de Soliman y Srinath (escaneado, OCR) |
| `hsu` | `Señales y Sistemas - 2_ edición -- Hwei P Hsu...pdf` | Hsu, *Señales y sistemas* (Schaum), 2.ª ed. |

**Nunca cargues un libro entero.** Usa `build/indices/` y los recortes por tema de `scripts/extraer_paginas.py`.

## 4. Notación Obligatoria del Curso (Profesor / Gago-Ribas)
| Concepto | Notación obligatoria |
|---|---|
| Unidad imaginaria, conjugado | $j$; $z^*$ |
| Variable continua (VC) | $x\in\mathbb R$; señales $f(x), g(x), h(x)$ ($t$ solo en ejemplos físicos) |
| Variable discreta (VD) | $n\in\mathbb Z$; $x(n), y(n), h(n)$ **con paréntesis**, nunca $x[n]$ |
| Variable genérica | $\tau$; $a(\tau), b(\tau)$ |
| Periódica VC | $f_0(x)\in\mathcal P(X_0)$, $\xi_0=2\pi/X_0$, $\int_{\langle X_0\rangle}$ |
| Periódica VD | $x_0(n)\in\mathcal D(N_0)$, $\Omega_0=2\pi/N_0$, $\sum_{n=\langle N_0\rangle}$ |
| Espacios | $\mathcal S(-\infty,\infty)$, $\mathcal P(X_0)$, $L^2(X_0)$, $L^2(-\infty,\infty)$, $\mathcal D(\mathbb Z)$, $\mathcal D(N_0)$, $\mathcal D[N_1,N_2]$ |
| Producto escalar | $\langle a,b\rangle=\int a\,b^*$ (lineal en el 1.º); simétrico en distribuciones $\langle f,D\rangle_s$ |
| DSF VC | $a(m)=\frac1{X_0}\int_{\langle X_0\rangle}f_0(x)e^{-jm\xi_0x}dx$, $f_0(x)\approx\sum_m a(m)e^{jm\xi_0x}$ (índice **$m$**) |
| TF VC | $F(\xi)=\int f(x)e^{-j\xi x}dx$, $f(x)\approx\frac1{2\pi}\int F(\xi)e^{j\xi x}d\xi$ (**$1/2\pi$ en la síntesis**) |
| DSF VD | $a(m)=\frac1{N_0}\sum_{n=\langle N_0\rangle}x_0(n)e^{-jm\Omega_0n}$ (**$1/N_0$ en el análisis**) |
| TF VD | $X(\Omega)=\sum_n x(n)e^{-j\Omega n}\in\mathcal P(2\pi)$, $x(n)=\frac1{2\pi}\int_{\langle2\pi\rangle}X(\Omega)e^{j\Omega n}d\Omega$; nunca $X(e^{j\omega})$ |
| DFT | $X_d(m)=\sum_{n=0}^{N-1}x(n)e^{-jm\Omega_0n}$, $x(n)=\frac1N\sum_{m=0}^{N-1}X_d(m)e^{jm\Omega_0n}$ |
| sinc | **No normalizada**: $\operatorname{sinc}(u)=\sin u/u$ |
| Pulsos | $\Pi(x/\Delta)$ (anchura $\Delta$), $\Lambda(x/\Delta)$ (base $\Delta$, altura 1), $\Pi_{2N+1}(n)=1$ si $\lvert n\rvert\le N$; trenes $\Pi_{0,\Delta}, \Lambda_{0,\Delta}, \delta_0$ |
| Correlación | $R_{fg}(x)=\int f(x+x')g^*(x')dx'$ |
| Convolución | $*$; periódica o circular $\circledast$ |
| Muestreo | paso $X_s$, $f_s=1/X_s$, $\xi_s=2\pi/X_s$, $x(n)=f(nX_s)$, $\Omega=X_s\xi$; Nyquist: $\xi_s>2\xi_m$ |
| Laplace (Anexo A) | bilateral, $F(s)=\int f(x)e^{-sx}dx$, $s=\sigma+j\xi$, ROC $\operatorname{Re}\{s\}>\sigma_0$ |
| Z (Anexo B) | bilateral, $X(z)=\sum_n x(n)z^{-n}$, $z=re^{j\Omega}$, ROC en anillos |

**Traducción desde los libros**: $t\to x$, $\omega\to\xi$, $T\to X_0$ o $X_s$, $[n]\to(n)$, $X(e^{j\omega})\to X(\Omega)$, $X(j\omega)\to F(\xi)$, $k\to m$ en coeficientes. Si un libro usa sinc normalizada ($\sin\pi u/\pi u$), reescríbela con la del curso. Macros en `preambulo.tex`: `\sinc`, `\TF`, `\ITF`, `\DSF`, `\rect` ($\Pi$), `\tri` ($\Lambda$), `\conv`, `\fuente`.

## 5. Reglas Específicas de Contenido, Verificación y Compilación
* **Erratas:** Corrige siempre las erratas documentadas en `guias_temas/temaNN.md` §5, añadiendo `\begin{nota}` cuando el estudiante pueda confundirse al comparar con las diapositivas.
* **Cobertura máxima de ejercicios:** Incluir **todos** los ejercicios de la hoja del profesor y **todos** los ejercicios de los libros (`Oppenheim`, `Hsu` —resueltos y complementarios—, `Soliman`) que entren en el temario, aunque sean repetitivos (descartando solo los fuera de programa como circuitos RLC, AM/FM o filtros Butterworth/Chebyshev). Agrupar los parecidos seguidos y progresar de `[Básico]` $\to$ `[Medio]` $\to$ `[Examen]`.
* **Verificación matemática obligatoria:** Ningún cálculo entra en un `.tex` sin un test en `Señales/scripts/verificacion/temaNN.py` ejecutado con `../.venv/bin/python` usando `sys_helpers.py`.
* **Compilación (desde `Señales/`):**
  * Documento único completo con soluciones: `latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=SyS_con_soluciones main.tex`
  * Edición en dos tomos: `tomo1.tex` (`SyS-Tomo1`) y `tomo2.tex` (`SyS-Tomo2`).
  * Criterio: **0 errores y 0 referencias indefinidas** en el `.log`, revisando `Overfull \hbox` > 10pt.
