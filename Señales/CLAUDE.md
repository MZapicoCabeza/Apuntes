# CLAUDE.md — Libro Maestro de Señales y Sistemas

Libro de apuntes en LaTeX (español, licencia **CC BY-SA 4.0**) para *Señales y Sistemas* (Uniovi, GCINGD01-2-004): 11 temas + Anexo 1 (Laplace) + Anexo 2 (Transformada Z) + apéndice de tablas.

## Precedencia de documentos
1. Instrucciones del usuario en la conversación.
2. Este `CLAUDE.md` y `PLAN_PROYECTO.md` (una vez aprobado).
3. `AGENTS.md` (especificación original). Donde difiera, prevalece lo anterior:
   - **Sin Gemini**: Claude Code redacta y verifica directamente (no existe `procesar_tema.py` con google-genai).
   - Hay **5 PDF** en `libros/` (4 libros + manual de soluciones de Soliman).
   - El **Anexo 2 (Transformada Z) es completo**, al nivel de un tema.
4. `guias_temas/*.md`: fuente detallada por tema (estructura de las diapositivas, notación, **erratas**, mapa de ejercicios, qué incluir o excluir de los libros). Léela entera antes de tocar un tema.

## Directorios
```
libros/            PDFs de referencia (SOLO LECTURA)
profesor/          Diapositivas y hojas de ejercicios (SOLO LECTURA)
guias_temas/       Guías por tema (temaNN.md, anexo01_laplace.md, README.md)
scripts/           mapear_indices.py, extraer_paginas.py, sys_helpers.py, mapa_libros.yaml,
                   catalogo_ejercicios.yaml (ejercicios de los libros por tema y apartado; se llena tema a tema)
scripts/verificacion/temaNN.py   Tests SymPy/SciPy de cada tema
src/               formulario.tex, temaNN.tex, anexo01_laplace.tex, anexo02_z.tex
src/figuras/       Figuras exportadas desde matplotlib (PDF vectorial)
build/             Auxiliares, índices (build/indices/), recortes (build/recortes/temaNN/), PDFs finales
```
Python: usa siempre `.venv/bin/python` (pymupdf, sympy, scipy, numpy, matplotlib, pyyaml).

## Libros (`libros/`)
| Clave | Archivo | Libro |
|---|---|---|
| `oppenheim` | `Libro.pdf` | Oppenheim, Willsky y Nawab, *Signals & Systems*, 2.ª ed. (inglés). Las hojas del profesor siguen su numeración. |
| `gago` | `Senales y sistemas escalares unidimensionales de variable real.pdf` | E. Gago-Ribas, *Vol. ST-I* (notación oficial del curso) |
| `soliman` | `pdf-senales-y-sistemas-soliman-ferchus_compress.pdf` | Soliman y Srinath, *Señales y sistemas continuos y discretos* |
| `soliman_sol` | `ilide.info-...solution-manual...pdf` | Manual de soluciones de Soliman y Srinath |
| `hsu` | `Señales y Sistemas - 2_ edición -- Hwei P Hsu...pdf` | Hsu, *Señales y sistemas* (Schaum), 2.ª ed. |

**Nunca cargues un libro entero.** Usa `build/indices/` y los recortes por tema de `scripts/extraer_paginas.py`.

## Notación obligatoria (la del profesor / Gago-Ribas)
| Concepto | Notación del libro |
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
| Laplace (Anexo 1) | bilateral, $F(s)=\int f(x)e^{-sx}dx$, $s=\sigma+j\xi$, ROC $\operatorname{Re}\{s\}>\sigma_0$ |
| Z (Anexo 2) | bilateral, $X(z)=\sum_n x(n)z^{-n}$, $z=re^{j\Omega}$, ROC en anillos |

**Traducción desde los libros**: $t\to x$, $\omega\to\xi$, $T\to X_0$ o $X_s$, $[n]\to(n)$, $X(e^{j\omega})\to X(\Omega)$, $X(j\omega)\to F(\xi)$, $k\to m$ en coeficientes. Si un libro usa sinc normalizada ($\sin\pi u/\pi u$), reescríbela con la del curso. Macros en `preambulo.tex`: `\sinc`, `\TF`, `\ITF`, `\DSF`, `\rect` (Π), `\tri` (Λ), `\conv`, `\fuente`.

