# Guía del Tema 7: Señales Aperiódicas — La Transformada de Fourier (VC)

## 1. Ficha del Tema
- **Bloque:** Parte II — Señales y Sistemas de Variable Continua.
- **Título oficial:** *Señales aperiódicas: La Transformada de Fourier* (Tema 7).
- **Profesor / Autor en diapositivas:** Jaime Laviada (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** Presencial (+ actividades asíncronas en pág. 56: **E. Gago-Ribas Tema 9**, Hoja de Ejercicios Tema 7, Simulación Tema 7; además asigna el estudio asíncrono del Tema 8).
- **Archivos en `profesor/`:**
  - [Tema7_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema7_jm.pdf) (**63 páginas físicas** sobre un mazo numerado hasta `/ 75`).
    - **⚠️ Alerta de páginas omitidas en el PDF:** faltan algunas slides de ejemplos (saltos `35→38→42`) y faltan las slides **`60/75`–`69/75`**, correspondientes a las **Secciones 7 (*Densidad espectral de energía*) y 8 (*Ancho de banda*)**, que sí figuran en el Índice (slide 3/75) y se evalúan explícitamente en la Hoja de ejercicios (Ejs. 41, 44 y 45)!
  - [Tema 7- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%207-%20Hoja%20de%20ejercicios.pdf) (22 páginas, **47 ejercicios** exhaustivos adaptados de Oppenheim 2.ª ed. Cap. 4 + referencia a **Gago-Ribas Vol. ST-II, 13 ejercicios**: 4.11–4.14, 4.17–4.18, 4.22–4.25, 4.28–4.29, 4.31).

---

## 2. Propósito y Rol en la Asignatura
Generaliza el análisis espectral de Fourier desde señales periódicas (Tema 6) a **señales aperiódicas** $f(x) \in \mathcal{S}(\mathbb{R})$ mediante el paso al límite $X_0 \to \infty$, y luego **unifica** bajo la **Transformada de Fourier generalizada (distribuciones atemperadas)** tanto las señales de energía finita como las distribuciones ($1, \delta, \delta^{(n)}, u, \operatorname{sgn}, 1/x$) y todas las **señales periódicas**. Consolida el análisis frecuencial de SLI mediante la **función de transferencia $H(\xi)$** (sistemas inversos, filtros ideales, fase lineal vs no lineal, suficiencia de parte real / transformada de Hilbert), e introduce **densidad espectral de energía**, **ancho de banda** (compromiso tiempo–frecuencia y **Teorema de Benedicks**) y espectro de la correlación.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slides 4–11/75)*
   - Repaso del álgebra de $\mathcal{S}(\mathbb{R})$.
   - *Paso al límite del DSF* ($X_0 \to \infty$): periodificación $f_0(x) = \sum_m f(x-mX_0)\Pi(\frac{x-mX_0}{X_0})$, relación $a(m)=\frac{1}{X_0}F(m\xi_0)$ y paso de suma a integral de Riemann.
2. **Definición** *(slides 12–17/75)*
   - *Ecuaciones de análisis y síntesis* de la TF.
   - *Interpretación como operador:* $\mathbf{TF}: \mathcal{S}(\mathbb{R}) \to \mathcal{S}(\mathbb{R})$ y $\mathbf{TF}^{-1}$ (ejemplo gráfico: señal gaussiana).
3. **Convergencia de la TF** *(slides 18–24/75)*
   - Diferencia respecto al DSF: una singularidad aislada en $F(\xi)$ no impide necesariamente la existencia de $\mathbf{TF}^{-1}$.
   - **Criterio 1 ($f \in L^2$):** energía finita $\implies$ convergencia en norma $L^2$.
   - **Criterio 2 (Condiciones de Dirichlet):** $f \in L^1$, número finito de discontinuidades finitas y de extremos en cualquier intervalo finito $\implies$ convergencia puntual (valor medio en saltos).
   - Ejercicio de convergencia ($f(x) = 1/\sqrt{|x|}$).
