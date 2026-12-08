# Guía del Tema 3: Espacios de Operadores (Sistemas)

## 1. Ficha del Tema
- **Bloque:** Parte I — Introducción y Análisis General.
- **Título oficial:** *Operadores y Sistemas — Tema 3* (en programa: *Espacios de operadores (sistemas)*).
- **Profesor / Autor en diapositivas:** Jaime Laviada (diapositivas) / Carlos Vázquez Antuña (actividades asíncronas).
- **Modalidad:** Presencial (+ actividades asíncronas: Gago-Ribas Cap. 3, Hoja Tema 3, Simulación Tema 3).
- **Archivos en `profesor/`:**
  - [Tema3_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema3_jm.pdf) (**59 páginas reales** sobre un mazo numerado hasta `/ 71`).
    - **⚠️ Alerta de páginas omitidas en el PDF:** falta la slide `19/71` (probable ejemplo del depósito a plazo fijo) y faltan las slides `61/71`–`71/71`, correspondientes a toda la **Sección 5: Operador correlación** (*Correlación cruzada* y *Ejemplo*), que sí consta en el índice del PDF y se ejercita en la Hoja de ejercicios.
  - [Tema 3- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%203-%20Hoja%20de%20ejercicios.pdf) (7 páginas, **31 ejercicios**: 17 sobre sistemas + 14 sobre convoluciones y correlación, todos adaptados de Oppenheim 2.ª ed.).
  - [Tema3ActividadesAsincronas.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema3ActividadesAsincronas.pdf) (1 página; además define el contenido asíncrono del **Tema 4**).

---

## 2. Propósito y Rol en la Asignatura
Formaliza el concepto de **sistema** dentro de la teoría de aplicaciones entre espacios de señal (distinguiendo funcionales, formas bilineales y operadores), define y entrena rigurosamente las **6 propiedades básicas de los sistemas** (linealidad, invarianza, memoria, invertibilidad, causalidad y estabilidad BIBO), introduce sus interconexiones e introduce los operadores bivariantes **convolución** (aperiódica, periódica y circular, en VC y VD) y **correlación** (cruzada y autocorrelación) como operadores puros entre señales, **antes** de vincular la convolución con la respuesta al impulso en el Tema 5.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slides 6–7/71)*
   - Concepto de sistema SISO como modelo de caja negra descrito por un operador.
2. **Aplicaciones entre Espacios de Señal** *(slides 8–14/71)*
   - **Funcionales** ($F: V_K \to K$, funcional lineal; ejemplos: norma, energía, anticipo de distribuciones).
   - **Formas bilineales y multilineales** ($F: V_{K_1} \times W_{K_2} \to \tilde{K}$; ejemplo: producto escalar).
   - **Operadores** ($F: V_{K_1} \to W_{K_2}$, operador lineal, 6 ejemplos explícitos VC/VD; mención a transformadas como operadores).
   - Esquema resumen de aplicaciones entre $\mathcal{S}(\mathbb{R}), \mathcal{P}(X_0), \mathcal{D}(\mathbb{Z}), \mathcal{D}(N_0)$.
3. **Sistemas** *(slides 15–38/71)*
   - *Ejemplos físicos de sistemas* (slides 16–19/71): circuito RC, fuerza/aceleración mecánica, potencial eléctrico de carga lineal y depósito a plazo fijo.
   - *Propiedades básicas de los sistemas* (slides 20–37/71): cuantificador universal ($\forall$ señales) y refutación por contraejemplo.
     1. **Linealidad** (superposición discreta e integral continua; entrada nula $\Rightarrow$ salida nula).
     2. **Invarianza** (traslación temporal/espacial; ejemplo físico de espacio libre homogéneo vs presencia de conductor).
     3. **Memoria** (instantáneo/sin memoria vs con memoria; resistencia vs condensador).
     4. **Invertibilidad** (existencia de $F^{-1}$ e inyectividad).
     5. **Causalidad** (relevancia en dominio temporal; todo sistema sin memoria es causal).
     6. **Estabilidad BIBO** (entrada acotada $\Rightarrow$ salida acotada).
   - *Interconexiones entre sistemas* (slide 38/71): serie (cascada), paralelo y realimentado.
