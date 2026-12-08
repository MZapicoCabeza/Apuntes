# Guía del Tema 11: Señales y Sistemas de Variable Continua y Discreta (Muestreo y Conversores)

## 1. Ficha del Tema
- **Bloque:** Parte IV — Relación entre Señales y Sistemas de Variable Continua y Discreta.
- **Título oficial:** *Señales y sistemas de variable continua y discreta* (Tema 11).
- **Profesor / Autor en diapositivas:** Jaime Laviada (págs. 1–28) + Carlos Vázquez Antuña (pág. 29: interpolación con funciones $\operatorname{sinc}$).
- **Modalidad:** Presencial.
- **Archivos en `profesor/`:**
  - [Tema11_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema11_jm.pdf) (30 páginas: 28 slides de Jaime Laviada + 1 slide de Carlos Vázquez Antuña + pág. 30 Actividades Asíncronas).
  - *(No hay hoja de ejercicios propia del profesor en `profesor/` para el Tema 11).*
  - [EJERCICIOS TEMA 11.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/EJERCICIOS%20TEMA%2011.pdf) (22 páginas, cuaderno de Academia Fourier Online *"EJERCICIOS TEMA 11: CONVERSORES"* con **29 ejercicios de Oppenheim 2.ª ed., Cap. 7**).

---

## 2. Propósito y Rol en la Asignatura
Conecta las Partes II (variable continua) y III (variable discreta) construyendo el puente teórico que hace posible el procesado digital de señales del mundo físico: modela el **conversor ideal VC$\to$VD (C/D)** mediante muestreo por tren de impulsos, demuestra el **Teorema de Nyquist-Shannon**, analiza el **aliasing** y el **filtro antialiasing**, deduce la relación exacta entre la TF continua y la TF discreta ($\Omega = X_s \xi$, incluyendo frecuencias equivalentes de una FFT), formula el **conversor ideal VD$\to$VC (D/C)** con la **fórmula de interpolación de Whittaker-Shannon** (y aproximaciones prácticas ZOH/FOH), y demuestra cómo implementar un **SLI continuo equivalente mediante un SLI discreto**.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slides 3–4/28)*
   - Motivación: puente entre señales continuas físicas y procesado digital; **acotación explícita:** se estudian conversores ideales de muestreo/reconstrucción, **excluyendo la cuantificación** en amplitud (ADCs físicos).
2. **Muestreo y Recuperación de Señales** *(slides 5–21/28 + pág. 29)*
   - *Conversión ideal de VC a VD (C/D):* Etapa 1 (multiplicación por tren de deltas $\delta_s(x)$ $\to$ replicación periódica del espectro $F_s(\xi)$); Etapa 2 (tren de impulsos a secuencia $x(n) = f(nX_s)$).
   - *Teorema de Nyquist-Shannon:* condición $\xi_s > 2\xi_m \iff X_s < \frac{\pi}{\xi_m} \iff f_s > 2B$; tasa y periodo de Nyquist.
   - *Relación entre la DTFT y la TF de variable continua:* $\Omega = X_s \xi$, $X(\Omega) = F_s(\Omega/X_s)$; análisis gráfico de los 3 regímenes (ancho de banda ilimitado, limitado con aliasing, limitado sin aliasing) y **Filtro antialiasing** $H(\xi) = \Pi(\xi/\xi_s)$.
   - *Conversión ideal de VD a VC (D/C):* Etapa 1 (secuencia a tren de impulsos $f_s(x)$); Etapa 2 (filtro paso bajo ideal $H_r(\xi) = X_s\Pi(\xi/\Delta\xi)$ con $\xi_m < \frac{\Delta\xi}{2} < \xi_s - \xi_m$); **Fórmula de interpolación de Whittaker-Shannon** con funciones $\operatorname{sinc}$ (caso general $\Delta\xi$ y estándar $\Delta\xi = \xi_s$, más comparativa visual de Carlos Vázquez en pág. 29); aproximaciones prácticas: **retenedor de orden cero (ZOH)**, **interpolador lineal (FOH)** y $\operatorname{sinc}$ truncadas.
   - *Relación entre frecuencias normalizadas y reales:* **frecuencias equivalentes tras una FFT** de $N$ muestras ($\xi_m = m\frac{2\pi}{N X_s}$, $f_m = m\frac{f_s}{N}$).