4. **Propiedades de la TF** *(slides 25–28/75)*
   - Tabla de 17 propiedades generales (incluyendo **dualidad**, producto por $x^n$, integración con término $+\pi F(0)\delta(\xi)$ y simetrías).
   - *Teorema de Parseval (o Plancherel)* + 2 ejercicios de aplicación ($e^{-ax}u(x) \to e^{-a|x|} \to \frac{2}{1+x^2} \to \int \frac{2}{1+x^2}dx$, y $\mathbf{TF}^{-1}\{1/(a+j\xi)^2\}$).
5. **Ejemplos de Transformadas de Fourier** *(slides 29–55/75)*
   - *Señales de energía finita:* pulso rectangular $\Pi(x/\Delta) \leftrightarrow \Delta\operatorname{sinc}(\frac{\Delta}{2}\xi)$ (demostrado), señal $\operatorname{sinc}$ por dualidad + 2 ejercicios ($\operatorname{sinc}(\xi_1 x)*\operatorname{sinc}(\xi_2 x)$ y ortogonalidad de $\operatorname{sinc}$ moduladas), pulso triangular $\Lambda(x/\Delta) \leftrightarrow \frac{\Delta}{2}\operatorname{sinc}^2(\frac{\Delta}{4}\xi)$ (por convolución), señal pseudo-gaussiana $\frac{1}{x^2+b^2} \leftrightarrow \frac{\pi}{b}e^{-b|\xi|}$ (y exponenciales unilaterales/bilaterales + gaussiana).
   - *Distribuciones y señales de energía infinita:* $\delta(x), \delta(x-x_0), 1, e^{j\xi_0 x}, \delta^{(n)}(x), x^n$, escalón unitario $u(x) \leftrightarrow \pi\delta(\xi) + \frac{1}{j\xi}$ (demostrado vía $u'=\delta$ y paridad de $\operatorname{sgn}$), $\operatorname{sgn}(x) \leftrightarrow \frac{2}{j\xi}$ y $\frac{1}{x} \leftrightarrow -j\pi\operatorname{sgn}(\xi)$ por dualidad.
   - *La TF de señales periódicas:* $f_0(x) = \sum a(m)e^{jm\xi_0 x} \leftrightarrow 2\pi\sum a(m)\delta(\xi - m\xi_0)$, obtención de $a(m) = \frac{1}{X_0}F(m\xi_0)$ desde un periodo, tren de pulsos, $\cos(\xi_0 x), \sin(\xi_0 x)$ y **tren de deltas** $\sum_k \delta(x-kX_0) \leftrightarrow \frac{2\pi}{X_0}\sum_m \delta(\xi-m\xi_0)$ (puente directo hacia el muestreo del Tema 11!).
6. **Relación entre la TF y los SLI** *(slides 56–59/75)*
   - Autofunciones $e^{j\xi x}$, **función de transferencia** $H(\xi) = \mathbf{TF}[h(x)]$, $G(\xi) = F(\xi)H(\xi)$, y **sistema inverso** $H^{-1}(\xi) = \frac{1}{H(\xi)}$ (condición $H(\xi)\neq 0 \;\forall\xi$).
7. **Densidad Espectral de Energía (DEE)** *(slides omitidas 60–64/75; cubierto en Hoja 7 Ejs. 41 y 45 y Gago-Ribas Cap. 9)*
   - Definición $|F(\xi)|^2$ (o $\frac{1}{2\pi}|F(\xi)|^2$ según normalización en $\xi$), interpretación física con filtro paso banda estrecho y relación con la autocorrelación (**Teorema de Wiener-Khinchin para señales de energía:** $\mathbf{TF}\{R_f(x)\} = |F(\xi)|^2$).
8. **Ancho de Banda** *(slides omitidas 65–69/75; cubierto en Hoja 7 Ej. 44 y Gago-Ribas Cap. 9)*
   - Definiciones prácticas (a $-3\text{ dB}$, primer cero, **ancho de banda equivalente** $B_{EQ}$, porcentaje de energía) y compromiso inverso duración–ancho de banda ($B_{EQ} x_r = 2\pi$).
9. **Apéndices** *(slides 70–75/75)*
   - *Definiciones alternativas de la TF* (cambio $i=-j$, factor $\frac{1}{2\pi}$ en análisis o $\frac{1}{\sqrt{2\pi}}$ simétrico, definición en frecuencia lineal $f=\xi/(2\pi)$) — todas tachadas con X para enfatizar que en el curso **solo** se usa la convención oficial.
   - *Transformada de Fourier generalizada:* definición rigurosa sobre funciones de Schwartz $\langle f(\xi), \mathbf{TF}\{D(x)\}\rangle_s = \langle \mathbf{TF}\{f(\xi)\}, D(x)\rangle_s$, demostraciones ortodoxas para $\delta$, $\delta'$ y $D'$.
   - *Señales limitadas en tiempo:* **Teorema de Benedicks (1985)** — una señal no nula no puede tener soporte finito simultáneamente en el dominio real y en el frecuencial.

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Ecuaciones de análisis y síntesis (convención oficial única):**
  $$F(\xi) = \int_{-\infty}^{\infty} f(x)e^{-j\xi x}\,dx, \qquad f(x) \approx \frac{1}{2\pi}\int_{-\infty}^{\infty} F(\xi)e^{j\xi x}\,d\xi.$$
- **Propiedades clave de la TF:**
  - Desplazamiento: $f(x-x_0) \leftrightarrow F(\xi)e^{-j\xi x_0}$; Modulación: $f(x)e^{j\xi_0 x} \leftrightarrow F(\xi-\xi_0)$.
  - Escalado: $f(ax) \leftrightarrow \frac{1}{|a|}F(\xi/a)$ ($a\neq 0$).
  - Convolución: $f(x)*g(x) \leftrightarrow F(\xi)G(\xi)$; Producto: $f(x)g(x) \leftrightarrow \frac{1}{2\pi}F(\xi)*G(\xi)$.
  - Derivación: $f^{(n)}(x) \leftrightarrow (j\xi)^n F(\xi)$; Multiplicación por $x^n$: $x^n f(x) \leftrightarrow j^n \frac{d^n F(\xi)}{d\xi^n}$.
  - Integración: $\int_{-\infty}^x f(y)\,dy \leftrightarrow \frac{1}{j\xi}F(\xi) + \pi F(0)\delta(\xi)$.
  - **Dualidad:** $F(x) \leftrightarrow 2\pi f(-\xi)$.
  - **Parseval / Plancherel:** $\langle f, g \rangle = \frac{1}{2\pi}\langle F, G \rangle$; $\quad E[f(x)] = \int_{-\infty}^\infty |f(x)|^2\,dx = \frac{1}{2\pi}\int_{-\infty}^\infty |F(\xi)|^2\,d\xi$.
  - Simetrías: Real $\iff F(\xi)=F^*(-\xi)$; Par $\iff F(\xi)=F(-\xi)$; Impar $\iff F(\xi)=-F(-\xi)$.
- **Pares transformados imprescindibles (con $\operatorname{sinc}(u)=\frac{\sin u}{u}$):**
  - $e^{-ax}u(x) \leftrightarrow \frac{1}{a+j\xi}$ ($\Re\{a\}>0$); $\quad \frac{x^{n-1}}{(n-1)!}e^{-ax}u(x) \leftrightarrow \frac{1}{(a+j\xi)^n}$; $\quad e^{-a|x|} \leftrightarrow \frac{2a}{a^2+\xi^2}$.
  - $\Pi(x/\Delta) \leftrightarrow \Delta\operatorname{sinc}(\frac{\Delta}{2}\xi)$; $\quad \frac{\Delta}{2\pi}\operatorname{sinc}(\frac{\Delta}{2}x) \leftrightarrow \Pi(\xi/\Delta)$; $\quad \Lambda(x/\Delta) \leftrightarrow \frac{\Delta}{2}\operatorname{sinc}^2(\frac{\Delta}{4}\xi)$.
  - $\frac{1}{x^2+b^2} \leftrightarrow \frac{\pi}{b}e^{-b|\xi|}$ ($b>0$).
  - $\delta(x-x_0) \leftrightarrow e^{-j\xi x_0}$; $\quad e^{j\xi_0 x} \leftrightarrow 2\pi\delta(\xi-\xi_0)$; $\quad \delta^{(n)}(x) \leftrightarrow (j\xi)^n$; $\quad x^n \leftrightarrow 2\pi j^n \delta^{(n)}(\xi)$.
  - $u(x) \leftrightarrow \pi\delta(\xi) + \frac{1}{j\xi}$; $\quad \operatorname{sgn}(x) \leftrightarrow \frac{2}{j\xi}$; $\quad \frac{1}{x} \leftrightarrow -j\pi\operatorname{sgn}(\xi)$.
  - $\cos(\xi_0 x) \leftrightarrow \pi[\delta(\xi-\xi_0)+\delta(\xi+\xi_0)]$; $\quad \sin(\xi_0 x) \leftrightarrow \frac{\pi}{j}[\delta(\xi-\xi_0)-\delta(\xi+\xi_0)]$.
  - Tren de deltas: $\sum_k \delta(x-kX_0) \leftrightarrow \frac{2\pi}{X_0}\sum_m \delta(\xi-m\xi_0)$.
- **Correlación y DEE (Hoja 7, Ej. 45):** $\mathbf{TF}\{R_{fg}(x)\} = F(\xi)G^*(\xi)$; $\quad \mathbf{TF}\{R_f(x)\} = |F(\xi)|^2 \ge 0$; para SLI con $h$ real, $\hat{R}_g(\xi) = |H(\xi)|^2 \hat{R}_f(\xi)$.

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Convención estricta:** Pulsación $\xi$, factor $\frac{1}{2\pi}$ exclusivamente en la síntesis, $\operatorname{sinc}(u)=\frac{\sin u}{u}$, $\Pi(x/\Delta)$ de anchura $\Delta$.
- **Erratas detectadas en `Tema7_jm.pdf` y Hoja 7 (¡corregir obligatoriamente en el libro!):**
  1. `Tema7_jm.pdf` slide 28/75 (pág. 29): escribe $\frac{d}{d\xi}\left(\frac{1}{a+j\xi}\right) = \frac{1}{(a+j\xi)^2}$. **Falta el factor $-j$:** $\frac{d}{d\xi}\left(\frac{1}{a+j\xi}\right) = \frac{-j}{(a+j\xi)^2}$.
  2. `Tema7_jm.pdf` slide 58/75 (pág. 54): escribe $g(x) = \int_{-\infty}^\infty F(\xi)H(\xi)e^{j\xi x}\,d\xi$ **omitiendo el factor $\frac{1}{2\pi}$** de la ecuación de síntesis.
  3. `Tema7_jm.pdf` slide 73/75 (pág. 61): en el último paso de $\mathbf{TF}\{\delta'(x)\}$ aparece el diferencial `$dk$` en lugar de `$d\xi$`.
  4. `Tema 7- Hoja de ejercicios.pdf`: Ej. 4b y Ej. 46b ponen `$x$` en lugar de `$\xi$` dentro de $\Pi(\cdot)$ para $F(\xi)$ y $H(\xi)$; Ej. 5 omite la `$j$` en $e^{\varphi_F(\xi)}$ (debe ser $e^{j\varphi_F(\xi)}$); Ej. 20j y 33b–c tienen desajuste de índice $m$ vs $n$/$k$ en los sumatorios.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Deducir la TF como límite del DSF ($X_0\to\infty$) y relacionar $a(m) = \frac{1}{X_0}F(m\xi_0)$ para señales periódicas y periodificaciones.
- [ ] Aplicar los criterios de convergencia ($L^2$ y Dirichlet) y distinguir la TF clásica de la TF generalizada sobre funciones de Schwartz $\mathcal{S}$.
- [ ] Calcular TF directas e inversas manejando con soltura dualidad, derivación/integración, producto por $x^n$, convolución, modulación y fracciones simples en $j\xi$.
- [ ] Evaluar integrales de energía/producto escalar (Parseval), $F(0)$, $\int F(\xi)\,d\xi = 2\pi f(0)$ y propiedades de simetría/fase lineal **sin** calcular explícitamente $F(\xi)$.
- [ ] Analizar SLI continuos en frecuencia: $H(\xi)$ desde EDOs/circuitos/ecuaciones integrodiferenciales, filtrado ideal, sistemas paso-todo (distorsión de fase no lineal), sistemas inversos y compromiso velocidad vs amplificación de ruido.
- [ ] Aplicar la suficiencia de la parte real/imaginaria para sistemas causales reales y la **Transformada de Hilbert**.
- [ ] Manejar densidad espectral de energía $|F(\xi)|^2$, espectro de autocorrelación, ancho de banda equivalente ($B_{EQ} x_r = 2\pi$) y el **Teorema de Benedicks**.

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema7_jm.pdf`)
- *Slide 24:* Convergencia de $f(x)=1/\sqrt{|x|}$.
- *Slide 28:* Cadena por propiedades $e^{-ax}u(x) \to e^{-a|x|} \to \frac{2}{1+x^2} \to \int \frac{2}{1+x^2}dx$, y $\mathbf{TF}^{-1}\{1/(a+j\xi)^2\}$.
- *Slide 33:* Convolución $\operatorname{sinc}(\xi_1 x)*\operatorname{sinc}(\xi_2 x)$ y producto escalar de dos $\operatorname{sinc}$ moduladas (ortogonalidad por Parseval).
- *Slide 47:* Demostración de la propiedad de integración desde $\mathbf{TF}\{u(x)\}$.
- *Slide 52:* TF de un tren de pulsos desde $\Pi(x/\Delta)$ (resuelto).

### Hoja de ejercicios (`Tema 7- Hoja de ejercicios.pdf`, 47 ejercicios de Oppenheim Cap. 4 + 13 de Gago-Ribas ST-II)
- **Cálculo directo e inverso (Ejs. 1–5, 20–22):** Opp. 4.1–4.5, 4.21 (batería de 10 señales: exponenciales moduladas, pulso coseno alzado, tren geométrico de deltas, $xe^{-2x}\sin(4x)u(x)$, producto de sincs, $1-x^2$, periodificación de $e^{-|x|}$), 4.22 (5 inversas incluidas magnitud/fase gráficas), 4.23 (familia derivada de $e^{-x}\Pi(x-1/2)$ por propiedades).
- **Propiedades, simetrías, evaluación rápida, Parseval y demostraciones (Ejs. 6–16, 23–28, 33–37):**
  - *Propiedades y simetrías:* Opp. 4.6–4.9, 4.11 ($w(x)=f(3x)*h(3x)$), 4.12 (dualidad para $\frac{4x}{(1+x^2)^2}$), 4.15 (reconstruir señal causal real desde $\Re\{F(\xi)\}$), 4.17 (V/F), 4.24 y 4.25 (evaluar fase, $F(0)$, $\int F$, Parseval sin calcular $F(\xi)$), 4.29 (efectos de fase lineal y reflexión de fase).
  - *Parseval y productos/periodificación:* Opp. 4.10 ($\int x^2\operatorname{sinc}^4 x\,dx$), 4.13 (¿convolución de aperiódicas puede ser periódica?), 4.16 (muestreo de $\operatorname{sinc}$ $\to$ espectro periódico), 4.26 (verificación de convolución), 4.27 y 4.37 (relación $a(m)=\frac{1}{X_0}F(m\xi_0)$ y no unicidad de periodificación), 4.28 (modulación de triángulo espectral por 10 señales periódicas distintas).
  - *Demostraciones formales:* Opp. 4.38 (desplazamiento en frecuencia por 2 vías), 4.39 (dualidad), 4.40 (inducción para $\frac{x^{n-1}}{(n-1)!}e^{-ax}u(x)$), 4.41 (propiedad de multiplicación).
- **SLI en frecuencia, filtros, fase, Hilbert, DEE, ancho de banda y correlación (Ejs. 17–19, 29–32, 38–47):**
  - *SLI, EDOs y filtros:* Opp. 4.18, 4.19 (deconvolución en frecuencia), 4.20 (circuito RLC), 4.30 (demodulación de $f(x)\cos x$), 4.31 (no unicidad de $h$ ante un solo coseno), 4.32 (filtro paso bajo ideal con retardo ante 4 entradas), 4.35 (filtro paso-todo $\frac{a-j\xi}{a+j\xi}$ y distorsión de fase no lineal), 4.42 (extracción de $\Re\{a(5)\}, \Im\{a(5)\}$ por modulación + LPF), 4.43 (demostrar equivalencia a SLI para señal limitada en banda), 4.44 (ecuación integrodiferencial).
  - *Sistemas inversos y ruido:* Opp. 4.51 (cancelación de ecos en frecuencia + inverso de $2\delta+\delta'$), 4.52 (compensador de termómetro: compromiso velocidad vs amplificación de ruido de alta frecuencia).
  - *Temas avanzados clave:* Opp. 4.45 (**densidad espectral de energía**), 4.47 y 4.48 (**suficiencia de parte real/imaginaria y Transformada de Hilbert**), 4.49 (**ancho de banda equivalente $B_{EQ} x_r = 2\pi$**), 4.50 (**correlación en frecuencia $\hat{R}_{fg}=FG^*$** y factorización espectral de dos sistemas causales estables).
- **Referencia Gago-Ribas Vol. ST-II:** 13 ejercicios (4.11–4.14, 4.17–4.18, 4.22–4.25, 4.28–4.29, 4.31).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 7
- **Transformada de Fourier en variable continua (CTFT):** derivación desde DSF, convergencia ($L^2$ y Dirichlet), todas las propiedades (con dualidad, integración y Parseval-Plancherel), pares de energía finita, **TF de distribuciones** (TF generalizada sobre $\mathcal{S}$), y **TF de señales periódicas** (incluyendo tren de deltas).
- **SLI en el dominio de Fourier:** función de transferencia $H(\xi)$, EDOs lineales, filtros ideales, fase lineal vs fase no lineal (paso-todo), sistemas inversos y compromiso con ruido, **suficiencia de parte real y Transformada de Hilbert**.
- **Secciones 7 y 8 (¡prioritarias de completar desde los libros por estar omitidas en el PDF de diapositivas!):** **Densidad espectral de energía** ($|F(\xi)|^2$, correlación en frecuencia / Wiener-Khinchin), **ancho de banda** (definiciones y relación $B_{EQ} x_r = 2\pi$) y **Teorema de Benedicks** (imposibilidad de doble limitación en tiempo y frecuencia).
- **Correspondencia esperada en libros:**
  - *Gago-Ribas (Vol. ST-I):* **Capítulo 9** (referenciado en `Tema7_jm.pdf` pág. 56; imprescindible para completar las secciones de DEE y ancho de banda con la notación exacta del curso).
  - *Oppenheim (2.ª ed.):* **Capítulo 4 completo** (secciones 4.0–4.7) + parte continua del Cap. 6 si apoya fase/filtros básicos.
  - *Soliman & Srinath / Hsu:* Capítulos de **Transformada de Fourier en tiempo continuo**, densidad espectral de energía y ancho de banda.

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 7? | Tema correcto |
| :--- | :--- | :--- |
| Teorema de muestreo, aliasing, reconstrucción Whittaker-Shannon y conversores C/D–D/C | Aunque el tren de deltas se prepare aquí, el muestreo es un tema propio al final del curso. | **Tema 11** |
| Transformada de Fourier en tiempo discreto (DTFT) y DFT/FFT | Pertenecen a la Parte III. | **Tema 10** |
| Sistemas de comunicaciones analógicas completos (AM SSB/VSB, FM, PM, multiplexación detallada — Oppenheim Cap. 8) | No forman parte del temario oficial (en Tema 7 la modulación solo aparece como propiedad básica $f(x)\cos(\xi_0 x)$). | **Excluido** |
| Diagramas de Bode asintóticos extensos y filtros Butterworth/Chebyshev de orden superior | Fuera del alcance del Tema 7. | **Excluido** |
