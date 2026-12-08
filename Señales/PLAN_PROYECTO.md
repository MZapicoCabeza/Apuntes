# PLAN_PROYECTO — Libro Maestro de Señales y Sistemas

> Documento vivo. Las reglas de trabajo están en `CLAUDE.md`; el detalle por tema, en `guias_temas/`. La §3 (páginas de libros) la genera `/mapear-temario` a partir de `scripts/mapa_libros.yaml`.

## §0 Estado

| Tema | Título | Estado | Ejercicios | Verificados | Fecha |
|---|---|---|---|---|---|
| 00 | Formulario y demostraciones | cerrado | – | 40 comprobaciones OK | 2026-12-03 |
| 01 | Introducción | revisión | 17 (8 B · 8 M · 1 E) | 90 comprobaciones OK | 2026-12-03 |
| 02 | Espacios de funciones (señales) | cerrado | 60 (34 B · 21 M · 5 E) | 123 comprobaciones OK | 2026-12-04 |
| 03 | Espacios de operadores (sistemas) | cerrado | 93 (33 B · 49 M · 11 E) | 107 comprobaciones OK | 2026-12-04 |
| 04 | Señales de partida importantes (VC) | revisión | 17 (8 B · 6 M · 3 E) | 73 comprobaciones OK | 2026-12-03 |
| 05 | Introducción a la teoría de distribuciones | cerrado | 72 (28 B · 36 M · 8 E) | 124 comprobaciones OK | 2026-12-04 |
| 06 | Señales periódicas: DSF (VC) | cerrado | 94 (46 B · 35 M · 13 E) | 228 comprobaciones OK | 2026-12-04 |
| 07 | Señales aperiódicas: TF (VC) | cerrado | 148 (99 B · 43 M · 6 E) | 48 comprobaciones OK | 2026-12-04 |
| 08 | Señales de partida importantes (VD) | cerrado | 92 (51 B · 33 M · 8 E) | 963 comprobaciones OK | 2026-12-04 |
| 09 | Señales periódicas: DSF (VD) | cerrado | 57 (29 B · 21 M · 7 E) | 143 comprobaciones OK | 2026-12-04 |
| 10 | Señales aperiódicas: TF (VD), DFT y FFT | cerrado | 50 (18 B · 22 M · 10 E) | 232 comprobaciones OK | 2026-12-04 |
| 11 | Señales y sistemas de VC y VD (muestreo) | cerrado | 22 (2 B · 9 M · 11 E) | 88 comprobaciones OK | 2026-12-08 |
| A1 | Anexo 1: Transformada de Laplace | cerrado | 13 (3 B · 4 M · 6 E) | 30 comprobaciones OK | 2026-12-08 |
| A2 | Anexo 2: Transformada Z | revisión | 21 (8 B · 9 M · 4 E) | 64 comprobaciones OK | 2026-12-08 |
| A3 | Apéndice C: Exámenes resueltos (2022–2025) | revisión | 42 (+2 sin enunciado) | 100 % enlazados y verificados | 2026-12-08 |

Estados: `pendiente` → `en curso` → `revisión` (esperando el visto bueno del usuario) → `cerrado`.

---

## §1 Desglose de los temas

Asignatura GCINGD01-2-004 (Universidad de Oviedo, 6 ECTS). El orden y los apartados son los de las diapositivas; el desarrollo completo de cada tema está en `guias_temas/temaNN.md` §3.

### Parte I — Introducción y análisis general
**Tema 1. Introducción** (`Tema1.pdf`, hoja: 8 ejercicios)
1. Contextualización (prólogo breve). 2. Visión general: señal y sistema como caja negra, $a(\tau)\xrightarrow{F}b(\tau)$; ejemplo VC (resistencia) y VD (suma móvil); estructura del temario. 3. Repaso de números complejos: formas binómica, polar y exponencial; conjugado; Euler y De Moivre; ortogonalidad de $e^{jm\xi_0x}$.

**Tema 2. Espacios de funciones (señales)** (`Tema2.pdf`, hoja: 14)
1. Definición y clasificación de señales. 2. Espacios vectoriales: producto escalar, norma, métrica, bases ortogonales, **teorema de la mejor aproximación**. 3. Dimensión infinita: bases de Hamel y de Hilbert, Cauchy, completitud, espacio de Hilbert. 4. Espacios de señales VC ($\mathcal P(X_0)$, $\mathcal S$, $L^2$ vía Lebesgue) y VD ($\mathcal D(N_0)$, $\mathcal D(\mathbb Z)$). 5. Descomposiciones real/imaginaria, par/impar y hermítica/antihermítica. 6. Valor medio, potencia instantánea, energía y potencia media. 7. Operaciones: desplazamiento, abatimiento, escalado, diezmado e inserción de ceros.