3. **Modelado de un SLI de VC mediante un SLI de VD** *(slides 22–24/28)*
   - Cascada C/D $\to$ SLI discreto $H_d(\Omega)$ $\to$ D/C: función de transferencia continua equivalente $H_c(\xi) = H_d(\xi X_s)\Pi(\xi/\xi_s)$ para entradas limitadas en banda $|\xi| < \xi_s/2$.
   - Dos ejercicios de clase: invarianza condicional de la cascada (slide 23) y muestreo/reconstrucción de $F(\xi)=e^{-a|\xi|}$ ilimitada vs limitada en banda (slide 24).
4. **Ejemplos Ilustrativos de Aliasing** *(slides 25–28/28)*
   - Antialiasing en imágenes (2D), efecto estroboscópico en chorro de agua y efecto de ruedas de coche en vídeo.

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Muestreo ideal por tren de impulsos ($\xi_s = \frac{2\pi}{X_s}$, $f_s = \frac{1}{X_s}$):**
  $$\delta_s(x) = \sum_{k=-\infty}^{\infty} \delta(x - kX_s), \qquad f_s(x) = f(x)\,\delta_s(x) = \sum_{n=-\infty}^{\infty} f(nX_s)\,\delta(x - nX_s).$$
  $$F_s(\xi) = \frac{1}{2\pi}\left[F(\xi) * \frac{2\pi}{X_s}\sum_{k=-\infty}^{\infty}\delta(\xi - k\xi_s)\right] = \frac{1}{X_s}\sum_{k=-\infty}^{\infty} F(\xi - k\xi_s).$$
- **Teorema de muestreo de Nyquist-Shannon:** Si $F(\xi) = 0$ para $|\xi| \ge \xi_m$ (o $B = \frac{\xi_m}{2\pi}$), entonces $f(x)$ es unívocamente recuperable a partir de $x(n) = f(nX_s)$ si
  $$\xi_s > 2\xi_m \iff f_s > 2B \iff X_s < \frac{\pi}{\xi_m} = \frac{1}{2B}.$$
  *(Tasa de Nyquist: $\xi_{sN} = 2\xi_m$, $f_{sN} = 2B$; periodo de Nyquist: $X_{sN} = \frac{\pi}{\xi_m} = \frac{1}{2B}$.)*
- **Relación entre TF continua y TF discreta (DTFT):**
  $$\Omega = X_s \xi, \qquad X(\Omega) = F_s\!\left(\frac{\Omega}{X_s}\right) = \frac{1}{X_s}\sum_{k=-\infty}^{\infty} F\!\left(\frac{\Omega - 2\pi k}{X_s}\right).$$
- **Conversor D/C ideal y fórmula de Whittaker-Shannon ($\operatorname{sinc}(u)=\frac{\sin u}{u}$):**
  - Filtro reconstructor ideal: $H_r(\xi) = X_s \Pi\!\left(\frac{\xi}{\Delta\xi}\right)$ con $\xi_m < \frac{\Delta\xi}{2} < \xi_s - \xi_m$.
  - Fórmula general:
    $$f_r(x) = X_s\frac{\Delta\xi}{2\pi}\sum_{n=-\infty}^{\infty} f(nX_s)\,\operatorname{sinc}\!\left(\frac{\Delta\xi(x - nX_s)}{2}\right).$$
  - Elección estándar ($\Delta\xi = \xi_s = \frac{2\pi}{X_s}$):
    $$f(x) = \sum_{n=-\infty}^{\infty} f(nX_s)\,\operatorname{sinc}\!\left(\pi\frac{x - nX_s}{X_s}\right).$$
- **Frecuencias equivalentes en una FFT de $N$ muestras:** $\xi_m = m\frac{2\pi}{N X_s}$, $\quad f_m = m\frac{f_s}{N}$.
- **Procesamiento discreto de señales continuas (C/D $\to H_d(\Omega) \to$ D/C):**
  $$H_c(\xi) = H_d(\xi X_s)\,\Pi\!\left(\frac{\xi}{\xi_s}\right) = \begin{cases} H_d(\xi X_s) & |\xi| < \xi_s/2 \\ 0 & |\xi| > \xi_s/2 \end{cases} \quad (\text{si } F(\xi)=0 \text{ para } |\xi|\ge\xi_s/2).$$
