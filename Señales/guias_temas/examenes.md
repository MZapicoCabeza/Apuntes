# Guía del Apéndice C — Exámenes resueltos de convocatorias anteriores

## 1. Inventario de archivos en `Examenes/` (13 exámenes, 2022–2025)

Ordenados cronológicamente (distinguiendo convocatorias generales/Teleco y convocatorias específicas del Grado en Ciencia e Ingeniería de Datos):

1. **Enero 2022** — `Examen Enero 2022.pdf` (2 ejercicios)
2. **Julio 2022** — `Examen Julio 2022.pdf` (3 ejercicios)
3. **Enero 2023** — `Examen Enero 2023.pdf` (3 ejercicios)
4. **Mayo 2023 (Datos)** — `examen SyS (Datos) mayo 2023.jpeg.pdf` (4 ejercicios: 2 teoría + 2 práctica)
5. **Junio 2023** — `Examen Junio 2023.pdf` (3 ejercicios)
6. **Julio 2023 (Datos)** — `Examen SyS Datos Julio 2023.pdf` (4 ejercicios: 2 teoría + 2 práctica; *Ej. 3 sin enunciado en la copia original*)
7. **Enero 2024** — `Examen SyS Enero 2024.pdf` (3 cuestiones)
8. **Mayo 2024** — `Exame SyS Mayo 2024.pdf` (3 ejercicios)
9. **Mayo 2024 (Datos)** — `Examen SyS (Datos) Mayo 2024.pdf` (4 ejercicios: 2 teoría + 2 práctica)
10. **Junio 2024** — `EXAMEN SEÑALES  junio 2024.pdf` (4 ejercicios; *Ej. 1 y 2 indicados solo como «Conversores» sin enunciado*)
11. **Junio 2024 (Datos)** — `EXAMEN SEÑALES (Datos) junio 2024.pdf` (4 ejercicios)
12. **Mayo 2025** — `Exame SyS Mayo 2025.pdf` (3 ejercicios)
13. **Mayo 2025 (Datos)** — `Examen SyS Mayo 2025 (Datos).pdf` (5 ejercicios: 3 cuestiones de teoría + 2 problemas de práctica)

---

## 2. Tabla maestra de clasificación por examen, ejercicio, dificultad y tema