**Tema 3. Espacios de operadores (sistemas)** (`Tema3_jm.pdf`, hoja: 31 + actividades asíncronas)
1. Introducción. 2. Aplicaciones entre espacios de señal. 3. Sistemas: linealidad, invarianza, memoria, invertibilidad, causalidad, estabilidad BIBO; interconexiones. 4. Operador convolución (lineal, periódica, circular; propiedades). 5. Operador correlación (diapositivas ausentes → Gago-Ribas Cap. 3).

### Parte II — Variable continua
**Tema 4. Señales de partida importantes** (asíncrono, sin diapositivas; Gago-Ribas 5.1–5.3 y Vol. ST-II Ej. 4.5)
1. Introducción. 2. Periódicas fundamentales en $\mathcal P(X_0)$: sinusoides, fasores, exponenciales imaginarias. 3. Aperiódicas fundamentales: exponenciales reales y complejas $e^{s_0x}$, sinusoides amortiguadas.

**Tema 5. Introducción a la teoría de distribuciones** (`Tema5.pdf`, hoja: 25)
1. Introducción (funciones de prueba, $C_c^\infty$, $\mathcal S$, funcionales $\langle f,D\rangle_s$). 2. Distribuciones importantes: $\delta$, $\delta'$, $\delta''$, $u$, sgn; propiedades. 3. Consideraciones. 4. La delta en la caracterización de sistemas VC: $h(x;x')$, $h(x)$, convolución. 5. La delta discreta y los sistemas VD: $h(n)$. 6. Esquema general de caracterización.

**Tema 6. Señales periódicas: DSF (VC)** (`Tema6_jm.pdf`, hoja: 35 + 4 de ST-II)
1. Introducción. 2. Definición (análisis y síntesis, base $e^{jm\xi_0x}$, forma trigonométrica). 3. Convergencia: Dirichlet, convergencia en $L^2$, Gibbs. 4. Propiedades y Parseval. 5. Ejemplos (trenes de pulsos, triángulos, deltas; suma de Poisson). 6. DSF y SLI: $g_0(x)=\sum a(m)H(m\xi_0)e^{jm\xi_0x}$. 7. Apéndices.

**Tema 7. Señales aperiódicas: TF (VC)** (`Tema7_jm.pdf`, hoja: 47 + 13 de ST-II)
1. Introducción (DSF → TF). 2. Definición. 3. Convergencia. 4. Propiedades. 5. Pares transformados (incluidas distribuciones y periódicas). 6. TF y SLI: $H(\xi)$, filtros ideales, ecuaciones diferenciales. 7. Densidad espectral de energía. 8. Ancho de banda (7 y 8 sin diapositivas → Gago-Ribas Cap. 9). 9. Apéndices.

### Parte III — Variable discreta
**Tema 8. Señales de partida importantes (VD)** (`Tema8_jm.pdf`, asíncrono, hoja: 14)
1. Introducción. 2. Señales VD: espacios, parámetros, operaciones (diezmado, relleno con ceros). 3. Señales principales: $\delta(n)$, $u(n)$, $\Pi_{2N+1}(n)$, exponenciales y sinusoides discretas (periodicidad de $e^{j\Omega_0n}$). 4. Sistemas VD: suma de convolución, propiedades vía $h(n)$, ecuaciones en diferencias.

**Tema 9. Señales periódicas: DSF (VD)** (`Tema9_jm.pdf`, hoja: 32 de Oppenheim + 3 de ST-II)
1. Exponenciales imaginarias como base ($N_0$ funciones distintas). 2. Convergencia (suma finita: sin Gibbs). 3. Propiedades (periodicidad de $a(m)$, dualidad, primera diferencia, convolución periódica, Parseval). 4. Pares transformados. 5. DSF VD y SLI.

**Tema 10. Señales aperiódicas: TF (VD), DFT y FFT** (`Tema10_jm.pdf`, hoja: 45 de Oppenheim + 3 de ST-II)
1. Introducción. 2. Análisis y síntesis, $X(\Omega)\in\mathcal P(2\pi)$. 3. Convergencia. 4. Propiedades (dualidad con el DSF VC). 5. Pares transformados. 6. TF y SLI VD: $H(\Omega)$, ecuaciones en diferencias por fracciones en $e^{-j\Omega}$. 7. DFT, convolución circular, zero padding, FFT. 8. Apéndice.