- **Relación de energía sin aliasing (Parseval, Opp. 7.42):** $E[f(x)] = X_s E[x(n)]$.

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Notación:** $f(x), f_s(x), f_r(x)$; pulsación continua $\xi$, máxima $\xi_m$, muestreo $\xi_s = 2\pi/X_s$; paso $X_s$; secuencia $x(n) = f(nX_s)$; pulsación discreta $\Omega = X_s \xi$, DTFT $X(\Omega)$; pulso $\Pi(\xi/\Delta\xi)$ de anchura total $\Delta\xi$; $\operatorname{sinc}(u) = \frac{\sin u}{u}$.
- **Erratas detectadas en `Tema11_jm.pdf` (¡corregir obligatoriamente en el libro!):**
  1. **Slide 10/28 (CRÍTICA):** define *"Frecuencia de Nyquist: $f_{sN} = \frac{\xi_m}{2\pi}$ es la frecuencia mínima a la que se puede muestrear una señal sin perder información"*. **Falta un factor $2$:** la tasa mínima de muestreo es $f_{sN} = 2B = \frac{\xi_m}{\pi}$ (en coherencia con $\xi_s > 2\xi_m$ y $f_s > 2B$ en las propias slides 9–10).
  2. Slide 22/28: en el bloque reducido *"Sistema continuo equivalente"* figura $h_c(n), H_c(\Omega)$ en vez de $h_c(x), H_c(\xi)$.
  3. Pág. 29 (slide de Carlos Vázquez): escribe $2\xi_m < \frac{\Delta\xi}{2} < 2\xi_s - 2\xi_m$ por errata, siendo la condición correcta $\xi_m < \frac{\Delta\xi}{2} < \xi_s - \xi_m$.
  4. Slides 7–8 y 12: al dibujar $\mathbf{TF}\{\delta_s(x)\}$ muestran altura $1/X_s$ (absorbiendo el $\frac{1}{2\pi}$ de la convolución en frecuencia). En el libro conviene escribir explícitamente $\mathbf{TF}\{\delta_s(x)\} = \frac{2\pi}{X_s}\sum \delta(\xi-k\xi_s)$ y luego $\frac{1}{2\pi}(F * \mathbf{TF}\{\delta_s\}) = \frac{1}{X_s}\sum F(\xi-k\xi_s)$ para no contradecir el Tema 7.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Deducir $F_s(\xi)$ y relacionarlo con la DTFT $X(\Omega)$ mediante $\Omega = X_s \xi$, sabiendo pasar en ambos sentidos entre espectros continuos y discretos.
