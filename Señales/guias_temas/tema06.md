# Guía del Tema 6: Señales Periódicas — El Desarrollo en Serie de Fourier (VC)

## 1. Ficha del Tema
- **Bloque:** Parte II — Señales y Sistemas de Variable Continua.
- **Título oficial:** *Señales periódicas: el Desarrollo en Serie de Fourier* (Tema 6).
- **Profesor / Autor en diapositivas:** Jaime Laviada (cuerpo principal, 56 slides) + Carlos Vázquez Antuña (2 slides insertadas sobre Fenómeno de Gibbs en págs. 21–22).
- **Modalidad:** Presencial (+ actividades asíncronas en pág. 55: **E. Gago-Ribas Tema 8**, Hoja de Ejercicios Tema 6, Simulación Tema 6).
- **Archivos en `profesor/`:**
  - [Tema6_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema6_jm.pdf) (59 páginas físicas: slides `1/58` a `58/58`, con 2 slides insertadas de Carlos Vázquez en págs. 21–22 y salto de pie `47/58` $\to$ `50/58`).
  - [Tema 6- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%206-%20Hoja%20de%20ejercicios.pdf) (19 páginas, **35 ejercicios** detallados adaptados de Oppenheim 2.ª ed. Cap. 3 + referencia a **Gago-Ribas Vol. ST-II, ejercicios 4.7–4.10**).

---

## 2. Propósito y Rol en la Asignatura
Aplica directamente el marco de espacios de Hilbert y el Teorema de la Mejor Aproximación (Tema 2) a las señales periódicas continuas $f_0(x) \in \mathcal{P}(X_0)$ usando como base ortogonal las exponenciales armónicas $\{e^{jm\xi_0 x}\}$ (Tema 4). Introduce la descomposición espectral discreta $a(m) \in \mathcal{D}(\mathbb{Z})$, estudia rigurosamente la convergencia ($L^2_p$, Dirichlet y fenómeno de Gibbs), demuestra las propiedades operacionales y el **Teorema de Parseval**, extiende el DSF a **distribuciones periódicas** (obteniendo la **Fórmula de la Suma de Poisson**) y demuestra que las exponenciales complejas son **autofunciones de los SLI**, anticipando la función de transferencia $H(\xi)$ del Tema 7.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slides 3–4/58)*
   - Motivación: combinación lineal de funciones base exponenciales complejas en dimensión infinita, truncamiento y análisis de SLI.
2. **Definición** *(slides 5–12/58)*
   - Repaso del álgebra de $\mathcal{P}(X_0)$.
   - *Funciones base* $\{\phi(x;m)\} = \{e^{jm\xi_0 x}\}$ con $\xi_0 = \frac{2\pi}{X_0}$: pertenencia a $\mathcal{P}(X_0)$, norma $\|\phi\|^2 = X_0$ y ortogonalidad (Ejercicio).
   - *Expansión de funciones periódicas* y conexión con el Teorema de la Mejor Aproximación.
   - *Ecuaciones de análisis y síntesis* del DSF.
   - *Interpretación como operador:* $\mathbf{DSF}: \mathcal{P}(X_0) \to \mathcal{D}(\mathbb{Z})$ y $\mathbf{DSF}^{-1}: \mathcal{D}(\mathbb{Z}) \to \mathcal{P}(X_0)$ (no invertible en general por posibles diferencias de medida nula / no convergencia puntual).
   - Ejemplo visual: tren de triángulos periódico.
3. **Convergencia del DSF** *(slides 13–28/58 + 2 slides insertadas de Gibbs)*
   - *Análisis del error en el DSF truncado* $f_{0N}(x) = \sum_{m=-N}^N a(m)e^{jm\xi_0 x}$: error cuadrático $d_N^2 = E_0[f_0 - f_{0N}] \to 0$; análisis gráfico para tren de pulsos y tren de exponenciales; **Fenómeno de Gibbs** (sobreoscilación persistente $\approx 9\,\%$ del salto en discontinuidades, convergencia al valor medio en el salto, energía del error tendiendo a $0$).
   - *Criterios de convergencia del DSF* (condiciones suficientes, no necesarias):
     - Contraejemplo de no existencia: $f_0(x) = 1/x$ en $[0, X_0)$ ($a(0) \to \infty$).
     - **Criterio 1 ($f_0 \in L^2_p$):** energía finita por periodo $\implies$ convergencia en norma $L^2$.
     - **Criterio 2 (Condiciones de Dirichlet):** $f_0 \in L^1_p$, número finito de discontinuidades finitas y número finito de máximos/mínimos por periodo $\implies$ convergencia puntual en puntos de continuidad y al valor medio $\frac{1}{2}[f_0(x^+)+f_0(x^-)]$ en saltos.
     - Ejercicio de convergencia ($f_0(x) = 1/\sqrt{x}$ en $(0,1]$: cumple Dirichlet pero NO $L^2_p$!) y caso de funciones continuas de variación acotada (sin fenómeno de Gibbs).