### Parte IV — Relación VC–VD
**Tema 11. Señales y sistemas de VC y VD** (`Tema11_jm.pdf`, hoja: 29 de Oppenheim cap. 7)
1. Introducción. 2. Muestreo y recuperación: muestreo ideal, $\frac1{X_s}\sum F(\xi-k\xi_s)$, Nyquist-Shannon, aliasing, antialiasing, reconstrucción (Whittaker-Shannon, ZOH, FOH), relación DTFT–TF, frecuencias de la FFT. 3. SLI de VC modelado con un SLI de VD: $H_c(\xi)=H_d(\xi X_s)\,\Pi(\xi/\xi_s)$. 4. Ejemplos de aliasing. (+ diezmado e interpolación discretos para los problemas 7.15–7.18.)

### Anexos — Variable compleja
**Anexo 1. Transformada de Laplace (bilateral)** (sin diapositivas; `EJERCICIOS LAPLACE.pdf`: 16 de Oppenheim cap. 9)
1. Definición $F(s)=\int f(x)e^{-sx}dx$, $s=\sigma+j\xi$, relación con la TF. 2. ROC y diagrama de polos y ceros. 3. Inversa por fracciones simples. 4. Propiedades. 5. SLI con $H(s)$: causalidad, estabilidad, ecuaciones diferenciales, diagramas de bloques con $1/s$.

**Anexo 2. Transformada Z (bilateral)** (sin material del profesor; versión **completa**, ≥20 ejercicios de Oppenheim cap. 10, Hsu y Soliman)
1. Definición $X(z)=\sum x(n)z^{-n}$ y relación con la DTFT en $|z|=1$. 2. ROC (anillos) y polos y ceros. 3. Inversa: fracciones simples en $z^{-1}$ y series de potencias. 4. Propiedades. 5. SLI con $H(z)$: causalidad, estabilidad respecto a $|z|=1$, ecuaciones en diferencias, diagramas con $z^{-1}$.

**Apéndice de tablas**: propiedades y pares de DSF VC, TF VC, DSF VD, TF VD, DFT, Laplace y Z, todo verificado con sympy.

**Volumen de ejercicios**: solo las hojas del profesor suman ≈320 (T1 8, T2 14, T3 31, T5 25, T6 39, T7 60, T8 14, T9 35, T10 48, T11 29, A1 16). Los libros completan T4, T8 y A2. Objetivo >200 cubierto.

---

## §2 Guía de estilo y notación

**Por confirmar por el usuario.** La tabla completa está en `CLAUDE.md` («Notación obligatoria»). Puntos clave:
- Imaginario $j$; conjugado $z^*$; VC $x$, $f(x)$, $\xi$, $F(\xi)$; VD $n$, $x(n)$ (paréntesis), $\Omega$, $X(\Omega)$.
- TF VC y TF VD: $\frac1{2\pi}$ en la **síntesis**. DSF VC y DSF VD: el factor ($\frac1{X_0}$, $\frac1{N_0}$) en el **análisis**. DFT: $\frac1N$ en la síntesis.
- $\operatorname{sinc}(u)=\sin u/u$ (no normalizada). $\Pi(x/\Delta)$ de anchura $\Delta$; $\Lambda(x/\Delta)$ de base $\Delta$; $\Pi_{2N+1}(n)$.
- Correlación $R_{fg}(x)=\int f(x+x')g^*(x')dx'$. Muestreo $X_s$, $\xi_s$, $\Omega=X_s\xi$.
- **Decisiones tomadas**: Laplace en $f(x)$, $F(s)$, $s=\sigma+j\xi$; Transformada Z con $x(n)$, $X(z)$, $z=re^{j\Omega}$.

**Erratas que se corregirán** (lista completa en `guias_temas/*.md` §5). Las más relevantes:
| Tema | Errata en las diapositivas u hojas | Corrección |
|---|---|---|
| T1 | Hoja Ej. 6: $e^{j\pi n}+1=1$ para $n$ par | vale $2$ |
| T2 | Varias tipográficas (slides 3, 39, 47, 52, 55, 57, 58); hoja Ej. 6.6 | según la guía |
| T5 | Límite $\int_{\infty}$ sin signo; `*` dentro de una integral (hoja) | $-\infty$; producto |
| T6 | Slide 57: signos de $\beta(m)$ y $a(\pm m)$ invertidos | signo opuesto (ver guía) |
| T7 | Slide 28: falta $-j$ en $\frac{d}{d\xi}\frac{1}{a+j\xi}$; slide 58: falta $\frac1{2\pi}$ | $\frac{-j}{(a+j\xi)^2}$; añadir $\frac1{2\pi}$ |
| T8 | $\Pi_{2N+1}(n)=0$ para $n>N$ | $\lvert n\rvert>N$ |
| T9 | Índices de suma ($n$ por $m$, $b(k-m)$, límites $\infty$) | según la guía |
| T10 | Slide 13: suma acumulativa sin $X(0)$ | $\pi X(0)\sum_k\delta(\Omega-2\pi k)$ |
| T11 | Slide 10: $f_{sN}=\xi_m/2\pi$ | $f_{sN}=\xi_m/\pi=2B$ |