- [ ] Determinar la tasa y periodo de Nyquist de señales simples y tras operaciones (suma, derivación, producto $\to \xi_1+\xi_2$, convolución $\to \min(\xi_1,\xi_2)$, cuadrado $\to 2\xi_m$, modulación).
- [ ] Analizar cuantitativamente el aliasing (frecuencia/amplitud/fase aparentes, muestreo crítico en $\xi_s = 2\xi_0$, zonas libres de solapamiento $\xi_s - \xi_m$, efecto estroboscópico) y diseñar el filtro antialiasing.
- [ ] Aplicar la fórmula de Whittaker-Shannon (incluyendo $\Delta\xi \neq \xi_s$ y el resultado $f_r(kX_s)=f(kX_s)$ incluso con aliasing si $\Delta\xi = \xi_s$) y comparar con ZOH y FOH.
- [ ] Mapear índices de una FFT de $N$ puntos a frecuencias reales $\xi_m$ y $f_m$.
- [ ] Diseñar y analizar sistemas mixtos C/D–$H_d$–D/C (retardo, derivador, cancelador de eco, filtro recursivo), justificar su invarianza condicional a señales limitadas en banda, y analizar el caso dual D/C–$H_c$–C/D.

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema11_jm.pdf`)
- *Slide 23:* Estudio de la invarianza de la cascada C/D–$H_d$–D/C (invariante $\iff$ entradas limitadas a $|\xi| < \xi_s/2$).
- *Slide 24:* Muestreo y reconstrucción de $F(\xi) = e^{-a|\xi|}$ (ilimitada $\to$ suma de serie geométrica infinita de réplicas) y $F(\xi) = e^{-a|\xi|}\Pi(\xi/(2\xi_m))$ (limitada).

### `EJERCICIOS TEMA 11.pdf` (29 ejercicios de Oppenheim 2.ª ed., Cap. 7)
1. **Nyquist y ancho de banda tras operaciones (6 ejs.):** Opp. `7.1, 7.2, 7.3` ($\operatorname{sinc}$ vs $\operatorname{sinc}^2$), `7.4` (suma, derivada, cuadrado, modulación), `7.6` (producto $\to \omega_1+\omega_2$) y `7.22` (convolución $\to \min(\omega_1,\omega_2)$).
2. **Trampas de Nyquist, aliasing parcial y efecto estroboscópico (6 ejs.):** Opp. `7.10` (V/F: pulso temporal finito, espectro unilateral complejo), `7.21` (7 condiciones incluida autoconvolución $X*X$), `7.8` (seno muestreado justo en $\omega_s/2$), `7.9` (zona sin aliasing $\omega_s-\omega_M$), `7.39` (atenuación $\cos\phi$ en muestreo crítico), `7.40` (efecto estroboscópico cuantitativo).
3. **Muestreo no estándar y paso banda (6 ejs.):** Opp. `7.5` (tren desplazado), `7.23` (tren de signo alterno), `7.24` (muestreo natural con onda cuadrada), `7.26` y `7.27` (muestreo paso banda), `7.37` (muestreo no uniforme por pares + Hilbert, avanzado).
4. **Reconstrucción, ZOH/FOH, relación DTFT–TF y energía (6 ejs.):** Opp. `7.7` (corrector ZOH $\to$ FOH), `7.11` (traducir restricciones $X_d \leftrightarrow X_c$), `7.12` (Whittaker-Shannon), `7.25` ($x_r(kT)=x(kT)$ aun con aliasing), `7.36` (interpolador derivador), `7.42` ($E_c = T E_d$).
5. **Procesamiento discreto de señales continuas y dual D/C–$H_c$–C/D (9 ejs.):** Opp. `7.13` (retardo $2T$), `7.14` (derivador con retardo $T/2$), `7.28` (antialiasing sobre periódica $\to$ DSF discreta), `7.29` (5 espectros intermedios), `7.30` (EDO continua + inverso discreto), `7.31` (filtro recursivo discreto $\to H_c$), `7.41` (cancelación digital de eco), `7.43` (dual D/C–EDO–C/D), `7.45` (integrador por acumulador: exacto con $\omega_s > \omega_M$!).
6. **Muestreo en tiempo discreto / multirrate (4 ejs. presentes en el cuaderno, fuera de diapositivas):** Opp. `7.15–7.18` (diezmado e interpolación discretos).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 11
- **Muestreo ideal, Teorema de Nyquist-Shannon y aliasing:** muestreo por tren de impulsos, espectro replicado, tasa y periodo de Nyquist, análisis cuantitativo de aliasing, efecto estroboscópico y filtro antialiasing.
- **Relación TF continua $\leftrightarrow$ DTFT** ($\Omega = X_s \xi$) y **equivalencia de frecuencias en una FFT**.
- **Reconstrucción ideal y práctica:** conversor D/C ideal, fórmula de Whittaker-Shannon ($\Delta\xi$ general y $\xi_s$), ZOH y FOH.
- **Procesamiento discreto de señales continuas** ($H_c(\xi) = H_d(\xi X_s)\Pi(\xi/\xi_s)$), invarianza condicional y caso dual; muestreo paso banda como complemento/ejercicios avanzados.
- **Correspondencia esperada en libros:**
  - *Oppenheim (2.ª ed.):* **Capítulo 7, secciones 7.0–7.4** (muestreo, reconstrucción, aliasing, procesamiento discreto de VC).
  - *Soliman & Srinath / Hsu:* Capítulos/secciones de **Teorema de Muestreo**, aliasing, reconstrucción y relación entre espectros continuo y discreto.

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 11? | Destino |
| :--- | :--- | :--- |
| **Cuantificación, ruido de cuantificación, SQNR y PCM** | **Excluido explícitamente** en `Tema11_jm.pdf` pág. 3. | **Fuera de programa** |
| Arquitectura hardware de ADCs y DACs (SAR, Flash, Sigma-Delta) | Fuera de programa (solo conversores ideales). | **Fuera de programa** |
| Procesado multirrate extenso (diezmado/interpolación en VD, filtros polifásicos — Oppenheim Sec. 7.5, ejs. 7.15–7.18) | No aparece en las diapositivas del Tema 11; solo opcional como nota/ejercicio complementario menor. | **Excluido / opcional** |
| Transformada de Laplace y Transformada Z | Pertenecen a los Anexos. | **Anexos 1 y 2** |