**Estilo visual** (elegido por el usuario; muestras en `estilos/`): sans-serif a 10 pt, márgenes de 2 cm. Jerarquía de cajas: teorema/propiedad en rosa intenso (lo más importante), demostración en rosa claro, definición azul, ejemplo verde, nota ámbar, ejercicio violeta con solución sin caja. Fórmulas clave sueltas en el texto: `\[ \destacar{...} \]` (con moderación, solo pares o resultados que hay que memorizar). Gráficas: por defecto todas las curvas de un eje van en azul (una señal dibujada a trozos no cambia de color); cuando haya **varias señales distintas** en el mismo eje, añade la opción `series` (o `seriesd` en discretas) y usa `\addplot`/`\addplot+[...]` sin color: salen azul continua, rosa discontinua, verde punteada y gris. Colores con nombre para figuras: `cdef` (azul), `cteo` (rosa), `cprop` (verde), `cnota` (ámbar).

## Erratas
Las erratas de las diapositivas y hojas están en `guias_temas/temaNN.md` §5. Corrígelas siempre en el texto. Añade un `\begin{nota}` solo cuando el estudiante podría confundirse al comparar con las diapositivas (p. ej. el signo de $\beta(m)$ en el Tema 6, el $X(0)$ de la suma acumulativa en el Tema 10 o el factor 2 de Nyquist en el Tema 11).

## Contenido y propiedad intelectual
- **Lectura obligatoria previa a cada tema (`INDISPENSABLES_EXAMEN.md`):** antes de redactar o revisar cualquier capítulo o anexo, lee siempre `INDISPENSABLES_EXAMEN.md` (destilado de los 13 exámenes reales 2022–2025) y destaca explícitamente en el texto (`\destacar{...}`, cajas `\begin{nota}[Clave de examen: ...]`, demostraciones desde primeros principios sin atajos prohibidos y ejercicios `[Examen]`) todos los conceptos, trampas y ejercicios tipo que correspondan a ese tema.
- Teoría **redactada desde cero**: no reproduzcas frases ni párrafos de libros o diapositivas. Sigue el orden de las diapositivas y amplía con los libros.
- Demostraciones completas, paso a paso, sin saltarte pasos algebraicos clave.
- Ejercicios (**cobertura máxima — regla del usuario**): incluir **todos** los ejercicios de **todos** los libros (`Oppenheim`, `Hsu` —resueltos y complementarios—, `Soliman` y hojas del profesor) que entren en el temario, **aunque sean repetitivos**; descartar únicamente los que traten temas fuera de programa (circuitos eléctricos RLC/mallas, modulación AM/FM no vista, filtros analógicos Butterworth/Chebyshev, etc.). Agrupar los ejercicios parecidos **seguidos** dentro de cada bloque temático y progresar en dificultad (`[Básico]`, `[Medio]`, `[Examen]`). Enunciado reformulado + `\fuente{Oppenheim, 4.21}` / `\fuente{Hsu, 5.12}` / `\fuente{Soliman, 4.8}` / `\fuente{Hoja T7, Ej. 12}`. Solución propia y comentada.
- Figuras **solo con código**: TikZ/pgfplots en el `.tex`, o matplotlib → PDF vectorial en `src/figuras/` (con el script que las genera). Nunca capturas de los PDF.

## Verificación matemática (obligatoria)
Ningún resultado de integral, transformada, serie, convolución, correlación, energía o fracciones simples entra en un `.tex` sin un test en `scripts/verificacion/temaNN.py` que pase con `.venv/bin/python`. Usa `scripts/sys_helpers.py`, que ya aplica las convenciones del curso. Si un test falla, corrige el `.tex` (o la derivación), no el test. Skill: `/verificar-ejercicios NN`.

## Compilación LaTeX
- **Documento único (regla del usuario):** compila **exclusivamente** el libro completo con soluciones (`build/SyS_con_soluciones.pdf`); no generar cuaderno sin soluciones:
  - `latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=SyS_con_soluciones main.tex`
- Criterio de aceptación: **0 errores, 0 referencias o citas indefinidas** en `build/SyS_con_soluciones.log`; revisa los `Overfull \hbox` de más de 10pt.

## Flujo de trabajo
- Fases y estado: `PLAN_PROYECTO.md` (§0 Estado y §6 Hoja de ruta). Actualiza el estado al terminar cada tema.
- **Un tema cada vez**: `/procesar-tema NN` → `/verificar-ejercicios NN` → (opcional) subagente `revisor-tema` → **pausa para que el usuario revise** antes de seguir.
- Los ejercicios de los libros se catalogan por tema y apartado en `scripts/catalogo_ejercicios.yaml` al procesar cada tema (paso 2b de `/procesar-tema`); los complementos se eligen de ahí.
- El mapa de páginas de los libros vive en `scripts/mapa_libros.yaml` (lo genera `/mapear-temario`). No proceses un tema cuyo mapa no esté aprobado.
- No modifiques nunca `libros/` ni `profesor/`.