---

## §3 Mapa de libros

**Generado por `/mapear-temario todos` el 2026-12-03 · pendiente de aprobación.** La fuente de verdad es `scripts/mapa_libros.yaml`; los índices completos están en `build/indices/<libro>.md`.

Los números entre paréntesis son **páginas del archivo PDF** (no las impresas). Prefijos: *P:* problemas, *S:* soluciones; sin prefijo, teoría.

| Libro (clave) | Offset PDF − impresa | Texto | Notas |
|---|---|---|---|
| Oppenheim, *Signals & Systems* 2.ª ed. (`oppenheim`) | +26 | sí (con ruido de escaneo) | Numeración de problemas = hojas del profesor |
| Gago-Ribas, Vol. ST-I (`gago`) | +14 | sí | **Solo VC**. No trata correlación, DEE, ancho de banda ni muestreo. Sin problemas propuestos |
| Hsu, Schaum 2.ª ed. (`hsu`) | +11 | sí | «Problemas resueltos» + «complementarios con respuesta» |
| Soliman y Srinath (`soliman`) | +14 | **escaneado (OCR)** | Índice reconstruido por OCR de encabezados |
| Soliman, manual de soluciones (`soliman_sol`) | +4 | **escaneado (OCR, inglés)** | Solo para contrastar resultados |