4. **Operador Convolución** *(slides 39–60/71)*
   - Definición como operador bivariante y bilineal $c(\tau) = (a*b)(\tau)$.
   - *Convolución para señales aperiódicas* (VC y VD): definición, algoritmo gráfico en 4 pasos (reflejar, desplazar, multiplicar, integrar/sumar), determinación de soportes y ejemplos gráficos paso a paso (VC y VD).
   - *Convolución para señales periódicas* en $\mathcal{P}(X_0)$ y $\mathcal{D}(N_0)$: definición, periodificación $a_{0,p}(\tau)$, **convolución circular** $a(\tau) \circledast b(\tau)$, conservación de la periodicidad y ejemplo resuelto completo ($f_0(x)=x$ en $(0,1]$ con $\cos(2\pi x)$).
   - *Propiedades de la convolución:* conmutativa, asociativa (con Fubini), distributiva, equivarianza ante traslaciones y homogeneidad.
5. **Operador Correlación** *(slides 61–71/71 omitidas del PDF, cubiertas en Hoja 3 y Gago-Ribas Cap. 3)*
   - Correlación cruzada $R_{fg}(x)$ y autocorrelación $R_f(x)$ (VC y VD), propiedades de simetría/traslación y relación con la convolución.

---

## 4. Conceptos Básicos, Definiciones y Fórmulas Clave
- **Linealidad:** $F[\alpha a_1(\tau) + \beta a_2(\tau)] = \alpha F[a_1(\tau)] + \beta F[a_2(\tau)]$ (aditividad + homogeneidad). Consecuencia necesaria: $F[0] = 0$.
- **Invarianza:** $b(\tau) = F[a(\tau)] \implies F[a(\tau - \tau_0)] = b(\tau - \tau_0), \; \forall \tau_0$.
- **Sin memoria:** $b(\tau_0)$ depende únicamente de $a(\tau_0)$.
- **Invertibilidad:** $\exists F^{-1}$ tal que $F^{-1}[F[a]] = a \iff$ aplicación inyectiva (para sistemas lineales, equivale a $F[a]=0 \Rightarrow a=0$).
- **Causalidad:** $b(\tau_0)$ depende solo de $a(\tau)$ para $\tau \le \tau_0$ (para sistemas lineales, equivale a: $a(\tau)=0\;\forall\tau<\tau_0 \Rightarrow b(\tau)=0\;\forall\tau<\tau_0$).
- **Estabilidad BIBO:** $|a(\tau)| \le A < \infty \;\forall\tau \implies \exists B < \infty$ tal que $|b(\tau)| \le B \;\forall\tau$.
- **Convolución lineal (aperiódica):**
  $$c(x) = f(x)*g(x) = \int_{-\infty}^{\infty} f(x')g(x-x')\,dx', \qquad c(n) = x(n)*y(n) = \sum_{n'=-\infty}^{\infty} x(n')y(n-n').$$
- **Convolución periódica (y circular vía periodificación):**
  $$c_0(x) = \int_{\langle X_0 \rangle} f_0(x')g_0(x-x')\,dx', \qquad c_0(n) = \sum_{n'=\langle N_0 \rangle} x_0(n')y_0(n-n').$$
- **Propiedades clave de la convolución:**
  - Soportes: si $\operatorname{supp}(f) \subseteq [a,b]$ y $\operatorname{supp}(g) \subseteq [c,d]$, entonces $\operatorname{supp}(f*g) \subseteq [a+c, b+d]$.
  - Área: $\int (f*g)(x)\,dx = \left(\int f\right)\left(\int g\right)$.
  - Traslación: $f(x-x_1)*g(x-x_2) = (f*g)(x-x_1-x_2)$.
