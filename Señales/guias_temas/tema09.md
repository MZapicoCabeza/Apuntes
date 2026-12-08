# Guía del Tema 9: Señales Periódicas — El Desarrollo en Serie de Fourier (VD)

## 1. Ficha del Tema
- **Bloque:** Parte III — Señales y Sistemas de Variable Discreta.
- **Título oficial:** *Señales periódicas: el desarrollo en serie de Fourier (DSF) de señales de variable discreta* (Tema 9).
- **Profesor / Autor en diapositivas:** Jaime Laviada (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** Presencial (+ Hoja de Ejercicios Tema 9).
- **Archivos en `profesor/`:**
  - [Tema9_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema9_jm.pdf) (24 páginas: slides `1/23` a `23/23` + pág. 24 Actividades Asíncronas).
  - [Tema 9- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%209-%20Hoja%20de%20ejercicios.pdf) (1 página, lista de **32 problemas de Oppenheim 2.ª ed. Cap. 3** + **3 de Gago-Ribas Vol. ST-II**: 4.7, 4.8, 4.9).
  - [EJERCICIOS TEMA 9.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/EJERCICIOS%20TEMA%209.pdf) (19 páginas, cuaderno externo de Academia Fourier Online con los enunciados íntegros de esos **32 ejercicios de Oppenheim Cap. 3**).

---

## 2. Propósito y Rol en la Asignatura
Es la contraparte en variable discreta del Tema 6 (DSF en VC), aplicada al espacio de dimensión finita $\mathcal{D}(N_0)$. Al tener solo **$N_0$ exponenciales armónicas distintas** ($\phi(n; m) = e^{jm\Omega_0 n}$ con $\Omega_0 = \frac{2\pi}{N_0}$), introduce tres rasgos esenciales propios de la variable discreta:
1. La secuencia de coeficientes $a(m)$ es también **periódica de periodo $N_0$** ($\mathbf{DSF}: \mathcal{D}(N_0) \leftrightarrow \mathcal{D}(N_0)$).
2. **No existen problemas de convergencia ni fenómeno de Gibbs** (la síntesis es una suma finita exacta de $N_0$ términos).
3. El DSF discreto es **autodual** (dual consigo mismo salvo un factor $1/N_0$ y reflexión).

Prepara directamente el paso al límite $N_0 \to \infty$ (TF de VD) y la **DFT/FFT** del Tema 10.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Exponenciales Imaginarias como Funciones Base** *(slides 3–7/23)*
   - Repaso del álgebra del espacio $\mathcal{D}(N_0)$ (producto escalar, norma, métrica, convolución periódica).
   - *Funciones base* $\phi(n;m) = e^{jm\Omega_0 n}$ ($\Omega_0 = \frac{2\pi}{N_0}$): dimensión finita $N_0$ y **doble periodicidad** en $n$ y en $m$.
   - *Propiedades de las funciones base:* demostración vía serie geométrica finita de la ortogonalidad y completitud de la base en $\mathcal{D}(N_0)$.
   - *Ecuaciones de análisis y síntesis* del DSF discreto, periodicidad $a(m)=a(m+N_0)$ y diagrama $\mathcal{D}(N_0) \leftrightarrow \mathcal{D}(N_0)$.
2. **Criterios de Convergencia** *(slide 8/23)*
   - *(Diapositiva intencionadamente en blanco)*: al ser una suma finita de $N_0$ términos, la serie converge exactamente para toda señal en $\mathcal{D}(N_0)$, sin criterios restrictivos ni fenómeno de Gibbs.
3. **Propiedades** *(slides 9–12/23)*
   - Tabla completa de **14 propiedades** del DSF en VD (incluyendo escalado por relleno con ceros, convolución periódica, modulación/convolución periódica en $m$, primera diferencia, suma acumulativa y simetrías).
   - **Teorema de Parseval** y **Dualidad consigo mismo**.
   - Dos ejemplos de uso de propiedades: descomposición gráfica por linealidad (slide 11) y reconstrucción de señal de **mínima energía** vía Parseval (slide 12).
4. **Ejemplos de Pares Transformados** *(slides 13–20/23)*
   - Exponenciales $e^{j\Omega_0 n}$ y $e^{jp\Omega_0 n}$; $\cos(p\Omega_0 n)$ y $\sin(p\Omega_0 n)$ con gráficas de $\sin(\frac{2\pi}{5}n)$ y $\sin(\frac{6\pi}{5}n)$ (alias espectral por periodicidad módulo $N_0$!).
   - Dos ejercicios de clase (combinación de sinusoides y tren de pulsos $\Pi_{o,3}(n)$ con $N_0=5$).
   - Tabla resumen de pares transformados: $e^{jp\Omega_0 n}$, $\cos$, $\sin$, constante $K$, tren de deltas $\delta_o(n)$ y tren de pulsos $\Pi_{o,2N+1}(n)$ (núcleo de Dirichlet).
5. **Relación del DSF de Variable Discreta y los SLI** *(slides 21–23/23)*
   - Autofunciones $e^{jm\Omega_0 n} * h(n) = H(m\Omega_0)e^{jm\Omega_0 n}$, definición anticipada de $H(\Omega) = \sum_{n=-\infty}^\infty h(n)e^{-j\Omega n}$, y salida periódica **$b(m) = a(m)H(m\Omega_0)$**.
   - Ejemplo completo con $h(n)=\alpha^n u(n)$ ($|\alpha|<1$) ante $\cos(\frac{2\pi}{4}n)$.

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Ortogonalidad en $\mathcal{D}(N_0)$ ($\Omega_0 = \frac{2\pi}{N_0}$):**
  $$\langle e^{jm_1\Omega_0 n}, e^{jm_2\Omega_0 n} \rangle = \sum_{n=\langle N_0 \rangle} e^{j(m_1-m_2)\Omega_0 n} = \begin{cases} N_0 & \text{si } m_1 - m_2 = kN_0 \\ 0 & \text{en otro caso} \end{cases} \quad (k\in\mathbb{Z}).$$
- **Ecuaciones de análisis y síntesis del DSF en VD:**
  $$a(m) = \frac{1}{N_0}\sum_{n=\langle N_0 \rangle} x_0(n)e^{-jm\Omega_0 n}, \qquad x_0(n) = \sum_{m=\langle N_0 \rangle} a(m)e^{jm\Omega_0 n}, \qquad a(m) = a(m+N_0).$$
- **Propiedades clave (con $x_0 \leftrightarrow a(m)$ y $y_0 \leftrightarrow b(m)$):**
  - Desplazamiento: $x_0(n-n_0) \leftrightarrow a(m)e^{-jm\Omega_0 n_0}$; Modulación exponencial: $x_0(n)e^{jM\Omega_0 n} \leftrightarrow a(m-M)$.
  - Conjugado: $x_0^*(n) \leftrightarrow a^*(-m)$; Reflexión: $x_0(-n) \leftrightarrow a(-m)$.
  - **Relleno con ceros (expansión entera por $p$, periodo $pN_0$):** $x_{(p)}(n) \leftrightarrow \frac{1}{p}a(m)$ (el espectro original de periodo $N_0$ se repite $p$ veces dentro del nuevo periodo $pN_0$).
  - **Convolución periódica:** $x_0(n) * y_0(n) \leftrightarrow N_0 a(m)b(m)$.
  - **Producto (modulación):** $x_0(n)y_0(n) \leftrightarrow \sum_{k=\langle N_0 \rangle} a(k)b(m-k)$ (convolución periódica de los coeficientes).
  - **Primera diferencia:** $x_0(n) - x_0(n-1) \leftrightarrow (1 - e^{-jm\Omega_0})a(m)$.
  - **Suma acumulativa** (si $a(0)=0$): $\sum_{k=-\infty}^n x_0(k) \leftrightarrow \frac{1}{1-e^{-jm\Omega_0}}a(m)$ ($m \neq kN_0$).
  - **Parseval:** $\langle x_0, y_0 \rangle = N_0\langle a, b \rangle$; $\quad E_0[x_0] = N_0 E_0[a] \iff \frac{1}{N_0}\sum_{n=\langle N_0 \rangle}|x_0(n)|^2 = \sum_{m=\langle N_0 \rangle}|a(m)|^2$.
  - **Autodualidad:** $x_0(n) \leftrightarrow a(m) \iff a(n) \leftrightarrow \frac{1}{N_0}x_0(-m)$.
  - Simetrías: Real $\iff a(m)=a^*(-m)$; Par $\iff a(m)=a(-m)$; Impar $\iff a(m)=-a(-m)$.
- **Pares transformados fundamentales:**
  - $e^{jp\Omega_0 n} \leftrightarrow \sum_{k=-\infty}^\infty \delta(m - p - kN_0)$.
  - $\delta_o(n) = \sum_{k=-\infty}^\infty \delta(n - kN_0) \leftrightarrow a(m) = \frac{1}{N_0}, \; \forall m \in \mathbb{Z}$.
  - Tren de pulsos $\Pi_{o, 2N+1}(n)$ ($2N+1 < N_0$): $a(m) = \frac{1}{N_0}\frac{\sin[m\Omega_0(N+1/2)]}{\sin(m\Omega_0/2)}$ ($m \neq kN_0$), $a(kN_0) = \frac{2N+1}{N_0}$.
- **SLI discreto ante entrada periódica:** $b(m) = a(m)H(m\Omega_0)$, con $H(\Omega) = \sum_{n=-\infty}^\infty h(n)e^{-j\Omega n}$.

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Notación:** $x_0(n) \in \mathcal{D}(N_0)$, $a(m) \in \mathcal{D}(N_0)$ (índice $m$, paréntesis), $\Omega_0 = 2\pi/N_0$, factor $\frac{1}{N_0}$ en el **análisis**, suma en un periodo $\sum_{n=\langle N_0 \rangle}$.
- **Erratas detectadas en `Tema9_jm.pdf` (corregir siempre en el libro):**
  1. Slide 4/23: la suma de síntesis escribe $\sum_{n=0}^{N_0-1}$ en vez de $\sum_{m=0}^{N_0-1}$.
  2. Slide 9/23 (propiedad de modulación): escribe $\sum_{k=\langle N_0\rangle} a(k)b(k-m)$ en vez de $b(m-k)$.
  3. Slide 9/23 (suma acumulativa): límite inferior $k=\infty$ en vez de $k=-\infty$.
  4. Slide 20/23 (tabla de pares, fila $\delta_o(n)$): arrastra `$\forall k = p \pm mN_0$` de la fila anterior en vez de `$\forall m \in \mathbb{Z}$`.
  5. Slide 21/23: los sumatorios ponen $n'=\infty$ en vez de $n'=-\infty$.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Demostrar la ortogonalidad y completitud de $\{e^{jm\Omega_0 n}\}_{m=0}^{N_0-1}$ en $\mathcal{D}(N_0)$ y justificar la periodicidad $a(m+N_0)=a(m)$ y la convergencia exacta sin fenómeno de Gibbs.
- [ ] Calcular $a(m)$ por Euler/inspección (atendiendo a reducción módulo $N_0$, ej. $m=3$ vs $m=-2$ en $N_0=5$), por análisis directo (series geométricas $\to$ cociente de senos) y mediante propiedades (primera diferencia, desplazamiento, relleno con ceros, convolución periódica, autodualidad).
- [ ] Convertir entre forma exponencial y trigonométrica distinguiendo **$N_0$ par vs impar** (término de Nyquist $a(N_0/2)(-1)^n$ cuando $N_0$ es par).
- [ ] Reconstruir una señal $x_0(n)$ desde restricciones sobre sumas, simetrías y Parseval (problemas de mínima energía).
- [ ] Calcular la salida de un SLI discreto (dado por $h(n)$, $H(\Omega)$ o ecuación en diferencias) ante entradas periódicas discretas usando $b(m)=a(m)H(m\Omega_0)$.

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema9_jm.pdf`)
- *Slide 11:* Descomposición gráfica ($N_0=5$) en $\Pi_{o,3}(n) + 1$ (linealidad).
- *Slide 12:* Señal de **mínima energía** ($N_0=6$) con $\sum_{0}^5 x_0(n)=2$ y $\sum_{2}^7 (-1)^n x_0(n)=1$ $\implies x_0(n) = \frac{1}{3} + \frac{1}{6}(-1)^n$.
- *Slide 18:* DSF por inspección de $1 + \sin(\frac{2\pi}{N_0}n) + 3\cos(\frac{2\pi}{N_0}n) + \cos(\frac{4\pi}{N_0}n+\frac{\pi}{2})$.
- *Slide 19:* DSF del tren de pulsos $\Pi_{o,3}(n)$ de periodo $N_0=5$.
- *Slide 23:* Salida de $h(n)=\alpha^n u(n)$ ante $\cos(\frac{2\pi}{4}n)$.

### Hoja de ejercicios + `EJERCICIOS TEMA 9.pdf` (32 ejs. de Oppenheim Cap. 3 + 3 de Gago-Ribas ST-II)
- **Lista oficial de Oppenheim Cap. 3:** `3.2, 3.9–3.12, 3.14, 3.16, 3.18, 3.27–3.32, 3.36–3.39, 3.48–3.60, 3.69` (+ Gago-Ribas Vol. ST-II `4.7, 4.8, 4.9`).
- **Taxonomía de técnicas entrenadas:**
  1. *Análisis/síntesis, forma trigonométrica ($N_0$ par/impar) y sistema $N_0 \times N_0$:* Opp. 3.2, 3.9, 3.27–3.29, 3.32, 3.52.
  2. *Simetrías, periodicidad módulo $N_0$ y reconstrucción por Parseval:* Opp. 3.10, 3.11, 3.50, 3.53.
  3. *Propiedades operacionales clave de examen:* primera diferencia para pulsos (`3.31`), producto $\leftrightarrow$ convolución periódica y Parseval (`3.12, 3.30, 3.56, 3.57`), convolución periódica en tiempo $\leftrightarrow N_0 a(m)b(m)$ (`3.58`), subperiodos / modulación por $(-1)^n$ distinguiendo $N_0$ par vs impar / anulación de armónicos múltiplos de $M$ (`3.48, 3.49, 3.51`), relleno con ceros (`3.55`).
  4. *SLI discretos ante entradas periódicas:* trampa de periodicidad $2\pi$ en $e^{j5\pi n/2}=e^{j\pi n/2}$ (`3.18`), identificación de $H(m\Omega_0)$ vía tren de deltas (`3.14`), filtrado ideal (`3.16, 3.39`), ecuaciones en diferencias y FIR/IIR (`3.36–3.38`), existencia/unicidad de SLI (`3.60`).
  5. *Fundamentos teóricos y puente continuo–discreto:* ortogonalidad y mínimos cuadrados (`3.54, 3.69`), conexión con series continuas y trenes de impulsos (`3.59`).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 9
- **Serie de Fourier de variable discreta (DTFS / DFS):** ortogonalidad en $\mathcal{D}(N_0)$, ecuaciones análisis/síntesis, periodicidad de $a(m)$, ausencia de Gibbs, todas las propiedades (primera diferencia, expansión/relleno con ceros, convolución periódica, Parseval, autodualidad), pares clave (tren de deltas, tren de pulsos / núcleo de Dirichlet) y respuesta de SLI discretos ante señales periódicas.
- **Correspondencia esperada en libros:**
  - *Oppenheim (2.ª ed.):* **Capítulo 3, secciones 3.6, 3.7 y 3.8** (parte discreta).
  - *Soliman & Srinath / Hsu:* Capítulos o secciones dedicadas a **Series de Fourier en tiempo discreto (DTFS / DFS)**.
  - *Gago-Ribas:* Secciones de DSF en variable discreta (Vol. ST-II ejs. 4.7–4.9).

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 9? | Tema correcto |
| :--- | :--- | :--- |
| **DFT, *zero padding*, interpolación espectral y FFT** | Aunque la DFT es algebraicamente idéntica al DSF salvo el factor $1/N$, el profesor la sitúa **explícitamente en la Sección 7 del Tema 10**. | **Tema 10** |
| DTFT de señales aperiódicas y paso al límite $N_0 \to \infty$ | Constituyen el Tema 10. | **Tema 10** |
| Series de Fourier en variable continua (CTFS) | Ya vistas en la Parte II. | **Tema 6** |
| Transformada Z | Pertenece al Anexo 2. | **Anexo 2** |
