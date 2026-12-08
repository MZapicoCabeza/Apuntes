# Guía del Tema 8: Señales de Partida Importantes en Variable Discreta

## 1. Ficha del Tema
- **Bloque:** Parte III — Señales y Sistemas de Variable Discreta.
- **Título oficial:** *Señales de partida importantes en variable discreta* (Tema 8).
- **Profesor / Autor en diapositivas:** Jaime Laviada (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** **Asíncrono no presencial** (indicado explícitamente en [Tema7_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema7_jm.pdf) pág. 56: *"Diapositivas Tema 8: Señales de partida importantes. Este tema no se verá en clases presenciales"*).
- **Archivos en `profesor/`:**
  - [Tema8_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema8_jm.pdf) (20 páginas, numeradas `1/20` a `20/20`).
  - [Tema 8- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%208-%20Hoja%20de%20ejercicios.pdf) (7 páginas, **14 ejercicios** exhaustivos adaptados de Oppenheim 2.ª ed., Cap. 2).

---

## 2. Propósito y Rol en la Asignatura
Abre la **Parte III (Señales y Sistemas de Variable Discreta)** consolidando y especializando para secuencias $x(n)$ todo el aparataje de la Parte I y del Tema 5: espacios $\mathcal{D}(\mathbb{Z})$ y $\mathcal{D}(N_0)$, energía/potencia discreta, convolución discreta aperiódica y periódica, transformaciones específicas de variable discreta (**diezmado** y **relleno con ceros**, con regla de orden seguro), señales básicas ($\delta(n), u(n), \Pi_{2N+1}(n)$), la **condición crítica de periodicidad de $e^{j\Omega_0 n}$** ($\Omega_0/(2\pi) \in \mathbb{Q}$), caracterización de SLI discretos por $h(n)$ y —de forma destacada en la hoja de ejercicios— **ecuaciones en diferencias lineales con coeficientes constantes y condición de reposo inicial**.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas + refuerzo de Hoja 8)
1. **Introducción** *(slide 3/20)*
   - Señales de variable discreta (secuencias naturales o muestreadas con paso $T_s$).
2. **Señales** *(slides 4–10/20)*
   - *Espacios de señal:* $\mathcal{D}(\mathbb{Z})$ y $\mathcal{D}(N_0)$, producto escalar, norma y métrica.
   - *Operaciones sobre señales de VD:* energía, potencia media, energía por periodo; convolución discreta aperiódica y periódica (conmutativa, asociativa, distributiva).
   - *Transformaciones de señales de VD:* desplazamiento $x(n-n_0)$, reflexión $x(-n)$, **diezmado** $x(pn)$, **relleno con ceros** $x(n/p)$, y **orden óptimo de operaciones** en transformaciones compuestas (ejemplo $x(3-2n)$: dejar diezmado/relleno con ceros al final).
3. **Principales Señales de Variable Discreta** *(slides 11–16/20)*
   - *Aperiódicas:* impulso unitario discreto $\delta(n)$ (identidad de convolución), escalón unitario $u(n)$ (acumulador), pulso discreto centrado $\Pi_{2N+1}(n)$ (suma móvil).
   - *Periódicas:* definición $x_0(n)=x_0(n+N_0)$ ($N_0\in\mathbb{Z}^+$), **condición de periodicidad de la exponencial compleja** $e^{j\Omega_0 n}$ ($\frac{\Omega_0}{2\pi} \in \mathbb{Q} \iff N_0 = \frac{2\pi k}{\Omega_0} \in \mathbb{Z}^+$) y ejercicio con 5 señales (slide 16/20).