- **Correlación cruzada y autocorrelación:**
  $$R_{fg}(x) = \int_{-\infty}^{\infty} f(x+x')g^*(x')\,dx' = f(x) * g^*(-x), \qquad R_f(x) = R_{ff}(x).$$

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Operadores:** $F[\cdot]$ o $F(\cdot)$ (operador desplazamiento $D_1[\cdot]$); convolución $*$, convolución circular $\circledast$.
- **Correlación:** $R_{fg}(x) = \int_{-\infty}^\infty f(x+x')g^*(x')\,dx'$ (¡ojo al signo $+x'$ y al conjugado en el segundo factor $g^*$!).
- **Erratas detectadas en `Tema3_jm.pdf` y Hoja 3:**
  1. `Tema3_jm.pdf` slide 51/71: en la periodificación $a_{0,p}(\tau) = \sum_{m=-\infty}^\infty a(\tau - n\tau_0)$ hay desajuste de índice ($m$ vs $n$).
  2. `Tema 3- Hoja de ejercicios.pdf`: Ej. 3.3 mezcla $f(x)$ con $|x(n)|<B$; Ej. 6.6 escribe $f(x)=f(x/3)$ por $g(x)=f(x/3)$; Ej. 6.7 escribe $df(x)/cx$ por $dx$; Ej. 7.2 escribe $g(x)=\cos(g(x))$ por $\cos(f(x))$; Ej. 7.4 repite la variable muda en $\int_{-\infty}^x f(x)\,dx$.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Clasificar una aplicación entre espacios como funcional, forma bilineal u operador, y comprobar si es lineal.