| Tema | Oppenheim | Gago-Ribas | Hsu | Soliman (+ manual) | Excluido |
|---|---|---|---|---|---|
| 01 | 1.0 Introducción (solo motivación) (27–27) | Cap. 1 Introducción (17–32) | Ap. C Repaso de números complejos (354–356) | Ap. A Números complejos (513–519) | Oppenheim 1.1–1.6: señales y sistemas → Temas 2–5 y 8<br>Hsu Ap. A (matrices) y Cap. 7 (espacio de estados): fuera de programa |
| 02 | 1.0–1.2 Señales, energía y potencia, transformaciones, periodicidad, par/impar (27–39)<br>P: Problems cap. 1 (83–99) | Cap. 2 Espacios de señales (33–72)<br>Ap. A Álgebra de espacios (A.5 Hilbert y L2) (349–356) | 1.1–1.2 Señales y su clasificación (12–14)<br>P: Problemas resueltos 1.1–1.20 (señales y clasificación) (23–34) | 1.1–1.5 Clasificación, periodicidad, energía y potencia, transformaciones (15–32)<br>3.2 Representaciones ortogonales de señales (mejor aproximación) (124–128)<br>P: 1.10 Problemas cap. 1 (50–56)<br>S: Soluciones cap. 1 (5–25) | Oppenheim 1.3: exponenciales y sinusoides → Tema 4 (VC) / Tema 8 (VD)<br>Oppenheim 1.4: impulso y escalón → Tema 5 / Tema 8<br>Oppenheim 1.5–1.6: sistemas → Tema 3 |
| 03 | 1.5–1.7 Sistemas, interconexiones y propiedades (64–82)<br>2.1 Suma de convolución (solo la operación) (101–115)<br>2.2–2.3 Integral de convolución y propiedades (solo la operación) (116–141)<br>P: Problems cap. 1 (83–99)<br>P: Problems cap. 2 (163–202) | Cap. 3 Sistemas y operadores (3.7 convolución lineal, periódica y discreta) (73–106)<br>Ap. B Álgebra de operadores (357–362) | 1.5 Sistemas y su clasificación (21–22)<br>P: Problemas resueltos 1.32– (sistemas) (40–45)<br>P: Problemas resueltos 2.1–2.8 (convolución VC) (57–64)<br>Ap. B Propiedades de los SLI (345–353) | 2.1–2.2 Clasificación de sistemas VC (57–68)<br>2.3 SLI y convolución (solo la operación) (69–79)<br>6.4 Convolución periódica (316–318)<br>P: 2.9 Problemas cap. 2 (113–122)<br>S: Soluciones cap. 2 (26–53) | Soliman 2.6 (variables de estado, pp. PDF 92–109): fuera de programa<br>Respuesta al impulso h(x) como caracterización de SLI (Oppenheim 2.2.2, 2.3.4–2.3.8; Hsu 2.3–2.4) → Tema 5<br>Ecuaciones diferenciales y en diferencias (Oppenheim 2.4) → Temas 7, 8 y 10<br>Gago no trata la correlación: se cubre con Oppenheim 1.37, 1.45, 2.66 y Soliman |
| 04 | 1.3.1 Exponenciales y sinusoides complejas VC (40–47)<br>P: Problems cap. 1 (1.9, 1.11, 1.12 y similares sobre sinusoides VC) (83–99) | 5.1–5.3 Señales de partida importantes (121–133) | 1.3 Señales básicas VC (exponenciales y sinusoides) (15–18)<br>P: Problemas resueltos 1.21–1.31 (señales básicas; solo las de VC) (35–39) | 1.6 Señales elementales (exponenciales y sinusoides) (33–46)<br>P: 1.10 Problemas cap. 1 (50–56)<br>S: Soluciones cap. 1 (5–25) | Gago 5.4 (señales bidimensionales, pp. PDF 134–140): fuera de programa<br>Escalón, impulso y rampa (Hsu 1.3, Oppenheim 1.4.2) → Tema 5 |
| 05 | 1.4.2 Escalón e impulso VC (58–63)<br>2.2 Integral de convolución y respuesta al impulso (116–128)<br>2.3 Propiedades de los SLI vía h (129–141)<br>2.5 Funciones singulares (153–162)<br>P: Problems cap. 1 (83–99)<br>P: Problems cap. 2 (163–202) | Cap. 6 Operadores y sistemas lineales. Delta de Dirac (141–156)<br>Cap. 7 Distribuciones (157–176)<br>Ap. C y D Distribuciones mediante sucesiones y propiedades (363–378) | 1.3 Señales básicas VC (escalón, impulso) (15–18)<br>2.2–2.4 Respuesta al impulso, convolución, propiedades y funciones propias VC (49–52)<br>P: Problemas resueltos 1.21–1.31 (señales básicas) (35–39)<br>P: Problemas resueltos 2.1–2.17 (SLI VC y funciones propias) (57–68) | 1.6–1.7 Señales elementales: escalón, rampa, impulso y derivadas (33–47)<br>2.3–2.4 SLI, respuesta al impulso y propiedades (69–82)<br>P: Problemas caps. 1 y 2 (50–56)<br>P: Problemas cap. 2 (113–122)<br>S: Soluciones caps. 1 y 2 (5–53) | Teoría avanzada de distribuciones (topologías, soporte, orden): fuera de programa |
| 06 | 3.0–3.5 Series de Fourier VC (203–236)<br>3.8 Series de Fourier y SLI (252–256)<br>P: Problems cap. 3 (276–309) | Cap. 4 Transformadas y dominios transformados (introducción) (107–120)<br>Cap. 8 Desarrollos en serie de Fourier (177–214) | 5.2 Serie de Fourier de señales periódicas (163–165)<br>P: Problemas resueltos 5.1–5.15 (serie de Fourier) (179–189) | 3.1–3.8 Series de Fourier, Dirichlet, propiedades, entradas periódicas, Gibbs (123–165)<br>P: 3.10 Problemas cap. 3 (166–181)<br>S: Soluciones cap. 3 (54–90) | Oppenheim 3.6–3.7 (DSF VD) → Tema 9<br>Oppenheim 3.10 (filtros RC, pp. PDF 265–269): circuitos, fuera de programa |
| 07 | 4.0–4.7 Transformada de Fourier VC (310–358)<br>2.4.1 Ecuaciones diferenciales lineales (143–146)<br>3.9 Filtrado (257–264)<br>6.0–6.4 Módulo y fase, filtros ideales y no ideales (449–473)<br>P: Problems cap. 4 (360–383) | Cap. 9 Transformada de Fourier (215–278)<br>10.1 Producto de señales en el dominio real (279–280)<br>10.3–10.5 Ventaneado ideal y producto en el dominio espectral (286–299)<br>10.7 Ventaneados reales (309–312) | 5.3–5.7 TF, propiedades, respuesta en frecuencia, filtrado, ancho de banda (166–178)<br>2.5 Sistemas descritos por ecuaciones diferenciales (52–52)<br>P: Problemas resueltos 5.16–5.57 (TF, respuesta en frecuencia, filtrado, ancho de banda) (190–213)<br>P: Problemas resueltos 2.18–2.25 (ecuaciones diferenciales) (69–73) | 4.1–4.3 TF VC y propiedades (182–208)<br>4.4 Aplicaciones (filtrado; la modulación se excluye) (209–222)<br>4.5 Duración y ancho de banda (223–229)<br>2.5 Sistemas descritos por ecuaciones diferenciales (83–91)<br>P: 4.8 Problemas cap. 4 (232–243)<br>S: Soluciones cap. 4 (91–114) | Soliman 4.4: la parte de modulación y multiplexación → fuera de programa (solo filtrado)<br>Gago 10.2 (modulación AM, pp. PDF 281–285) y Oppenheim cap. 8: comunicaciones, fuera de programa<br>Oppenheim 6.5–6.7 (Bode, sistemas de 2.º orden, suspensión; pp. PDF 474–508): fuera de programa<br>Gago no trata la DEE ni el ancho de banda: se cubren con Oppenheim 4.3.7, Hsu 5.7 y Soliman |
| 08 | 1.3.2–1.3.3 Exponenciales y sinusoides VD, periodicidad (47–55)<br>1.4.1 Impulso y escalón VD (56–57)<br>2.1 Suma de convolución (101–115)<br>2.3 Propiedades de los SLI (parte VD) (129–141)<br>2.4.2–2.4.3 Ecuaciones en diferencias y diagramas de bloques (147–152)<br>P: Problems cap. 1 (VD) (83–99)<br>P: Problems cap. 2 (163–202) | — | 1.4 Señales básicas VD (19–20)<br>2.6–2.9 SLI VD: convolución, propiedades, ecuaciones en diferencias (53–56)<br>P: Problemas resueltos 2.26–2.45 (SLI VD y ecuaciones en diferencias) (74–84) | 6.1–6.3 Señales y sistemas en tiempo discreto, convolución (299–315)<br>6.5–6.6 Ecuaciones en diferencias y diagramas de simulación (319–331)<br>6.8 Estabilidad de sistemas discretos (338–340)<br>P: 6.11 Problemas cap. 6 (343–352)<br>S: Soluciones cap. 6 (142–174) | Soliman 6.7 (variables de estado VD, pp. PDF 332–337): fuera de programa<br>Transformada Z y H(z) → Anexo 2<br>Gago (Vol. ST-I) no tiene parte de variable discreta |
| 09 | 3.6–3.7 Series de Fourier VD y propiedades (237–251)<br>3.8 Series de Fourier y SLI (252–256)<br>3.11 Filtros discretos recursivos y no recursivos (270–274)<br>P: Problems cap. 3 (los de VD de la hoja y del cuaderno EJERCICIOS TEMA 9) (276–309) | — | 6.2 Serie de Fourier discreta (220–221)<br>P: Problemas resueltos 6.1–6.10 (serie de Fourier discreta) (235–240) | 7.1–7.2 Serie de Fourier en tiempo discreto (353–364)<br>6.4 Convolución periódica (316–318)<br>P: 7.8 Problemas cap. 7 (los de serie discreta) (395–400)<br>S: Soluciones cap. 7 (175–195) | DFT → Tema 10 |
| 10 | 5.0–5.8 Transformada de Fourier VD (384–424)<br>P: Problems cap. 5 (hoja y cuaderno EJERCICIOS TEMA 10) (426–448) | — | 6.3–6.5 TF VD y respuesta en frecuencia (222–230)<br>6.8 Transformada de Fourier discreta (DFT) (233–234)<br>P: Problemas resueltos 6.11–6.42 (DTFT y respuesta en frecuencia) (241–256)<br>P: Problemas resueltos 6.48– (DFT) (262–273) | 7.3–7.4 Transformada de Fourier en tiempo discreto y propiedades (365–376)<br>9.1–9.5 DFT, propiedades, convolución lineal mediante DFT, FFT (447–463)<br>9.6 Estimación espectral (zero padding, resolución) (464–472)<br>P: 7.8 Problemas cap. 7 (TF VD) (395–400)<br>P: 9.9 Problemas cap. 9 (476–478)<br>S: Soluciones caps. 7 y 9 (175–195)<br>S: Soluciones cap. 9 (223–234) | Algoritmos FFT en detalle más allá de la idea de radix-2 y diseño de filtros FIR/IIR: fuera de programa<br>Transformada Z → Anexo 2 |
| 11 | 7.0–7.4 Muestreo, reconstrucción, aliasing y procesado discreto (540–570)<br>7.5 Muestreo de señales VD (para los problemas 7.15–7.18) (571–580)<br>P: Problems cap. 7 (582–607) | 10.6 Problema de recuperación de una señal (ventaneado espectral) (300–308) | 6.6–6.7 Sinusoides muestreadas y simulación de sistemas VC (231–232)<br>P: Problemas resueltos 5.58–5.60 (teorema de muestreo) (214–216)<br>P: Problemas resueltos 6.43–6.47 (simulación) (257–261) | 7.5 TF de señales VC muestreadas (muestreo, reconstrucción) (377–392)<br>P: 7.8 Problemas cap. 7 (muestreo) (395–400)<br>S: Soluciones cap. 7 (175–195) | Cuantificación, conversores ADC/DAC reales: fuera de programa |
| A1 | 9.0–9.8 Transformada de Laplace bilateral (680–739)<br>P: Problems cap. 9 (747–766) | Cap. 11 Transformada de Laplace (313–348) | 3.1–3.6 Transformada de Laplace (88–98)<br>P: Problemas resueltos 3.1–3.31 (bilateral) (101–116) | 5.1–5.2 Introducción y transformada bilateral (245–248)<br>5.4–5.8 Bilaterales vía unilaterales, propiedades, inversa, aplicaciones (251–282)<br>5.10 Estabilidad en el dominio s (287–289)<br>P: 5.13 Problemas cap. 5 (291–298)<br>S: Soluciones cap. 5 (115–141) | Soliman 5.3 y 5.5 (unilateral) solo como apoyo de propiedades; 5.9 (estado, pp. PDF 283–286): fuera de programa<br>Oppenheim 9.9 (pp. PDF 740–745), Hsu 3.7 y problemas 3.32– (pp. PDF 99–100, 117–124): Laplace unilateral, fuera de programa<br>Oppenheim 9.7.5 Butterworth: filtros analógicos, fuera de programa<br>Inversa por Bromwich o residuos; circuitos RLC; Routh-Hurwitz: fuera de programa |
| A2 | 10.0–10.8 Transformada Z bilateral (767–814)<br>P: Problems cap. 10 (823–841) | — | 4.1–4.6 Transformada Z y sistemas LIT discretos (128–136)<br>P: Problemas resueltos 4.1–4.34 (bilateral) (138–156) | 8.1–8.8 Transformada Z (401–440)<br>P: 8.11 Problemas cap. 8 (441–446)<br>S: Soluciones cap. 8 (196–222) | Oppenheim 10.9 (pp. PDF 815–821), Hsu 4.7 y problemas 4.35– (pp. PDF 137, 157–159): Z unilateral, fuera de programa |
| Ap | 4.6 Tablas TF VC (354–356)<br>5.6 Tablas TF VD (416–418) | Ap. E Demostraciones y desarrollos matemáticos (379–402)<br>Ap. F Señales y funciones de referencia (403–424) | — | — | Soliman cap. 10 (diseño de filtros analógicos y digitales, pp. PDF 479–512) y manual cap. 10 (pp. PDF 235–244): fuera de programa<br>Oppenheim cap. 8 (comunicaciones, pp. PDF 608–679) y cap. 11 (realimentación, pp. PDF 842–): fuera de programa<br>Hsu cap. 7 (espacio de estados, pp. PDF 278–) y Ap. A (matrices): fuera de programa |