| # | Convocatoria | Ejercicio | Puntos | Dificultad | Tema principal | Temas secundarios | Contenido resumido |
|---|---|---|---|---|---|---|---|
| 1 | Enero 2022 | Ejercicio 1 | 1,5 p | Baja | Tema 3 | Tema 8 | Sistema FIR $y(n)=\sum_{m=1}^{6}(-1)^m x(n-m)$: linealidad, invarianza, $h(n)$, causalidad, estabilidad, memoria y respuesta a $u(n)$. |
| 2 | Enero 2022 | Ejercicio 2 | 3,0 p | Alta | Tema 7 | Tema 2 | Simetría par/impar y causalidad en TF-VC: relación $F_e(\xi)=\Re\{F(\xi)\}$, suficiencia espectral para señales reales causales y reconstrucción de $f(x)$ desde $\ITF[\Re\{F(\xi)\}]=|x|e^{-|x|}$. |
| 3 | Julio 2022 | Ejercicio 1 | — | Media | Anexo B (Z) | Temas 3, 8 | $h(n)=(1/2)^n u(n)+\frac{1}{2}(1/4)^n u(n)$: ecuación en diferencias, estabilidad por dos vías, otras respuestas impulsionales (ROCs) y salida a $2\delta(n)+\delta(n-1)$ en tiempo y en $z$. |
| 4 | Julio 2022 | Ejercicio 2 | — | Alta | Tema 7 | Tema 3 | No linealidad cuadrática $g(x)=f(x)+\frac{1}{4\pi}f^2(x)$ con entrada pasabanda ideal $[\xi_1,\xi_2]$: convolución espectral, filtro recuperador SLIT y condición de no solapamiento sobre $\xi_1,\xi_2$. |
| 5 | Julio 2022 | Ejercicio 3 | — | Media | Tema 7 | Tema 3 | TF de $f(x)=\frac{a}{a^2+x^2}$ por dualidad ($a>0$, $a<0$ y expresión unificada con $\operatorname{sgn}(a)$) y cascada con $h(x)=\frac{b}{b^2+x^2}$ y filtro paso bajo $\Pi(\xi/2B)$. |
| 6 | Enero 2023 | Ejercicio 1 | 2,0 p | Alta | Tema 11 | Tema 7 | Muestreo por tren de impulsos y reconstrucción con filtro producto $h(x)=X_s\operatorname{sinc}(\pi x)\cdot 6A\operatorname{sinc}(6\pi x)$ (espectro trapezoidal) para $\xi_M=6\pi$: $X_s$ máximo y ganancia $A$. |
| 7 | Enero 2023 | Ejercicio 2 | 2,0 p | Alta | Anexo A (Laplace) | Tema 5 | $h(x)=\delta(x)+\frac{7}{2}\delta'(x)+\frac{3}{2}\delta''(x)$: $H(s)$, ceros, sistema inverso bilateral ($-2<\Re\{s\}<-1/3$, no estable), estabilidad y respuesta a $u(x)$ en tiempo y en Laplace. |
| 8 | Enero 2023 | Ejercicio 3 | 3,0 p | Media | Tema 6 | Tema 2 | Señales armónicas impares y pares en DSF-VC: equivalencia con $f_0(x)=\mp f_0(x+X_0/2)$, DSF de onda definida en medio periodo e imposibilidad de periodo fundamental $X_0$ en armónicas pares. |
| 9 | Mayo 2023 (Datos) | Ejercicio 1 (T) | — | Baja | Tema 2 | — | Tipos de base en espacios vectoriales de dimensión infinita con producto escalar (base algebraica de Hamel frente a base ortonormal de Hilbert y completitud). |
| 10 | Mayo 2023 (Datos) | Ejercicio 2 (T) | — | Media | Tema 11 | Tema 7 | Sistema C/D $\to$ D/C con $X_s=\pi$ y ancho de banda $\xi_M=3$ (con solapamiento): expresiones temporales y espectrales, gráficas, condición $g(x)=f(x)$ y salida para $\sin(3x/4)$. |
| 11 | Mayo 2023 (Datos) | Ejercicio 3 (P) | — | Alta | Anexo B (Z) | Temas 8, 10 | $y(n)-2y(n-1)=x(n)+3x(n-1)$: función de transferencia, $h(n)$ según ROC y salida ante la entrada anticausal $x(n)=3^n u(-n+1)$. |
| 12 | Mayo 2023 (Datos) | Ejercicio 4 (P) | — | Alta | Tema 3 | Tema 7 | Operador integral $g(x)=\int_{-\infty}^{\infty} f(\tau)e^{-j(2x-3)\tau}\dif\tau = F(2x-3)$: linealidad, variante temporal, estabilidad, memoria, causalidad, núcleo $h(x;\tau)$ y evaluación sobre pulso cosenoidal. |
| 13 | Junio 2023 | Ejercicio 1 | — | Alta | Tema 11 | Temas 7, 10 | Implementación discreta de un derivador continuo $g(x)=f'(x)$ mediante C/D $\to H_d(\Omega)\to$ D/C con $X_s=\pi/\xi_M$: diseño de $H_d(\Omega)$ y respuesta ante pulso $\operatorname{sinc}$. |
| 14 | Junio 2023 | Ejercicio 2 | — | Media | Anexo A (Laplace) | Temas 3, 7 | Lazo de realimentación continuo con subsistemas definidos por EDOs de primer orden: $H(s)$ global, ecuación diferencial equivalente y respuesta al impulso $h(x)$. |
| 15 | Junio 2023 | Ejercicio 3 | — | Baja | Tema 9 | Tema 8 | DSF-VD de $x_0(n)=1+\cos(\frac{\pi}{3}n)$, $y_0(n)=\sin(\frac{\pi}{3}n+\frac{\pi}{4})$ y su producto $z_0(n)=x_0(n)y_0(n)$ por convolución periódica espectral y por desarrollo trigonométrico directo. |
| 16 | Julio 2023 (Datos) | Ejercicio 1 (T) | 1,0 p | Media | Tema 6 | — | Fenómeno de Gibbs en DSF truncado: causas (discontinuidades de salto), dependencia con $N$, sobreoscilación límite ($\approx 9\,\%$) frente a convergencia en norma $L^2$. |
| 17 | Julio 2023 (Datos) | Ejercicio 2 (T) | 4,0 p | Alta | Tema 7 | Tema 5 | Deducción rigurosa de $\TF[u(x)]=\pi\delta(\xi)+\frac{1}{j\xi}$ a partir exclusivamente de las definiciones de TF y distribuciones, demostrando cada propiedad auxiliar empleada. |
| 18 | Julio 2023 (Datos) | Ejercicio 3 (P) | 3,5 p | — | Temas 8–10 | — | *[Enunciado no conservado en la copia original: problema extenso de variable discreta con gráficas irregulares]*. |
| 19 | Julio 2023 (Datos) | Ejercicio 4 (P) | 1,5 p | Media | Tema 7 | Tema 5 | Cálculo de la TF-VC de una señal compleja $f(x)=f_R(x)+jf_I(x)$ definida por dos gráficas poligonales por tramos con discontinuidades de salto (vía derivación generalizada). |
| 20 | Enero 2024 | Cuestión 1 | 4,0 p | Media | Tema 3 | Temas 2, 6, 7 | Pulso $f(x)=\Pi(x-2)+\Pi(\frac{x-5}{3})$ y $g(x)=\beta f(x-x_0)$: energía, identidad y cálculo de la correlación cruzada $R_{gf}(x)$, $\TF[f(x)]$ y coeficientes DSF de su periodización ($X_0=12$). |
| 21 | Enero 2024 | Cuestión 2 | 2,5 p | Media | Anexo A (Laplace) | Tema 3 | EDO $g''+3g'-4g=f'-\frac{1}{2}f$: $H(s)$, polos y ceros, las 3 respuestas impulsionales $h(x)$ (estable, causal, ni estable ni causal) e incompatibilidad entre causalidad y estabilidad. |
| 22 | Enero 2024 | Cuestión 3 | 3,5 p | Alta | Tema 11 | Temas 6, 7 | Muestreo mediante tren periódico de deltas alternantes $p(x)$ seguido de SLIT pasabanda $h(x)=2\operatorname{sinc}(\pi x)\cos(\frac{2\pi}{X_s}x)$: espectros $H(\xi), F_s(\xi), G(\xi)$, recuperación y $X_s$ máximo. |
| 23 | Mayo 2024 | Ejercicio 1 | — | Media | Tema 7 | Tema 6 | Onda triangular periódica $f_0(x)$ ($X_0=2$): TF del tramo enventanado $f_0(x)\Pi(\frac{x-1}{6})$, $\TF[f_0(x)]$ y filtrado por $h(x)=2\operatorname{sinc}(\pi x)$. |
| 24 | Mayo 2024 | Ejercicio 2 | — | Alta | Anexo A (Laplace) | Tema 3 | Diagrama de bloques multirama con integradores y bloques racionales en $s$ (SLIT causal): $H(s)$ y ROC, estabilidad, $h(x)$, EDO asociada y existencia de realización estable no causal. |
| 25 | Mayo 2024 | Ejercicio 3 | — | Alta | Tema 11 | Temas 6, 7 | Muestreo multiplicativo por onda cuadrada bipolar periódica $p_0(x)\in\{-1,+1\}$ para $\Delta=\frac{2X_0}{3}$ y $\Delta=\frac{X_0}{2}$ (caso sin componente continua $a(0)=0$): espectro $P_0(\xi)$ y $X_0$ máximo sin solape. |
| 26 | Mayo 2024 (Datos) | Ejercicio 1 (T) | 2,0 p | Alta | Tema 5 | Tema 7 | Derivada generalizada en $\mathcal{D}'$ (demostración y aplicación a $\delta(x)$, $\Pi$, $\Lambda$) y TF generalizada sobre distribuciones temperadas $\mathcal{S}'$ aplicada a $\delta'(x)$. |
| 27 | Mayo 2024 (Datos) | Ejercicio 2 (T) | 2,0 p | Media | Tema 6 | Tema 2 | Demostración desde primeros principios de la relación de Parseval en DSF-VC y aplicación al cálculo exacto de $\sum_{m=1}^{\infty}\frac{\sin^2(m\pi/4)}{m^2}$. |
| 28 | Mayo 2024 (Datos) | Ejercicio 3 (P) | 1,5 p | Media | Tema 10 | Temas 3, 8 | Salida de un SLIT discreto con $h(n)=3^{2-n}u(n)$ ante $x(n)=2^{-n}u(n+2)$ calculada de forma independiente en el dominio temporal y en el dominio espectral (TF-VD). |
| 29 | Mayo 2024 (Datos) | Ejercicio 4 (P) | 3,0 p | Alta | Tema 7 | Temas 3, 6 | Sistema definido espectralmente por $G(\xi)=F(2\xi)\Pi(\xi/4)$: núcleo $h(x;x_0)$ en el dominio real, estudio de propiedades (lineal pero variante) y respuesta a una señal periódica por tramos $f_0(x)$. |
| 30 | Junio 2024 | Ejercicios 1–2 | — | — | Tema 11 | — | *[Enunciado no conservado en la copia original: anotado únicamente como «Conversores»]*. |
| 31 | Junio 2024 | Ejercicio 3 | — | Media | Tema 6 | Tema 7 | Reconstrucción de entrada y salida periódicas $f_0(x), g_0(x)$ tras filtro parabólico $H(\xi)$ a partir del espectro de líneas $G(\xi)$ y soporte $|\xi|<5$, y cálculo de la potencia media de $g_0(x)$. |
| 32 | Junio 2024 | Ejercicio 4 | — | Media | Tema 10 | Tema 3 | Interconexión de cuatro filtros SLIT discretos $H_1(\Omega),\dots,H_4(\Omega)$ con $h_4(n)=\delta(n)-\frac{1}{2}\operatorname{sinc}(\frac{\pi}{2}n)$: obtención de $H_4(\Omega)$, $H_{\text{eq}}(\Omega)$ y $h_{\text{eq}}(n)$. |
| 33 | Junio 2024 (Datos) | Ejercicio 1 | 4,0 p | Alta | Tema 11 | Tema 10 | Procesado discreto de señales continuas con filtro paso bajo discreto $H_d(\Omega)=\Pi(\Omega/\pi)$: análisis temporal/espectral completo, condición para $g(x)=f(x)$ y salida para $f(x)=\sin(\xi_0 x)$ con $\xi_0\in[0,2\pi/X_s]$. |
| 34 | Junio 2024 (Datos) | Ejercicio 2 | 1,0 p | Baja | Tema 9 | — | Teoría DSF en variable discreta: ámbito de aplicación y criterios de convergencia (convergencia exacta por tratarse de una suma finita en un periodo $\langle N_0\rangle$). |
| 35 | Junio 2024 (Datos) | Ejercicio 3 | 2,5 p | Media | Anexo A (Laplace) | Temas 3, 7 | Sistema SLIT causal $f'+2f=g'+3g$: cálculo de $h(x)=\delta(x)-e^{-3x}u(x)$, estabilidad, invertibilidad y salida ante $f(x)=\Pi(\frac{x-1}{2})+\Pi(x+2)$. |
| 36 | Junio 2024 (Datos) | Ejercicio 4 | 2,5 p | Media | Tema 9 | Temas 3, 8, 10 | SLIT discreto bilateral $h(n)=(1/3)^{|n+2|}$ con entrada periódica $x_0(n)$: salida en el dominio temporal y en el dominio espectral, causalidad y estabilidad. |
| 37 | Mayo 2025 | Ejercicio 1 | 1,5 p | Alta | Tema 11 | Temas 6, 7 | Muestreo con onda cuadrada bipolar $p_0(x)$ para $\Delta=\frac{2X_0}{3}$ y $\Delta=\frac{X_0}{2}$: espectro $P_0(\xi)$, condición máxima sobre $X_0$ y esquema de recuperación de $f(x)$. |
| 38 | Mayo 2025 | Ejercicio 2 | 2,5 p | Media | Anexo A (Laplace) | Tema 3 | EDO $g''-g'-4g=f'-f$: $H(s)$, diagrama de polos/ceros, estabilidad del sistema y de su inverso según ROC, propiedades y diagrama de bloques equivalente. |
| 39 | Mayo 2025 | Ejercicio 3 | 3,0 p | Alta | Tema 7 | — | Detección cuadrática e interferometría espectral: TF de $p(x)=|f(x)|^2$ y de $i(x)=|f(x)+e^{j\xi_0 x}|^2$, representación gráfica y frecuencia portadora mínima $\xi_0\ge 3\xi_M$ sin solapamiento. |
| 40 | Mayo 2025 (Datos) | Teoría 1 | 0,5 p | Media | Tema 3 | — | Suficiencia de la familia de respuestas al impulso $h(x;x')$ para determinar $g(x)=F[f(x)]$ (necesidad de la hipótesis de linealidad y superposición). |
| 41 | Mayo 2025 (Datos) | Teoría 2 | 0,5 p | Baja | Tema 2 | Temas 1, 6 | Estudio de la ortogonalidad de $\{e^{jnx}, e^{jmx}\}$ en $\mathcal{P}[2\pi]$ para $n,m\in\mathbb{Z}$ (distinción entre $n\neq m$ y $n=m$). |
| 42 | Mayo 2025 (Datos) | Teoría 3 | 2,5 p | Alta | Tema 11 | Tema 7 | Conversor C/D $\to$ D/C seguido de filtro pasabanda $h(x)=\frac{2X_s}{\pi}\operatorname{sinc}(x)\cos(3x)$: espectros para $X_s=\pi/2$, salida para $X_s=\pi/5$ y valores de $X_s$ que permiten $g(x)=f(x)$. |
| 43 | Mayo 2025 (Datos) | Práctica 1 | — | Alta | Tema 6 | Temas 3, 5, 7 | DSF de señal periódica triangular asimétrica ($X_0=10$), respuesta tras filtro de ventana cosenoidal $h(x)=\cos(\frac{3\pi}{5}x)\Pi(\frac{x}{10})$ (cancelación de armónicos salvo $m=\pm 3$) e invertibilidad. |
| 44 | Mayo 2025 (Datos) | Práctica 2 | — | Alta | Anexo B (Z) | Temas 3, 8 | Sistema **no causal** $y(n)+2y(n-1)-3y(n-2)=x(n)+2x(n-1)$ con entrada $x(n)=2^n u(n)$: elección de ROC compatible ($1<|z|<3$), cálculo de $h(n)$ y verificación cruzada de $y(n)$ en Z y en tiempo. |

---

## 3. Distribución de frecuencia por temas en los exámenes reales

| Tema / Anexo | N.º de ejercicios (principal) | Apariciones totales (incl. secundario) | Peso en examen |
|---|---|---|---|
| **Tema 11** — Muestreo y procesado discreto de VC | 8 (+1 sin enunciado) | 9 | Muy alto (presente en casi todas las convocatorias) |
| **Tema 7** — Transformada de Fourier (VC) | 8 | 21 | Muy alto (núcleo transversal de VC y muestreo) |
| **Anexo A** — Transformada de Laplace bilateral | 5 | 5 | Alto (1 problema fijo en casi cada examen) |
| **Tema 6** — Serie de Fourier DSF (VC) | 5 | 11 | Alto |
| **Tema 3** — Sistemas, convolución y correlación | 4 | 18 | Muy alto transversalmente |
| **Anexo B** — Transformada Z bilateral | 3 | 3 | Medio-Alto |
| **Tema 9** — Serie de Fourier DSF (VD) | 3 | 3 | Medio |
| **Tema 10** — Transformada de Fourier (VD) | 2 | 5 | Medio |
| **Tema 2** — Espacios de señales y Hilbert | 2 | 6 | Medio |
| **Tema 5** — Teoría de distribuciones | 1 | 4 | Medio (clave en demostraciones y derivadas generalizadas) |
| **Tema 8** — Señales discretas de partida | 0 (transversal) | 7 | Base instrumental de todos los problemas discretos |
| **Tema 1 / Tema 4** — Intro / Señales VC básicas | 0 (transversal) | 1 | Integrados en Temas 2, 6 y 7 |

---

## 4. Estructura prevista para `src/apendice_examenes.tex`

- Capítulo de apéndice: `\chapter{Exámenes resueltos de convocatorias anteriores}\label{cap:examenes}`
- Una `\section` por cada convocatoria en orden cronológico (Enero 2022 $\to$ Mayo 2025), indicando titulación cuando es específica de `(Datos)`.
- Cada problema en un entorno `\begin{ejercicio}[Dificultad baja/media/alta]{Convocatoria — Ejercicio X · Tema Y}` seguido de su `\begin{solucion}...\end{solucion}` completa, figuras regeneradas en `TikZ`/`pgfplots` (cero capturas) y verificación simbólica en `scripts/verificacion/examenes.py`.
