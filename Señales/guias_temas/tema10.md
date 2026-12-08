# Guía del Tema 10: Señales Aperiódicas — La Transformada de Fourier de Variable Discreta (DTFT + DFT/FFT)

## 1. Ficha del Tema
- **Bloque:** Parte III — Señales y Sistemas de Variable Discreta.
- **Título oficial:** *La Transformada de Fourier de Señales de Variable Discreta* (Tema 10).
- **Profesor / Autor en diapositivas:** Jaime Laviada (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** Presencial (+ Hoja de Ejercicios Tema 10, vídeo FFT y material de fracciones parciales en pág. 45).
- **Archivos en `profesor/`:**
  - [Tema10_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema10_jm.pdf) (47 páginas físicas: slides `1/48` a `44/48` + pág. 45 Actividades Asíncronas + págs. 46–47 Apéndice `48/48`).
  - [Tema 10- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%2010-%20Hoja%20de%20ejercicios.pdf) (1 página —con errata en el encabezado que dice *"Chapter 9: Worksheet"*—, lista de **45 problemas de Oppenheim 2.ª ed. Cap. 5** + **3 de Gago-Ribas Vol. ST-II**: 4.15, 4.21, 4.32).
  - [EJERCICIOS TEMA 10.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/EJERCICIOS%20TEMA%2010.pdf) (20 páginas, cuaderno externo de Academia Fourier Online con **42 de esos ejercicios de Oppenheim Cap. 5**).

---

## 2. Propósito y Rol en la Asignatura
Completa el análisis de Fourier en variable discreta generalizando el DSF (Tema 9) mediante el paso al límite $N_0 \to \infty$ a **señales aperiódicas** $x(n) \in \mathcal{D}(\mathbb{Z})$, obteniendo un espectro **continuo y $2\pi$-periódico** $X(\Omega) \in \mathcal{P}(2\pi)$ (exactamente **dual** al DSF continuo del Tema 6). Extiende la TF a distribuciones y señales periódicas, aplica $H(\Omega)$ y la **descomposición en fracciones parciales en $e^{-j\Omega}$** para resolver SLI y ecuaciones en diferencias discretas, e introduce el puente computacional fundamental: **Transformada Discreta de Fourier (DFT)**, interpolación espectral por núcleo de Dirichlet, ***zero padding*** y **Transformada Rápida de Fourier (FFT)** con convolución rápida.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slide 3/48)*
   - Motivación, papel de las distribuciones para señales periódicas y nota terminológica (el curso prefiere *TF de señales de VD* en lugar de *DTFT* porque la variable discreta no siempre es tiempo).
2. **Ecuaciones de Análisis y Síntesis** *(slides 4–10/48)*
   - Derivación como límite del DSF discreto ($N_0 \to \infty$, integral de Riemann en $(0, 2\pi)$).
   - Ecuaciones de análisis y síntesis; interpretación como operador $\mathbf{TF}: \mathcal{D}(\mathbb{Z}) \leftrightarrow \mathcal{P}(2\pi)$ con base $\phi(n;\Omega) = e^{j\Omega n}$.
   - **Dualidad exacta con el DSF de variable continua** (periodo $X_0 = 2\pi$).
3. **Criterios de Convergencia** *(slides 11–12/48 + Apéndice pág. 47)*
   - *Criterio 1 ($x \in \ell^2$):* cuadrado sumable $\implies$ convergencia en norma $L^2$.
   - *Criterio 2 ($x \in \ell^1$):* absolutamente sumable $\implies |X(\Omega)| < \infty$, inversión exacta y continuidad de $X(\Omega)$ (demostrado en Apéndice con desigualdad triangular + Fubini-Tonelli).
   - *Corolario:* todo SLI discreto estable BIBO posee una respuesta en frecuencia $H(\Omega)$ existente y continua.