**Huecos de cobertura detectados** (las diapositivas faltan y Gago no los trata):
- **Correlación (T3)**: Oppenheim problemas 1.37, 1.45, 2.66 + desarrollo propio con la convención $R_{fg}(x)=\int f(x+x')g^*(x')dx'$.
- **DEE y ancho de banda (T7)**: Oppenheim 4.3.7 (Parseval), Hsu 5.7 y problemas 5.55–5.57, Soliman 4.5 (duración y ancho de banda).
- **Muestreo (T11)**: Oppenheim cap. 7 (principal), Soliman 7.5, Hsu 5.58–5.60; Gago 10.6 como base conceptual del ventaneado espectral.
- **Tema 4 y Anexo 2** sin material del profesor: Gago 5.1–5.3 y Oppenheim 1.3.1 (T4); Oppenheim cap. 10, Hsu cap. 4 y Soliman cap. 8 (A2, más de 100 problemas disponibles).

---

## §4 Arquitectura LaTeX

- `main.tex`: clase `book`; `\input{preambulo}`; portada con licencia CC BY-SA 4.0; `\include{src/temaNN}`, anexos y apéndice.
- `preambulo.tex`: `inputenc` y `fontenc` (o `lualatex` + `fontspec`), `babel[spanish, es-noshorthands]`, `amsmath`, `amssymb`, `mathtools`, `bm`, `tcolorbox` (`most`), `tikz`, `pgfplots`, `booktabs`, `hyperref`, `cleveref`.
  - Entornos con caja: `definicion`, `teorema`, `propiedad`, `demostracion`, `ejemplo`, `nota`.
  - `ejercicio[dificultad]{fuente}` numerado por capítulo.
  - `solucion`: entorno siempre visible (documento único completo con soluciones).
  - Macros: `\sinc`, `\TF`, `\ITF`, `\DSF`, `\rect` (Π), `\tri` (Λ), `\conv`, `\fuente`, `\dif`, `\Re`, `\Im`.