4. **Propiedades del DSF** *(slides 29–34/58)*
   - *Propiedades generales* (tabla de 13 propiedades + simetrías par/impar).
   - *Teorema de Parseval (o Plancherel)* y ejemplo completo de reconstrucción por propiedades (Oppenheim Ej. 3.9, resuelto en slide 34/58).
5. **Ejemplos de DSFs** *(slides 35–50/58)*
   - *Señales sinusoidales:* $e^{jk\xi_0 x}$, $1$, $\cos(k\xi_0 x)$, $\sin(k\xi_0 x)$ + ejercicio combinado.
   - *Trenes de pulsos y triángulos:* $\Pi_{0,\Delta}(x) \leftrightarrow \frac{\Delta}{X_0}\operatorname{sinc}\!\left(m\pi\frac{\Delta}{X_0}\right)$ (demostrado), $\Lambda_{0,\Delta}(x) \leftrightarrow \frac{\Delta}{2X_0}\operatorname{sinc}^2\!\left(m\pi\frac{\Delta}{2X_0}\right)$ (demostrado por convolución periódica de pulsos), y **tren de exponenciales** $e^{-ax/X_0}$ en $[0,X_0)$ (resuelto).
   - *DSF de distribuciones periódicas:* definición de distribución periódica $D_0(x)$; tren de deltas $\delta_0(x) \leftrightarrow \frac{1}{X_0}$ y tren de derivadas $\delta_0'(x) \leftrightarrow j\frac{2\pi}{X_0^2}m$ (demostrados) + 3 ejercicios ($\delta_0''$, tren de deltas alterno $(-1)^m\delta(x-mX_0')$ y relación derivando un tren de pulsos).
   - *Fórmula de la Suma de Poisson:* $\sum_{m=-\infty}^\infty \delta(x-mX_0) = \frac{1}{X_0}\sum_{m=-\infty}^\infty e^{jm\xi_0 x}$.
6. **Relación entre el DSF y los SLI** *(slides 51–54/58)*
   - Exponenciales complejas como **autofunciones** de los SLI: $\mathbf{F}[e^{jm\xi_0 x}] = H(m\xi_0)e^{jm\xi_0 x}$.
   - Salida ante entrada periódica: $g_0(x) = \sum_{m=-\infty}^\infty b(m)e^{jm\xi_0 x}$ con **$b(m) = a(m)H(m\xi_0)$**, donde $H(\xi) = \int_{-\infty}^\infty h(x)e^{-j\xi x}\,dx$.