4. **Propiedades** *(slides 13–15/48)*
   - Tabla completa de propiedades (periodicidad $2\pi$, desplazamiento, modulación, relleno con ceros $x(n/p) \leftrightarrow X(p\Omega)$, convolución aperiódica, producto $\leftrightarrow$ **convolución periódica en $\Omega$**, primera diferencia, suma acumulativa, producto por $n$ / diferenciación en $\Omega$).
   - **Teorema de Parseval-Plancherel** y simetrías.
   - Ejemplo gráfico de convolución periódica en frecuencia (producto de dos $\operatorname{sinc}$ discretas).
5. **Pares Transformados de Algunas Señales de Variable Discreta** *(slides 16–30/48)*
   - *Par I:* $e^{j\Omega_0 n}$, $1$ y ortogonalidad distribucional de la base $\sum e^{j(\Omega'-\Omega)n} = 2\pi\delta_o(\Omega-\Omega')$.
   - *Par II:* $\frac{\Delta}{2\pi}\operatorname{sinc}(n\frac{\Delta}{2}) \leftrightarrow \Pi_{0,\Delta}(\Omega)$ por dualidad + ejercicios de ortogonalidad y caso $\Delta > 2\pi$ (aliasing espectral).
   - *Par III:* Pulso discreto $\Pi_{2N+1}(n) \leftrightarrow \frac{\sin[(N+1/2)\Omega]}{\sin(\Omega/2)}$ y **función de Dirichlet** $D_N(\Omega)$.
   - *Par IV:* $a^n u(n) \leftrightarrow \frac{1}{1-ae^{-j\Omega}}$ ($|a|<1$) + ejercicios de filtrado ($a=0{,}7, -0{,}7, 0{,}7j$) y $a^{|n|}$.
   - *Par V:* Escalón $u(n) \leftrightarrow \frac{1}{1-e^{-j\Omega}} + \pi\sum_k \delta(\Omega - 2\pi k)$ (demostración completa en 2 pasos).
   - *Par VI:* Señal periódica general $x_o(n) \leftrightarrow 2\pi\sum_{m=-\infty}^\infty a(m)\delta(\Omega - m\Omega_0)$ (demostrado).
   - Tablas resumen de pares aperiódicos (slide 29) y periódicos (slide 30).
6. **Transformada de Fourier y los SLI de Variable Discreta** *(slides 31–32/48)*
   - $Y(\Omega) = X(\Omega)H(\Omega)$ + ejercicio completo con diagrama de bloques realimentado de 2.º orden (ecuación en diferencias $\to H(\Omega) \to$ fracciones simples en $e^{-j\Omega} \to h(n)$ y $y(n)$ con polo doble).
7. **Transformada Discreta de Fourier (DFT) y FFT** *(slides 33–44/48)*
   - *Relación entre DSF y TF de VD:* $a(m) = \frac{1}{N_0}X(m\Omega_0)$ (muestreo del espectro).
   - *Definición de DFT / IDFT:* $X_d(m) = \sum_{n=0}^{N-1} x(n)e^{-jm\Omega_0 n} = X(m\Omega_0)$ y $x(n) = \frac{1}{N}\sum_{m=0}^{N-1} X_d(m)e^{jm\Omega_0 n}$; tabla de convenciones en software/libros.
   - *Interpolación perfecta del espectro* mediante núcleo de Dirichlet (longitud impar $N=2M+1$).
   - ***Zero padding*** (I–III): añadir $M$ ceros aumenta la densidad de muestreo del espectro ($N'=N+M$), **no** la resolución frecuencial real; esquema eficiente de interpolación **DFT + *zero padding* + IDFT**.
   - *FFT:* reducción de complejidad $O(N^2) \to O(N\log N)$ (potencias de $2$); convolución periódica rápida y ejercicio de **convolución aperiódica (lineal) mediante FFT** ($N \ge L_1 + L_2 - 1$).
8. **Apéndice** *(pág. 47, slide 48/48)*
   - Demostración del Criterio 2 de convergencia mediante Fubini-Tonelli.

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Ecuaciones de análisis y síntesis de la TF en VD:**
  $$X(\Omega) = \sum_{n=-\infty}^{\infty} x(n)e^{-j\Omega n}, \qquad x(n) = \frac{1}{2\pi}\int_{\langle 2\pi \rangle} X(\Omega)e^{j\Omega n}\,d\Omega, \qquad X(\Omega)=X(\Omega+2\pi).$$
- **Dualidad exacta con el DSF en VC (Tema 6, periodo $X_0 = 2\pi$):**
  $$x(-n) = \mathbf{DSF}_{\text{VC}}(X(\Omega)), \qquad X(\Omega) = \mathbf{DSF}_{\text{VC}}^{-1}(x(-n)).$$
- **Propiedades clave (con errata del PDF ya corregida):**
  - Desplazamiento: $x(n-n_0) \leftrightarrow X(\Omega)e^{-j\Omega n_0}$; Modulación exponencial: $x(n)e^{j\Omega_0 n} \leftrightarrow X(\Omega-\Omega_0)$.
  - Relleno con ceros: $x(n/p) \leftrightarrow X(p\Omega)$.
  - Convolución lineal: $x(n)*y(n) \leftrightarrow X(\Omega)Y(\Omega)$.
  - **Producto (modulación):** $x(n)y(n) \leftrightarrow \frac{1}{2\pi}\int_{\langle 2\pi \rangle} X(\theta)Y(\Omega-\theta)\,d\theta$ (**convolución periódica en $\Omega$**).
  - Primera diferencia: $x(n)-x(n-1) \leftrightarrow (1-e^{-j\Omega})X(\Omega)$.
  - **Suma acumulativa:** $\sum_{k=-\infty}^n x(k) \leftrightarrow \frac{1}{1-e^{-j\Omega}}X(\Omega) + \pi X(0)\sum_{k=-\infty}^\infty \delta(\Omega - 2\pi k)$.
  - Diferenciación en frecuencia: $nx(n) \leftrightarrow j\frac{dX(\Omega)}{d\Omega}$.
  - **Parseval-Plancherel:** $\langle x, y \rangle = \frac{1}{2\pi}\langle X, Y \rangle$; $\quad E[x(n)] = \sum_{n=-\infty}^\infty |x(n)|^2 = \frac{1}{2\pi}\int_{\langle 2\pi \rangle} |X(\Omega)|^2\,d\Omega$.
- **Pares transformados esenciales ($\operatorname{sinc}(u)=\frac{\sin u}{u}$):**
  - $\delta(n-n_0) \leftrightarrow e^{-j\Omega n_0}$; $\quad u(n) \leftrightarrow \frac{1}{1-e^{-j\Omega}} + \pi\sum_k \delta(\Omega-2\pi k)$.
  - $e^{j\Omega_0 n} \leftrightarrow 2\pi\sum_m \delta(\Omega-\Omega_0+2\pi m)$; $\quad \frac{\Delta}{2\pi}\operatorname{sinc}(n\frac{\Delta}{2}) \leftrightarrow \Pi_{0,\Delta}(\Omega)$ ($\Delta < 2\pi$).
  - $\Pi_{2N+1}(n) \leftrightarrow \frac{\sin[(N+1/2)\Omega]}{\sin(\Omega/2)}$; $\quad a^n u(n) \leftrightarrow \frac{1}{1-ae^{-j\Omega}}$ ($|a|<1$); $\quad \frac{(n+p-1)!}{n!(p-1)!}a^n u(n) \leftrightarrow \frac{1}{(1-ae^{-j\Omega})^p}$.
  - $x_o(n) \leftrightarrow 2\pi\sum_{m=-\infty}^\infty a(m)\delta(\Omega - m\Omega_0)$; $\quad \delta_o(n) \leftrightarrow \frac{2\pi}{N_0}\sum_{m=-\infty}^\infty \delta(\Omega - m\Omega_0)$.
- **DFT ($\Omega_0 = \frac{2\pi}{N}$):**
  $$X_d(m) = \sum_{n=0}^{N-1} x(n)e^{-jm\Omega_0 n} = X(m\Omega_0), \qquad x(n) = \frac{1}{N}\sum_{m=0}^{N-1} X_d(m)e^{jm\Omega_0 n}.$$

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Notación:** $x(n) \in \mathcal{D}(\mathbb{Z})$, $X(\Omega) \in \mathcal{P}(2\pi)$ (no $X(e^{j\omega})$), $\operatorname{sinc}(u)=\sin(u)/u$, factor $\frac{1}{2\pi}$ en síntesis de TF VD y factor $\frac{1}{N}$ en síntesis de DFT.
- **Erratas detectadas en `Tema10_jm.pdf` y Hoja 10 (¡corregir obligatoriamente en el libro!):**
  1. **Slide 13/48 (CRÍTICA — propiedad de suma acumulativa):** omite el factor **$X(0)$** delante de $\pi\sum_{k=-\infty}^\infty \delta(\Omega - 2\pi k)$.
  2. Slide 11/48 y Apéndice pág. 47: desajuste de índice de sumación (`$m=-\infty$` con `$x(n)$` en slide 11; `$x(n)$` por `$x(m)$` en pág. 47).
  3. Slide 36/48: en la ecuación de síntesis de la DFT pone `$n=0$` en vez de `$m=0$`.
  4. Erratas menores en gráficas/tablas: ejes rotulados `$n$` en vez de `$\Omega$` (slides 15 y 28); pico de $\Pi_{2N+1}$ rotulado `$N$` en vez de `$2N+1$` (slide 21); límites inferiores `$m=\infty$` en tabla slide 30.
  5. `Tema 10- Hoja de ejercicios.pdf`: título erróneo *"Chapter 9: Worksheet"* (debe ser Tema 10).

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Derivar la TF de VD desde el DSF discreto ($N_0 \to \infty$), justificar su periodicidad $2\pi$ y explotar la dualidad exacta con el DSF en VC (Tema 6).
- [ ] Aplicar los criterios de convergencia ($\ell^1, \ell^2$) y demostrar la continuidad e invertibilidad bajo $\ell^1$ (Fubini-Tonelli).
- [ ] Calcular TF directas e inversas usando propiedades (atención especial a la **convolución periódica en frecuencia** y el solapamiento en $\pm\pi$, suma acumulativa con $X(0)$, diferenciación en $\Omega$ y Parseval).
- [ ] Evaluar $X(0)$, $X(\pi)$, $\int_{-\pi}^\pi X(\Omega)\,d\Omega = 2\pi x(0)$, energía y retardo medio sin hallar explícitamente $X(\Omega)$.
- [ ] Obtener $H(\Omega)$ desde diagramas de bloques o ecuaciones en diferencias, descomponer en **fracciones parciales en $e^{-j\Omega}$** (polos simples y múltiples) y hallar $h(n)$ y $y(n)$.
- [ ] Relacionar con claridad **DSF discreto, TF de VD (DTFT) y DFT** ($X_d(m) = X(m\Omega_0) = N a(m)$), explicar el papel del *zero padding* y diseñar una **convolución lineal rápida mediante FFT** ($N \ge L_1+L_2-1$).

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema10_jm.pdf`)
- *Slide 15:* Convolución periódica en frecuencia de dos $\operatorname{sinc}$ discretas.
- *Slide 18–19:* Ortogonalidad de $\frac{1}{2}\operatorname{sinc}(n\frac{\pi}{2})$ y su versión modulada por $(-1)^n$ (vía Parseval); efecto de $\Delta > 2\pi$.
- *Slide 22 y 24:* Espectro $|X(\Omega)|$ y máximos/mínimos de $a^n u(n)$ ($a=0{,}7, -0{,}7, 0{,}7j$ — filtros LP, HP, BP); TF de $a^{|n|}$.
- *Slide 32:* Sistema SLI con diagrama de bloques realimentado ($y(n)-\frac{3}{4}y(n-1)+\frac{1}{8}y(n-2)=2x(n)$) $\to H(\Omega)$, $h(n)$ y salida $y(n)$ para $x(n)=(1/4)^n u(n)$ (polo doble).
- *Slide 44:* Estrategia para realizar convolución aperiódica (lineal) con FFT.

### Hoja de ejercicios + `EJERCICIOS TEMA 10.pdf` (45 ejs. de Oppenheim Cap. 5 + 3 de Gago-Ribas ST-II)
- **Lista oficial de Oppenheim Cap. 5:** `5.1–5.12, 5.14–5.18, 5.20–5.21, 5.23–5.32, 5.37–5.49, 5.52–5.53, 5.55` (+ Gago-Ribas Vol. ST-II `4.15, 4.21, 4.32`).
- **Taxonomía de técnicas entrenadas:**
  1. *Cálculo directo e inverso (incl. periódicas, Hilbert, retardo fraccionario $-3\Omega/2$, potencias $(1-\alpha e^{-j\Omega})^{-r}$):* Opp. 5.1–5.5, 5.8, 5.21, 5.46.
  2. *Evaluación rápida por propiedades, simetrías y Parseval sin calcular $X(\Omega)$:* Opp. 5.6, 5.7, 5.9, 5.10, 5.23–5.26, 5.47, 5.52 (suficiencia de parte real/imaginaria en sistemas causales reales).
  3. *Convolución periódica en $\Omega$ (trampa de solapamiento en $\pm\pi$ con $\operatorname{sinc}^2$), modulación y filtros ideales:* Opp. 5.12, 5.15, 5.16, 5.27, 5.28, 5.30.
  4. *Dualidad DTFT–DSF continuo:* Opp. 5.17, 5.18 (coeficientes DSF de $1/(5-4\cos(2\pi x))$), 5.45.
  5. *SLI discretos, ecuaciones en diferencias acopladas y fracciones parciales:* Opp. 5.14, 5.20, 5.29, 5.31, 5.32, 5.48, 5.49.
  6. *Demostraciones y puentes al Tema 11 (diezmado/expansión y retardo fraccionario):* Opp. 5.11, 5.37–5.40, 5.42, 5.43 (DTFT de $x(2n)$), 5.44 (interpretación de $e^{-j3\Omega/2}$ como muestreo desplazado), 5.53, 5.55 (muestreo en frecuencia / DFT).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 10
- **Transformada de Fourier de variable discreta (DTFT):** derivación desde DTFS, convergencia ($\ell^1, \ell^2$), todas las propiedades (convolución periódica en $\Omega$, suma acumulativa, diferenciación, Parseval, dualidad con DSF continuo), pares aperiódicos y periódicos (núcleo de Dirichlet, exponenciales, $u(n)$, trenes), y análisis de SLI discretos con $H(\Omega)$ y fracciones parciales en $e^{-j\Omega}$.
- **DFT y FFT (Sección 7 obligatoria del tema):** relación con DTFT y DTFS, ecuaciones DFT/IDFT, interpolación espectral, *zero padding*, complejidad $O(N^2) \to O(N\log N)$ y convolución lineal rápida vía FFT.
- **Correspondencia esperada en libros:**
  - *Oppenheim (2.ª ed.):* **Capítulo 5 completo** (secciones 5.0–5.8).
  - *Soliman & Srinath / Hsu:* Capítulos de **Transformada de Fourier en tiempo discreto (DTFT)** y las secciones introductorias de **DFT y FFT** (definición, muestreo en frecuencia, *zero padding*, convolución circular/lineal rápida).

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 10? | Tema correcto |
| :--- | :--- | :--- |
| Transformada Z, plano $z$, ROC, polos/ceros en $z$ y estabilidad respecto al círculo unidad | Pertenecen al Anexo 2. | **Anexo 2** |
| Implementación algorítmica detallada de mariposas Cooley-Tukey / DIT / DIF / bit-reversal | En Tema 10 la FFT se trata a nivel conceptual (complejidad $O(N\log N)$, potencias de $2$ y convolución rápida). | **Excluido** |
| Diseño avanzado de filtros digitales FIR/IIR (ventanas Kaiser/Hamming, Parks-McClellan, transformación bilineal) | Pertenece a asignaturas posteriores (*Procesado de Señal*). | **Excluido** |
| Muestreo de señales continuas y conversores C/D–D/C | Es el bloque siguiente. | **Tema 11** |
