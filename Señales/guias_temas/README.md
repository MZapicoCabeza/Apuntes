# Guías Maestras de Temas — Señales y Sistemas (Uniovi)

Este directorio contiene las guías estructuradas de cada uno de los **11 temas** del programa oficial de *Señales y Sistemas* (`GCINGD01-2-004`, Grado en Ciencia e Ingeniería de Datos, Universidad de Oviedo) y el **Anexo 1 (Transformada de Laplace)**, construidas a partir del análisis exhaustivo de los 24 PDFs de [profesor/](file:///home/mar-a-zapico/Documentos/SyS/profesor/).

El objetivo de estas guías es servir como **criterio de clasificación y extracción** para recorrer los libros de referencia en [libros/](file:///home/mar-a-zapico/Documentos/SyS/libros/) y decidir con precisión qué teoría, demostraciones y ejercicios pertenecen a cada tema, cuáles corresponden a otro tema y cuáles quedan excluidos del programa.

---

## 1. Mapa General del Temario Oficial

| Bloque | Tema | Archivo guía | Diapositivas en `profesor/` | Ejercicios en `profesor/` | Modalidad / Notas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parte I: Introducción y Análisis General** | **Tema 1:** Introducción a la asignatura | [tema01.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema01.md) | `Tema1.pdf` (13 p.) | `Tema 1- Hoja de ejercicios.pdf` (8 ejs.) | Presencial. Incluye repaso operativo de números complejos. |
| **Parte I** | **Tema 2:** Espacios de funciones (señales) | [tema02.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema02.md) | `Tema2.pdf` (74 p.) | `Tema 2- Hoja de ejercicios.pdf` (14 ejs.) | Presencial. Base de Análisis Funcional (Hilbert, $L^2$, simetrías). |
| **Parte I** | **Tema 3:** Espacios de operadores (sistemas) | [tema03.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema03.md) | `Tema3_jm.pdf` (59 p., faltan slides 19 y 61–71) | `Tema 3- Hoja de ejercicios.pdf` (31 ejs.), `Tema3ActividadesAsincronas.pdf` | Presencial. Convolución como operador (sin respuesta al impulso) + correlación (slides 61–71 omitidas del PDF). |
| **Parte II: Variable Continua (VC)** | **Tema 4:** Señales de partida importantes | [tema04.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema04.md) | *(Sin PDF propio en `profesor/`)* | Ref. explícita a Gago-Ribas Vol. ST-II Ej. 4.5 | **Asíncrono no presencial.** Sigue Gago-Ribas Vol. ST-I Cap. 5 (secciones 5.1–5.3; **excluye 5.4**). |
| **Parte II** | **Tema 5:** Introducción a la teoría de distribuciones | [tema05.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema05.md) | `Tema5.pdf` (43 p.) | `Tema 5- Hoja de ejercicios.pdf` (25 ejs.) | Presencial. Incluye $\delta(x)$, $\delta'(x)$, $\delta''(x)$, $\delta(n)$ y caracterización de SLI vía $h(x)$ / $h(n)$. |
| **Parte II** | **Tema 6:** Señales periódicas: DSF (VC) | [tema06.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema06.md) | `Tema6_jm.pdf` (59 p.) | `Tema 6- Hoja de ejercicios.pdf` (35 ejs. + 4 Vol. ST-II) | Presencial. Ref. Gago-Ribas Cap. 8. |
| **Parte II** | **Tema 7:** Señales aperiódicas: TF (VC) | [tema07.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema07.md) | `Tema7_jm.pdf` (63 p., faltan slides 60–69: DEE y ancho de banda) | `Tema 7- Hoja de ejercicios.pdf` (47 ejs. + 13 Vol. ST-II) | Presencial. Ref. Gago-Ribas Cap. 9. |
| **Parte III: Variable Discreta (VD)** | **Tema 8:** Señales de partida importantes (VD) | [tema08.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema08.md) | `Tema8_jm.pdf` (20 p.) | `Tema 8- Hoja de ejercicios.pdf` (14 ejs.) | **Asíncrono no presencial.** Incluye SLI discretos y ecuaciones en diferencias. |
| **Parte III** | **Tema 9:** Señales periódicas: DSF (VD) | [tema09.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema09.md) | `Tema9_jm.pdf` (24 p.) | `Tema 9- Hoja de ejercicios.pdf` (ref. 32 ejs. Opp. + 3 ST-II), `EJERCICIOS TEMA 9.pdf` (32 ejs.) | Presencial. |
| **Parte III** | **Tema 10:** Señales aperiódicas: TF (VD) | [tema10.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema10.md) | `Tema10_jm.pdf` (47 p.) | `Tema 10- Hoja de ejercicios.pdf` (ref. 45 ejs. Opp. + 3 ST-II), `EJERCICIOS TEMA 10.pdf` (42 ejs.) | Presencial. Incluye **DFT, *zero padding* y FFT**. |
| **Parte IV: Relación VC–VD** | **Tema 11:** Señales y sistemas de VC y VD | [tema11.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/tema11.md) | `Tema11_jm.pdf` (30 p.) | `EJERCICIOS TEMA 11.pdf` (29 ejs.) | Presencial. Muestreo, Nyquist-Shannon, conversores C/D y D/C, SLI equivalente. |
| **Anexos: Variable Compleja** | **Anexo 1:** Transformada de Laplace | [anexo01_laplace.md](file:///home/mar-a-zapico/Documentos/SyS/guias_temas/anexo01_laplace.md) | *(Sin PDF propio en `profesor/`)* | `EJERCICIOS LAPLACE.pdf` (16 ejs.) | 100 % Laplace **bilateral** (Oppenheim Cap. 9). Incluye nota sobre **Anexo 2: Transformada Z**. |

> **Nota sobre los 4 cuadernos `EJERCICIOS *.pdf` de Academia Fourier Online:** Se ha verificado que `EJERCICIOS TEMA 9.pdf`, `EJERCICIOS TEMA 10.pdf`, `EJERCICIOS TEMA 11.pdf` y `EJERCICIOS LAPLACE.pdf` son compilaciones de enunciados de **Oppenheim, Willsky & Nawab (*Signals and Systems*, 2.ª ed.)**, capítulos 3, 5, 7 y 9 respectivamente, que coinciden prácticamente 1 a 1 con las listas propuestas en las hojas de ejercicios oficiales.

---

## 2. Convenciones Matemáticas Unificadas del Profesor

Esta asignatura sigue estrictamente la notación de **E. Gago-Ribas (*Vol. ST-I*)** (con pequeñas variaciones tipográficas en las diapositivas de Jaime Laviada y Carlos Vázquez). Al recabar material de libros (especialmente Oppenheim, Soliman & Srinath y Hsu), **toda fórmula deberá traducirse a estas convenciones**:

| Concepto | Notación oficial del profesor | Notación típica en Oppenheim / otros libros |
| :--- | :--- | :--- |
| **Unidad imaginaria** | $j$ ($j^2 = -1$) | $j$ (en física $i$) |
| **Conjugado complejo** | $z^*$, $f^*(x)$, $x^*(n)$ | $z^*$, $\bar{z}$ |
| **Variable independiente genérica** | $\tau$; señales $a(\tau), b(\tau)$ | — |
| **Variable continua (VC)** | $x \in \mathbb{R}$ ($t$ solo en ejemplos físicos); señales $f(x), g(x), h(x)$ | $t$; $x(t), y(t), h(t)$ |
| **Señal periódica VC y periodo** | $f_0(x) \in \mathcal{P}(X_0)$, periodo $X_0$, pulsación $\xi_0 = \frac{2\pi}{X_0}$ | $\tilde{x}(t)$ o $x(t)$, periodo $T$, $\omega_0 = \frac{2\pi}{T}$ |
| **Pulsación angular continua (TF)** | $\xi$ (rad/ud.), espectro $F(\xi)$ | $\omega$ (rad/s), $X(j\omega)$ o $X(\omega)$ |
| **Variable discreta (VD)** | $n \in \mathbb{Z}$; **paréntesis** $x(n), y(n), h(n)$ (**no** corchetes) | $x[n], y[n], h[n]$ |
| **Señal periódica VD y periodo** | $x_0(n) \in \mathcal{D}(N_0)$, periodo $N_0$, pulsación $\Omega_0 = \frac{2\pi}{N_0}$ | $x[n]$, periodo $N$, $\omega_0 = \frac{2\pi}{N}$ |
| **Pulsación angular discreta (TF VD)** | $\Omega$ (mayúscula), espectro $X(\Omega) \in \mathcal{P}(2\pi)$ | $\omega$, $X(e^{j\omega})$ |
| **Espacios de señales** | $\mathcal{S}(\mathbb{R})$, $\mathcal{P}(X_0)$, $L^2(-\infty,\infty)$, $L^2(X_0)$, $\mathcal{D}(\mathbb{Z})$, $\mathcal{D}(N_0)$ | Rara vez formalizados en Oppenheim/Hsu |
| **Producto escalar** | $\langle a, b \rangle$ lineal en el 1.er argumento, conjugado en el 2.º ($b^*$). Simétrico en distribuciones: $\langle f, D \rangle_s$ (sin conjugar). | — |
| **Integración / suma en un periodo** | $\int_{\langle X_0 \rangle} (\cdot)\,dx$ y $\sum_{n=\langle N_0 \rangle} (\cdot)$ | $\int_{T} (\cdot)\,dt$, $\sum_{n=\langle N \rangle}$ |
| **Función $\operatorname{sinc}$** | **NO normalizada:** $\operatorname{sinc}(u) \equiv \frac{\sin u}{u}$ | Muchos libros usan $\frac{\sin(\pi u)}{\pi u}$ (**¡cuidado!**) |
| **Pulso rectangular y triangular VC** | $\Pi(x) = 1$ en $|x| < 1/2$ ($\Pi(x/\Delta)$ ancho $\Delta$); $\Lambda(x/\Delta)$ triángulo base $\Delta$, altura $1$ (también $T(x/\Delta)$ en Hoja 5) | $\operatorname{rect}$, $\operatorname{tri}$ |
| **Pulso discreto** | $\Pi_{2N+1}(n) = 1$ para $|n| \le N$ (ancho impar $2N+1$) | Definido a trozos |
| **DSF VC (Tema 6)** | $a(m) = \frac{1}{X_0}\int_{\langle X_0 \rangle} f_0(x)e^{-jm\xi_0 x}\,dx$; $f_0(x) \approx \sum_{m=-\infty}^\infty a(m)e^{jm\xi_0 x}$ | Índice $k$ en vez de $m$ |
| **TF VC (Tema 7)** | $F(\xi) = \int_{-\infty}^\infty f(x)e^{-j\xi x}\,dx$; $f(x) \approx \frac{1}{2\pi}\int_{-\infty}^\infty F(\xi)e^{j\xi x}\,d\xi$ (**$1/2\pi$ en síntesis**) | Coincide con Oppenheim ($\xi \leftrightarrow \omega$) |
| **DSF VD (Tema 9)** | $a(m) = \frac{1}{N_0}\sum_{n=\langle N_0 \rangle} x_0(n)e^{-jm\Omega_0 n}$; $x_0(n) = \sum_{m=\langle N_0 \rangle} a(m)e^{jm\Omega_0 n}$ (**$1/N_0$ en análisis**) | Coincide con Oppenheim |
| **TF VD (Tema 10)** | $X(\Omega) = \sum_{n=-\infty}^\infty x(n)e^{-j\Omega n}$; $x(n) = \frac{1}{2\pi}\int_{\langle 2\pi \rangle} X(\Omega)e^{j\Omega n}\,d\Omega$ (**$1/2\pi$ en síntesis**) | Coincide con Oppenheim |
| **DFT (Tema 10)** | $X_d(m) = \sum_{n=0}^{N-1} x(n)e^{-jm\Omega_0 n}$; $x(n) = \frac{1}{N}\sum_{m=0}^{N-1} X_d(m)e^{jm\Omega_0 n}$ (**$1/N$ en síntesis**) | Estándar Matlab/NumPy |
| **Muestreo (Tema 11)** | Paso $X_s$, frecuencia $f_s = 1/X_s$, pulsación $\xi_s = \frac{2\pi}{X_s}$, relación $\Omega = X_s \xi$ | $T$, $\omega_s = 2\pi/T$, $\omega_d = \omega_c T$ |
| **Correlación cruzada (Temas 3, 5, 7)** | $R_{fg}(x) = \int_{-\infty}^\infty f(x+x')g^*(x')\,dx'$ | Atención al signo $+x'$ y conjugado en $g^*$ |

---

## 3. Reglas de Clasificación Rápida entre Temas (Fronteras Críticas)

Al revisar los libros de [libros/](file:///home/mar-a-zapico/Documentos/SyS/libros/), los capítulos de los textos clásicos (Oppenheim, Soliman, Hsu) **no** coinciden 1 a 1 con el orden de esta asignatura. Usa estas fronteras críticas para clasificar correctamente cada sección o ejercicio:

1. **¿Números complejos / Euler / De Moivre?** → **Tema 1**.
2. **¿Espacios vectoriales, Hilbert, $L^2$, normas, energía/potencia, periodicidad, simetrías par/impar/hermítica, transformaciones $f(ax+b)$?** → **Tema 2** (si es general o VC); las transformaciones y energía específicas de secuencias discretas se consolidan en **Tema 8**.
3. **¿Propiedades de sistemas (linealidad, invarianza, memoria, invertibilidad, causalidad, BIBO), interconexiones, operador convolución puro y correlación?** → **Tema 3**.
4. **¿Sinusoides, fasores y exponenciales reales/complejas en VC?** → **Tema 4** (excluir ondas 2D).
5. **¿Delta de Dirac $\delta(x)$, $\delta'(x)$, $\delta''(x)$, escalón $u(x)$, signo $\operatorname{sgn}(x)$, teoría de distribuciones Y caracterización de SLI por respuesta al impulso $h(x)$ / $h(n)$?** → **Tema 5** (¡en Oppenheim esto está repartido entre Cap. 1 y Cap. 2!).
6. **¿Series de Fourier en VC, Gibbs, Dirichlet, Parseval, suma de Poisson, respuesta de SLI a periódicas VC?** → **Tema 6**.
7. **¿Transformada de Fourier en VC, TF de distribuciones/periódicas, $H(\xi)$, filtros ideales, transformada de Hilbert, densidad espectral de energía, ancho de banda, teorema de Benedicks?** → **Tema 7**.
8. **¿Señales discretas básicas ($\delta(n), u(n), \Pi_{2N+1}(n)$, periodicidad de $e^{j\Omega_0 n}$), diezmado/relleno con ceros, suma de convolución, SLI discretos y ecuaciones en diferencias en el dominio del tiempo?** → **Tema 8**.
9. **¿DSF de variable discreta (DTFS/DFS), periodicidad de $a(m)$, autodualidad, primera diferencia, convolución periódica, SLI discretos ante entradas periódicas?** → **Tema 9**.
10. **¿TF de variable discreta (DTFT), dualidad con DSF VC, fracciones parciales en $e^{-j\Omega}$ para ecuaciones en diferencias, DFT, *zero padding* y FFT?** → **Tema 10**.
11. **¿Muestreo ideal, Nyquist-Shannon, aliasing, filtro antialiasing, reconstrucción Whittaker-Shannon / ZOH / FOH, relación DTFT–TF, frecuencias FFT, procesamiento discreto de señales continuas ($H_c(\xi)=H_d(\xi X_s)\Pi(\xi/\xi_s)$)?** → **Tema 11** (excluir cuantificación y hardware ADC/DAC).
12. **¿Transformada de Laplace bilateral, plano $s$, polos/ceros, ROC, fracciones simples, estabilidad/causalidad en plano $s$, diagramas de bloques con integradores $1/s$?** → **Anexo 1** (excluir Laplace unilateral con C.I. y circuitos RLC avanzados).