- Archivos de contenido: `src/formulario.tex`, `src/tema01.tex` … `src/tema11.tex`, `src/anexo01_laplace.tex`, `src/anexo02_z.tex`.
- Salida única: `build/SyS_con_soluciones.pdf` (comando en `CLAUDE.md`).

---

## §5 Estructura de cada tema y Prompt Maestro

**Esqueleto** (`.claude/skills/procesar-tema/plantilla_tema.tex`):
1. Objetivos del tema (desde los hitos de la guía).
2. Secciones teóricas en el orden de las diapositivas: motivación → definición → teorema/propiedad + demostración completa → ejemplo resuelto con figura → nota (interpretación, errores, erratas).
3. Resumen de fórmulas.
4. Errores frecuentes.
5. Ejercicios Básico → Medio → Examen, cada uno con `\fuente` y su `solucion`.

**Prompt Maestro**: texto íntegro en `.claude/skills/procesar-tema/prompt_maestro.md`. En resumen: autor de un libro universitario en español; orden y alcance según la guía; notación exclusiva del curso, con traducción de la de los libros; redacción original sin frases de las fuentes; demostraciones paso a paso; erratas corregidas con nota; todos los ejercicios del profesor reformulados + complementos de los libros; resultados en forma cerrada y verificables; resumen y errores frecuentes al final.