- [ ] Demostrar rigurosamente (para toda señal) o refutar (con un contraejemplo explícito y limpio) cada una de las 6 propiedades de sistemas (linealidad, invarianza, memoria, invertibilidad, causalidad, BIBO), tanto en VC como en VD.
- [ ] Analizar la conservación o pérdida de propiedades bajo interconexiones en serie, paralelo y realimentación (incluyendo el fallo de conmutatividad en cascadas no lineales o variantes).
- [ ] Calcular convoluciones analíticas y gráficas (aperiódicas, periódicas y circulares) en VC y VD, acotar soportes, demostrar propiedades (conmutativa, asociativa, distributiva, área) y resolver deconvoluciones elementales.
- [ ] Calcular correlaciones cruzadas y autocorrelaciones, demostrar sus propiedades (simetría $R_{fg}(x)=R_{gf}^*(-x)$, paridad, desplazamientos) y reconocer el principio del filtro adaptado (funciones de Walsh).

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema3_jm.pdf`)
- **Baterías de propiedades (slides 22, 27, 29, 31, 34, 37):** 25 sistemas cortos evaluando cada una de las 6 propiedades (derivador, valor absoluto, desplazamiento afín $x(n)+K$, primera diferencia, sistema a trozos no lineal, truncamiento, suma de señal fija, acumulador, $f(2x)$, $x(n)^2$, media móvil centrada, $nx(n)$, depósito a plazo fijo, integrador, $e^{f(x)}$) + demostración de $a(\tau)=0 \Rightarrow b(\tau)=0$.
- **Convolución (slides 42, 44–49, 52–60):** Soportes de $f*g$ en VC y VD; ejemplos gráficos paso a paso (VC y VD); periodicidad de la convolución; convolución periódica resuelta de $x$ en $(0,1]$ con $\cos(2\pi x)$ y propuesta de $e^x$ en $(0,1]$ con $\cos(2\pi x)$; demostración de propiedades (con Fubini).

### Hoja de ejercicios (`Tema 3- Hoja de ejercicios.pdf`, 31 ejercicios — Oppenheim Caps. 1 y 2)
- **Bloque 1 — Sistemas (Ejs. 1–17, Oppenheim Cap. 1):**
  - *Interconexiones y conmutatividad:* Ejs. 1 (Opp. 1.15), 13 (Opp. 1.42: cascada de LTI, de no lineales y expansor–FIR–diezmador), 17 (Opp. 1.46: sistema discreto realimentado recursivo).
  - *Baterías de las 6 propiedades:* Ejs. 2 (Opp. 1.17: $f(\sin x)$), 3 (Opp. 1.18: media móvil centrada y cota BIBO), 4 (Opp. 1.19), 6 (Opp. 1.27: 7 sistemas VC completos), 7 (Opp. 1.30: **14 sistemas** de invertibilidad), 11 (Opp. 1.40: aditividad vs homogeneidad), 12 (Opp. 1.41: invarianza con $g(n)$), 14 (Opp. 1.43: periodicidad bajo invarianza), 15 (Opp. 1.44: caracterización equivalente de causalidad e invertibilidad en sistemas lineales).
  - *Superposición e invarianza operativas:* Ejs. 5 (Opp. 1.20: respuesta a $\cos(2x)$ y $\cos(2x-1)$ desde $e^{\pm j2x}$), 8 (Opp. 1.31, gráfico: construir respuestas LTI sumando y desplazando pulsos), 9 (Opp. 1.36: muestreo de $e^{j\xi_0 x}$ y condición de periodicidad).
  - *Correlación:* Ejs. 10 (Opp. 1.37: propiedades de $R_{fg}$ y $R_f$) y 16 (Opp. 1.45: $R_{hf}$ vs $R_{fh}$ como sistemas).
- **Bloque 2 — Convoluciones (Ejs. 18–31, Oppenheim Cap. 2):**
  - *Cálculo de soportes y límites:* Ejs. 18 (Opp. 2.2), 19 (Opp. 2.5), 21 (Opp. 2.9), 23 (Opp. 2.16: V/F sobre soportes e inversión).
  - *Convoluciones analíticas y gráficas:* Ejs. 20 (Opp. 2.6: exponencial anticausal * escalón), 22 (Opp. 2.10: dos pulsos continuos de ancho $1$ y $\alpha$), 24 (Opp. 2.21: 4 convoluciones discretas incluidas exponenciales y trenes gráficos), 25 (Opp. 2.26: asociatividad con triple convolución), 28 (Opp. 2.42: pulso centrado * $e^{j\xi_0 x}$).
  - *Teoremas y aplicaciones:* Ejs. 26 (Opp. 2.27: teorema del área), 27 (Opp. 2.41: deconvolución discreta), 29 (Opp. 2.50: el inverso de un SLI es SLI), 30 (Opp. 2.63: ecuación en diferencias de una hipoteca a 30 años), 31 (Opp. 2.66: funciones de Walsh y maximización de convolución / filtro adaptado).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 3
- **Teoría de operadores:** funcionales, formas bilineales, operadores entre espacios de señales.
- **Sistemas y sus 6 propiedades básicas:** linealidad, invarianza, memoria, invertibilidad, causalidad, estabilidad BIBO, e interconexiones (serie, paralelo, realimentación).
- **Operador convolución** (aperiódica/lineal, periódica y circular en VC y VD): definición, cálculo gráfico y analítico, soportes y propiedades algebraicas.
- **Operador correlación** (cruzada y autocorrelación): definición, propiedades y relación con convolución (clave para cubrir las slides 61–71 ausentes del PDF!).
- **Correspondencia esperada en libros:**
  - *Gago-Ribas (Vol. ST-I):* **Capítulo 3 completo** (incluyendo su sección de correlación para suplir las slides 61–71 faltantes).
  - *Oppenheim:* Secciones **1.5–1.6** (sistemas, interconexiones, 6 propiedades) + **2.1–2.3 solo** en lo tocante a la operación matemática de convolución y sus propiedades + problemas de correlación (1.37, 1.45, 2.66).
  - *Soliman & Srinath / Hsu:* Propiedades de sistemas, interconexiones, convolución (lineal/periódica) y correlación.

### Qué NO incluir (Exclusiones y Fronteras Críticas)
| Contenido en libros | ¿Por qué se excluye del Tema 3? | Tema correcto |
| :--- | :--- | :--- |
| Caracterización de SLI mediante **respuesta al impulso** $h(x)=L[\delta(x)]$, $g=f*h$, y criterios de causalidad/estabilidad/memoria/invertibilidad en función de $h(x)$ | En este temario **no** se introduce hasta tener definida formalmente $\delta(x)$ como distribución. | **Tema 5** (VC y presentación de $\delta(n)$) y **Tema 8** (VD) |
| Ecuaciones en diferencias lineales y su resolución sistemática (homogénea + particular + reposo inicial) | Se trabajan a fondo en VD (salvo la aplicación concreta de la hipoteca). | **Tema 8** |
| Análisis de SLI en el dominio frecuencial ($H(\xi)$, $H(\Omega)$, $H(s)$) | Pertenece a los temas de Fourier y Laplace. | **Temas 6, 7, 9, 10** y **Anexo 1** |