7. **Apéndices** *(slides 55–58/58)*
   - *Otras definiciones del DSF:* forma trigonométrica real (senos y cosenos $\alpha(m), \beta(m)$) y conversión con $a(m)$.
   - *Tasa de convergencia (suavidad):* relación entre clase de derivabilidad ($f_0 \notin C^0 \Rightarrow O(1/m)$; $f_0' \notin C^0 \Rightarrow O(1/m^2)$; $f_0'' \notin C^0 \Rightarrow O(1/m^3)$).

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Ecuaciones de análisis y síntesis ($\xi_0 = \frac{2\pi}{X_0}$):**
  $$a(m) = \frac{1}{X_0}\int_{\langle X_0 \rangle} f_0(x)e^{-jm\xi_0 x}\,dx, \qquad f_0(x) \approx \sum_{m=-\infty}^{\infty} a(m)e^{jm\xi_0 x}.$$
- **Propiedades clave del DSF (con $f_0 \leftrightarrow a(m)$ y $g_0 \leftrightarrow b(m)$):**
  - Linealidad; Desplazamiento $f_0(x-x_0) \leftrightarrow a(m)e^{-jm\xi_0 x_0}$; Modulación armónica $f_0(x)e^{jm_0\xi_0 x} \leftrightarrow a(m-m_0)$.
  - Conjugado $f_0^*(x) \leftrightarrow a^*(-m)$; Reflexión $f_0(-x) \leftrightarrow a(-m)$; Escalado $f_0(\alpha x)$ ($\alpha>0$) $\leftrightarrow a(m)$ con nuevo periodo $X_0' = X_0/\alpha$.
  - **Convolución periódica:** $f_0(x) * g_0(x) \leftrightarrow X_0 a(m)b(m)$.
  - **Producto:** $f_0(x)g_0(x) \leftrightarrow a(m)*b(m) = \sum_{k=-\infty}^\infty a(k)b(m-k)$.
  - **Derivada $n$-ésima:** $\frac{d^n f_0}{dx^n} \leftrightarrow (jm\xi_0)^n a(m)$.
  - **Integración** (solo si $\langle f_0 \rangle = a(0) = 0$): $\int f_0(x)\,dx \leftrightarrow \frac{1}{jm\xi_0}a(m)$ ($m\neq 0$).
  - **Producto escalar y Parseval:** $\langle f_0, g_0 \rangle = X_0\langle a, b \rangle$; $\quad E_0[f_0(x)] = \int_{\langle X_0 \rangle} |f_0(x)|^2\,dx = X_0\sum_{m=-\infty}^\infty |a(m)|^2 = X_0 E[a(m)]$.
  - **Simetrías:** Real $\iff a(m)=a^*(-m)$; Par $\iff a(m)=a(-m)$; Impar $\iff a(m)=-a(-m)$ (real y par $\Rightarrow a(m)$ real y par; real e impar $\Rightarrow a(m)$ imaginario puro e impar).
- **Pares transformados fundamentales (con $\operatorname{sinc}(u) = \frac{\sin u}{u}$):**
  - $\Pi_{0,\Delta}(x) \leftrightarrow \frac{\Delta}{X_0}\operatorname{sinc}\!\left(m\pi\frac{\Delta}{X_0}\right)$; $\quad \Lambda_{0,\Delta}(x) \leftrightarrow \frac{\Delta}{2X_0}\operatorname{sinc}^2\!\left(m\pi\frac{\Delta}{2X_0}\right)$.
  - $\delta_0(x) = \sum_n \delta(x-nX_0) \leftrightarrow \frac{1}{X_0}$; $\quad \delta_0'(x) \leftrightarrow j\frac{2\pi m}{X_0^2}$.
  - **Fórmula de la Suma de Poisson:** $\sum_{m=-\infty}^\infty \delta(x-mX_0) = \frac{1}{X_0}\sum_{m=-\infty}^\infty e^{jm\xi_0 x}$.
- **Relación con SLI:** $b(m) = a(m)H(m\xi_0)$, con $H(\xi) = \int_{-\infty}^\infty h(x)e^{-j\xi x}\,dx$.

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Notación:** $f_0(x) \in \mathcal{P}(X_0)$, coeficientes $a(m) \in \mathcal{D}(\mathbb{Z})$ (índice $m$, paréntesis), pulsación $\xi_0 = 2\pi/X_0$, $\operatorname{sinc}(u)=\sin(u)/u$, trenes $\Pi_{0,\Delta}(x), \Lambda_{0,\Delta}(x), \delta_0(x)$.
- **Erratas detectadas en `Tema6_jm.pdf` y Hoja 6 (¡corregir obligatoriamente en el libro!):**
  1. `Tema6_jm.pdf` slide 40/58 (pág. 42): en la demostración del tren de pulsos, el denominador escribe `$-jm\xi_0 x X_0$` (sobra la `$x$`).
  2. `Tema6_jm.pdf` slide 57/58 (pág. 58, **errata de signo importante**): al convertir DSF trigonométrico $\frac{\alpha(0)}{2} + \sum_{m=1}^\infty [\alpha(m)\cos(m\xi_0 x)+\beta(m)\sin(m\xi_0 x)]$ a exponencial, el profesor escribe $\beta(m)=\frac{a(m)-a(-m)}{j}$, $a(|m|)=\frac{\alpha(m)+j\beta(m)}{2}$ y $a(-|m|)=\frac{\alpha(m)-j\beta(m)}{2}$. **Lo correcto es el signo opuesto:** como $a(m)e^{jm\xi_0 x}+a(-m)e^{-jm\xi_0 x} = (a(m)+a(-m))\cos(m\xi_0 x) + j(a(m)-a(-m))\sin(m\xi_0 x)$, se tiene $\beta(m) = j[a(m)-a(-m)] = \frac{a(-m)-a(m)}{j}$, y por tanto **$a(|m|) = \frac{\alpha(m)-j\beta(m)}{2}$**, **$a(-|m|) = \frac{\alpha(m)+j\beta(m)}{2}$** (verificable con $\sin(\xi_0 x)$: $\beta(1)=1 \Rightarrow a(1)=\frac{1}{2j}=-\frac{j}{2}$!).
  3. `Tema 6- Hoja de ejercicios.pdf` Ej. 34a (pág. 17): escribe $\frac{\partial E}{\partial b(m)}=0$ dos veces (la segunda debe ser $\frac{\partial E}{\partial c(m)}=0$).

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Demostrar la ortogonalidad de $\{e^{jm\xi_0 x}\}$ en $\mathcal{P}(X_0)$, derivar $a(m)$ desde el Teorema de la Mejor Aproximación y convertir entre formas exponencial, trigonométrica ($\alpha, \beta$) y módulo-fase ($A(m)\cos(m\xi_0 x+\phi(m))$).
- [ ] Distinguir convergencia en $L^2_p$ vs convergencia puntual (Condiciones de Dirichlet), analizar ejemplos límite ($1/x$ vs $1/\sqrt{x}$), explicar el fenómeno de Gibbs y relacionar suavidad ($C^k$) con tasa de decaimiento $O(1/m^{k+1})$.
- [ ] Calcular DSF de señales por tres estrategias: (a) Euler/inspección, (b) integral directa, (c) propiedades (derivación distribucional hasta obtener deltas, traslación, escalado, producto/convolución).
- [ ] Reconstruir señales periódicas a partir de restricciones parciales (realidad, paridad, simetría de media onda $f_0(x)=-f_0(x+X_0/2)$, soporte de $a(m)$, energía por Parseval).
- [ ] Calcular DSF de distribuciones periódicas ($\delta_0, \delta_0', \delta_0''$, trenes alternos) y manejar la Fórmula de la Suma de Poisson.
- [ ] Calcular la respuesta de un SLI (dado por $h(x)$, $H(\xi)$ o una EDO/circuito RL–RLC) ante entradas periódicas usando $b(m)=a(m)H(m\xi_0)$, y justificar por qué las exponenciales complejas son las únicas autofunciones universales de los SLI.

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema6_jm.pdf`)
- *Slide 7:* Ortogonalidad y norma de $\{e^{jm\xi_0 x}\}$.
- *Slide 27:* Convergencia de $f_0(x) = 1/\sqrt{x}$ en $(0,1]$ (Dirichlet sí, $L^2_p$ no).
- *Slides 33–34:* Reconstrucción de señal real $X_0=4$ por propiedades y Parseval (Opp. Ej. 3.9, resuelto).
- *Slide 39:* DSF de $2 + \cos(\xi_0 x) + \cos^2(2\xi_0 x) + \sin(2\xi_0 x)$.
- *Slide 43:* DSF resuelto de tren de exponenciales $e^{-ax/X_0}$ en $[0, X_0)$.
- *Slide 47:* Tres ejercicios sobre distribuciones periódicas: $\delta_0''(x)$, tren alterno $\sum(-1)^m\delta(x-mX_0')$ y derivación de tren de pulsos.

### Hoja de ejercicios (`Tema 6- Hoja de ejercicios.pdf`, 35 ejercicios de Oppenheim Cap. 3 + 4 de Gago-Ribas ST-II)
- **Conversión exponencial $\leftrightarrow$ coseno-fase y cálculo directo (Ejs. 1–3, 13–15, 28, 30):** Opp. 3.1, 3.3, 3.4, 3.21, 3.22 (gráficos + $e^{-x}$ + seno semirrectificado), 3.23 (síntesis inversa con $\operatorname{sinc}$ y coeficientes periódicos), 3.47 ($\cos(2\pi x)$ tratado con periodo $3$), 3.62 (rectificador de onda completa $|\cos x|$).
- **Propiedades, derivación distribucional, multiplicación y simetrías (Ejs. 4–7, 16–17, 21–27):**
  - *Simetrías y reconstrucción por Parseval:* Opp. 3.5, 3.6, 3.8, 3.40, 3.41 (coeficientes periódicos $a(m)=a(m+2)$!), 3.42 (demostraciones de simetría), 3.43 (señales **armónicas impares** $f_0(x)=-f_0(x+X_0/2)$ y condiciones de periodo fundamental), 3.44, 3.45 (forma seno-coseno y partes par/impar).
  - *Truco de derivación y multiplicación:* Opp. 3.7 y 3.24 (hallar $a(m)$ derivando $f_0$ hasta pulsos/deltas), Opp. 3.25 y 3.46 (propiedad de multiplicación $a*b$ y demostración de Parseval).
- **SLI, autofunciones, filtros y circuitos RL/RLC (Ejs. 8–12, 18–20, 29, 31–32):**
  - *Filtrado y respuesta $b(m)=a(m)H(m\xi_0)$:* Opp. 3.13 ($H(\xi)=4\operatorname{sinc}(4\xi)$), 3.15 y 3.35 (filtros ideales LP/HP con salida igual a la entrada), 3.33 (EDO 1.er orden), 3.34 ($h(x)=e^{-4|x|}$ ante tren de deltas, alterno y tren de pulsos), 3.63 (ancho de banda $W$ para conservar $90\,\%$ de la energía vía Parseval).
  - *Circuitos sencillos:* Opp. 3.19 (RL) y 3.20 (RLC) $\to$ EDO $\to$ $H(\xi)$ con entrada $e^{j\xi_0 x}$.
  - *Teoría de autofunciones:* Opp. 3.17 (descartar SLI por fallo de autofunción), 3.61 (unicidad de $e^{sx}$ como autofunción universal de todos los SLI), 3.64 (autofunciones $x^m$ de un sistema lineal **variante** de Euler-Cauchy).
- **Ortogonalidad general, mejor aproximación y geometría (Ejs. 33–35):** Opp. 3.65 (ortogonalidad general + filtro adaptado), 3.66 (mejor aproximación con funciones de Walsh vs no ortogonalidad de polinomios de Taylor), 3.68 (descriptores de Fourier de un contorno cerrado en polares $r(\theta)$).
- **Referencia Gago-Ribas Vol. ST-II:** Ejercicios 4.7, 4.8, 4.9 y 4.10.

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 6
- **Desarrollo en Serie de Fourier en variable continua (CTFS):** base ortogonal $\{e^{jm\xi_0 x}\}$, ecuaciones análisis/síntesis, forma trigonométrica y módulo-fase.
- **Convergencia y error:** truncamiento, fenómeno de Gibbs ($\approx 9\,\%$), $L^2_p$, condiciones de Dirichlet, contraejemplos ($1/x$, $1/\sqrt{x}$), tasa de decaimiento $O(1/m^k)$.
- **Propiedades completas y Teorema de Parseval**, pares clásicos (sinusoides, tren de pulsos $\operatorname{sinc}$, tren de triángulos $\operatorname{sinc}^2$, tren de exponenciales, rectificadores).
- **DSF de distribuciones periódicas** ($\delta_0, \delta_0', \delta_0''$) y **Fórmula de la Suma de Poisson**.
- **Respuesta de SLI continuos a entradas periódicas** ($b(m)=a(m)H(m\xi_0)$, autofunciones, filtros ideales, EDOs lineales sencillas / RL–RLC básicos).
- **Correspondencia esperada en libros:**
  - *Gago-Ribas (Vol. ST-I):* **Capítulo 8** (referenciado explícitamente en `Tema6_jm.pdf` pág. 55).
  - *Oppenheim (2.ª ed.):* **Capítulo 3, secciones 3.0–3.5 y 3.8** (solo la parte de tiempo continuo).
  - *Soliman & Srinath / Hsu:* Capítulos dedicados a **Series de Fourier en tiempo continuo**.

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 6? | Tema correcto |
| :--- | :--- | :--- |
| Series de Fourier de **tiempo discreto** (Oppenheim Sec. 3.6–3.7) | Se estudian en bloque separado en la Parte III. | **Tema 9** |
| Transformada de Fourier de señales aperiódicas o de señales periódicas como tren de deltas en $\xi$ | Aunque se anticipe $H(\xi)$ como integral, la TF completa es el tema siguiente. | **Tema 7** |
| Análisis avanzado de circuitos eléctricos (diagramas de Bode detallados, circuitos de orden superior) | En Tema 6 solo se usan RL/RLC de 1.er y 2.º orden para extraer $H(\xi)$ desde una EDO simple. | **Excluido** |