4. **Sistemas en Variable Discreta** *(slides 17–20/20)*
   - Operador $\mathbf{F}$ y propiedades generales.
   - Sistemas lineales: $y(n) = \sum_{n'=-\infty}^\infty x(n')h(n; n')$ con $h(n;n') = \mathbf{F}(\delta(n-n'))$.
   - SLI discretos: $y(n) = x(n)*h(n)$ y las 4 caracterizaciones vía $h(n)$ (sin memoria, causal, invertible, estable BIBO) + ejercicio de demostración (slide 20/20).
5. **Subapartado imprescindible impulsado por la Hoja de Ejercicios (5 de 14 ejs.):**
   - **Ecuaciones en diferencias lineales con coeficientes constantes** (recursión directa para obtener $h(n)$, solución homogénea + particular, **condición de reposo inicial** y su impacto en linealidad/invarianza/causalidad, cascadas y funciones singulares discretas $\delta^{(k)}(n), u_{-k}(n)$).

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Espacios y energía/potencia:**
  - $\langle x, y \rangle = \sum_{n=-\infty}^\infty x(n)y^*(n)$ en $\mathcal{D}(\mathbb{Z})$; $\quad \langle x_0, y_0 \rangle = \sum_{n=\langle N_0 \rangle} x_0(n)y_0^*(n)$ en $\mathcal{D}(N_0)$.
  - $E[x(n)] = \sum_{n=-\infty}^\infty |x(n)|^2$; $\quad \langle P[x(n)] \rangle = \lim_{N\to\infty}\frac{1}{2N+1}\sum_{n=-N}^N |x(n)|^2$; $\quad \langle P[x_0(n)] \rangle = \frac{1}{N_0}\sum_{n=\langle N_0 \rangle} |x_0(n)|^2 = \frac{E_0[x_0]}{N_0}$.
- **Convolución discreta:**
  $$c(n) = \sum_{m=-\infty}^\infty x(m)y(n-m), \qquad c_0(n) = \sum_{m=\langle N_0 \rangle} x_0(m)y_0(n-m).$$
- **Señales discretas básicas y sus efectos bajo convolución:**
  - $\delta(n) = \begin{cases} 1 & n=0 \\ 0 & n\neq 0 \end{cases} \implies x(n)*\delta(n-n_0) = x(n-n_0)$ (retardo/identidad).
  - $u(n) = \begin{cases} 1 & n\ge 0 \\ 0 & n<0 \end{cases} \implies x(n)*u(n-n_0) = \sum_{m=-\infty}^{n-n_0} x(m)$ (acumulador).
  - $\Pi_{2N+1}(n) = \begin{cases} 1 & |n|\le N \\ 0 & |n|>N \end{cases} \implies x(n)*\Pi_{2N+1}(n-n_0) = \sum_{m=n-n_0-N}^{n-n_0+N} x(m)$ (suma parcial).
- **Periodicidad de $e^{j\Omega_0 n}$:**
  $$e^{j\Omega_0(n+N_0)} = e^{j\Omega_0 n} \iff \Omega_0 N_0 = 2\pi k \iff \frac{\Omega_0}{2\pi} = \frac{k}{N_0} \in \mathbb{Q} \quad (k, N_0 \in \mathbb{Z}, N_0 > 0).$$
  El periodo fundamental es el menor $N_0 \in \mathbb{Z}^+$ (fracción irreducible $k/N_0$).
- **Caracterización de SLI discretos vía $h(n)$:**
  - Sin memoria $\iff h(n) = K\delta(n)$.
  - Causal $\iff h(n) = 0, \; \forall n < 0$.
  - Invertible $\implies \exists h^{-1}(n)$ tal que $h(n)*h^{-1}(n) = \delta(n)$.
  - Estable BIBO $\iff \sum_{n=-\infty}^\infty |h(n)| < \infty$ (necesidad demostrada con $x(n) = h^*(-n)/|h(-n)|$).

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Notación:** paréntesis $x(n)$ (nunca $x[n]$); frecuencia discreta $\Omega_0$; espacios $\mathcal{D}(\mathbb{Z})$ y $\mathcal{D}(N_0)$; pulso discreto centrado de longitud impar $\Pi_{2N+1}(n)$; operador $\mathbf{F}$.
- **Erratas detectadas en `Tema8_jm.pdf`:**
  1. Slide 5/20: el sumatorio de potencia media infinita tiene límite inferior `$n=N$` en lugar de `$n=-N$`, y el texto dice `$x_0(x)$` en vez de `$x_0(n)$`.
  2. Slide 13/20: define $\Pi_{2N+1}(n)=0$ para `$n>N$` en vez de `$|n|>N$` (la gráfica de $\Pi_5(n)$ confirma que es simétrica en $[-2, 2]$).

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Calcular normas, energía, potencia media y transformaciones compuestas (desplazamiento, reflexión, diezmado y relleno con ceros en el orden correcto) para cualquier secuencia.
- [ ] Determinar si una exponencial compleja o combinación de sinusoides discretas es periódica y calcular su periodo fundamental $N_0$ (y entender el contraste con VC).
- [ ] Calcular sumas de convolución (aperiódicas y periódicas) con series geométricas finitas/infinitas y derivación de series ($\sum n\alpha^{n-1} = (1-\alpha)^{-2}$).
- [ ] Demostrar las 4 caracterizaciones de SLI discretos en función de $h(n)$, incluyendo la prueba de **necesidad** de $\sum |h(n)| < \infty$ para estabilidad BIBO.
- [ ] Resolver ecuaciones en diferencias lineales con coeficientes constantes por recursión directa y por método homogénea + particular, justificando el papel de la **condición de reposo inicial** frente a condiciones fijas ($y(0)=0$).
- [ ] Analizar cascadas, deconvoluciones finitas, sistemas inversos discretos y funciones singulares discretas ($\delta^{(k)}(n), u_{-k}(n)$).

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema8_jm.pdf`)
- *Slide 16/20:* Periodicidad y periodo fundamental de 5 señales: $e^{j2\pi n}$ ($N_0=1$), $e^{j\pi n}$ ($N_0=2$), $e^{j0{,}2n}$ (aperiódica), $e^{j0{,}18\pi n}$ ($N_0=100$), $\cos(\frac{2}{5}2\pi n)+\sin(\frac{2}{3}2\pi n)$ ($N_0=15$).
- *Slide 20/20:* Demostración de las 4 propiedades de SLI en términos de $h(n)$.

### Hoja de ejercicios (`Tema 8- Hoja de ejercicios.pdf`, 14 ejercicios — Oppenheim 2.ª ed. Cap. 2)
- **Sistemas lineales variantes, cascadas y deconvolución (Ejs. 1, 2, 6, 12):**
  - *Ej. 1 (Opp. 2.7):* Sistema lineal no invariante $y(n)=\sum x(m)p(n-2m)$.
  - *Ej. 2 (Opp. 2.13):* Sistema inverso de $h(n)=(1/5)^n u(n)$ $\implies h^{-1}(n)=\delta(n)-\frac{1}{5}\delta(n-1)$.
  - *Ej. 6 (Opp. 2.24, gráfico):* Cascada $h_1 \to h_2 \to h_2$ con $h_2=\delta(n)+\delta(n-1)$ y $h_{\text{total}}$ gráfica de soporte $[0,6]$ $\to$ deconvolución para hallar $h_1(n)$.
  - *Ej. 12 (Opp. 2.51):* Fallo de conmutatividad en cascada con sistema variante ($nw(n)$) o no lineal ($w(n)+2$).
- **Causalidad, estabilidad BIBO y respuesta al escalón (Ejs. 3, 7, 11, 13):**
  - *Ej. 3 (Opp. 2.15)* y *Ej. 7 (Opp. 2.28):* Clasificación de causalidad y estabilidad de 9 respuestas al impulso (causales, anticausales $3^n u(-n+10)$, $5^n u(3-n)$, $n(1/3)^n u(n-1)$, etc.).
  - *Ej. 11 (Opp. 2.49):* Demostración rigurosa de necesidad de la sumabilidad absoluta para BIBO.
  - *Ej. 13 (Opp. 2.52):* Respuesta al escalón de $h(n)=(n+1)\alpha^n u(n)$ ($|\alpha|<1$).
- **Ecuaciones en diferencias y reposo inicial (Ejs. 4, 5, 8, 9, 10):**
  - *Ej. 4 (Opp. 2.18):* $y(n)=\frac{1}{4}y(n-1)+x(n)$ ante $\delta(n-1)$.
  - *Ej. 5 (Opp. 2.19):* Cascada de dos sistemas de 1.er orden equivalente a una ecuación de 2.º orden.
  - *Ej. 8 (Opp. 2.30):* $y(n)+2y(n-1)=x(n)$ con reposo inicial (recursión para $h(n)$).
  - *Ej. 9 (Opp. 2.32):* Solución homogénea + particular de $y(n)-\frac{1}{2}y(n-1)=(1/3)^n u(n)$.
  - *Ej. 10 (Opp. 2.36):* Contraste entre reposo inicial (linealidad/causalidad) vs condición fija $y(0)=0$ (pérdida de causalidad/linealidad).
- **Funciones singulares discretas (Ej. 14 — Opp. 2.70):** Convoluciones reiteradas $\delta^{(k)}(n)$ (diferencias finitas de orden $k$, fórmula binomial) y $u_{-k}(n)$ (acumulaciones reiteradas) por inducción.

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 8
- **Señales de variable discreta:** secuencias, energía/potencia discreta, transformaciones (desplazamiento, reflexión, diezmado y relleno con ceros), señales básicas ($\delta(n), u(n), \Pi_{2N+1}(n)$, exponenciales reales y complejas discretas) y **periodicidad de $e^{j\Omega_0 n}$**.
- **Sistemas y SLI discretos en el dominio real/temporal:** suma de convolución lineal y periódica, propiedades de SLI vía $h(n)$ (con demostración completa de BIBO), sistemas inversos y deconvolución.
- **Ecuaciones en diferencias lineales con coeficientes constantes:** obtención recursiva de $h(n)$, método homogénea + particular, condición de reposo inicial y diagramas de bloques básicos (retardos, sumadores, ganancias).
- **Correspondencia esperada en libros:**
  - *Oppenheim (2.ª ed.):* Secciones **1.3.2–1.3.3** (exponenciales discretas y periodicidad), **1.4.1** ($\delta[n], u[n]$), **2.1** (suma de convolución), **2.3** (propiedades de SLI discretos) y **2.4.2** (ecuaciones en diferencias lineales).
  - *Soliman & Srinath / Hsu:* Capítulos de señales discretas, convolución discreta, SLI discretos y ecuaciones en diferencias.
  - *Gago-Ribas (Vol. ST-I):* Secciones correspondientes a la introducción de la Parte de Variable Discreta (paralelo a Temas 2–5 en VD).

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 8? | Tema correcto |
| :--- | :--- | :--- |
| DSF discreta (DTFS / DFS) y respuesta de SLI a entradas periódicas discretas | Constituyen el tema siguiente. | **Tema 9** |
| DTFT, respuesta en frecuencia $H(\Omega)$, fracciones parciales en $e^{-j\Omega}$ y DFT/FFT | Pertenecen al Tema 10. | **Tema 10** |
| Muestreo, Nyquist-Shannon, aliasing y relación $\Omega = X_s \xi$ | Se estudia al relacionar VC y VD en la Parte IV. | **Tema 11** |
| Transformada Z y función de transferencia $H(z)$ | Pertenecen al Anexo 2. | **Anexo 2** |