---

## §6 Hoja de ruta (paso a paso)

### Fase 0 — Configuración ✅ (pendiente de tu visto bueno)
- [x] `CLAUDE.md`, `PLAN_PROYECTO.md`.
- [x] Skills: `.claude/skills/mapear-temario/`, `procesar-tema/`, `verificar-ejercicios/`; subagente `.claude/agents/revisor-tema.md`.
- [x] `scripts/`: `requirements.txt`, `mapear_indices.py` (con OCR para los escaneados), `extraer_paginas.py`, `sys_helpers.py` (prueba de humo: 11/11 correctas), `verificacion/`.
- [x] `.venv` con pymupdf, sympy, scipy, numpy, matplotlib y pyyaml.
- [ ] **Usuario**: instalar TeX Live: `sudo apt install texlive-latex-extra texlive-lang-spanish texlive-science texlive-pictures latexmk`.
- [ ] **Usuario (opcional)**: añadir `.claude/settings.json` con los permisos propuestos (ver el final de este documento).

### Fase 1 — Mapa de libros
1. [x] `/mapear-temario todos` → índices transcritos en `build/indices/`, offsets, `scripts/mapa_libros.yaml` y §3 con páginas PDF exactas (2026-12-03).
2. [x] Prueba de `extraer_paginas.py` en el Tema 9.
3. [ ] ✔ Revisión del usuario.

### Fase 2 — Esqueleto LaTeX
1. `main.tex`, `preambulo.tex` (§4), `src/*.tex` con solo `\chapter{}` y `src/apendice_tablas.tex` con la estructura de las tablas.
2. Compilar `build/SyS_con_soluciones.pdf` con 0 errores.
3. ✔ Revisión del usuario (aspecto de las cajas, portada).

### Fase 3 — Temas (uno cada vez, en orden 01 → 11, A1, A2)
Para cada tema:
1. `/procesar-tema NN` (recorte → lectura de la guía y las diapositivas → **catálogo de los ejercicios de los libros del tema** en `scripts/catalogo_ejercicios.yaml`, por apartado → redacción → ejercicios elegidos del catálogo).
2. `/verificar-ejercicios NN` (tests SymPy/SciPy + compilación de `SyS_con_soluciones.pdf`).
3. Subagente `revisor-tema` (notación, copia, cobertura) → correcciones.
4. Actualizar §0 → **✔ revisión del usuario** → `cerrado` → siguiente tema.

### Fase 4 — Cierre
1. Índice alfabético, referencias cruzadas y revisión global de la notación (`grep` de `\omega`, `[n]`, etc.).
2. Compilación final: `build/SyS_con_soluciones.pdf`.

---

### Anexo: `.claude/settings.json` propuesto
Claude no puede crear este archivo, porque modifica sus propios permisos. Si lo quieres, créalo tú:
```json
{
  "permissions": {
    "allow": [
      "Bash(.venv/bin/python scripts/*)",
      "Bash(.venv/bin/python -c *)",
      "Bash(latexmk *)",
      "Bash(pdftotext *)",
      "Bash(pdfinfo *)"
    ],
    "deny": [
      "Edit(libros/**)", "Write(libros/**)",
      "Edit(profesor/**)", "Write(profesor/**)"
    ]
  }
}
```
