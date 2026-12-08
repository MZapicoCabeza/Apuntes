# Guía del Tema 2: Espacios de Funciones (Señales)

## 1. Ficha del Tema
- **Bloque:** Parte I — Introducción y Análisis General.
- **Título oficial:** *Tema 2: Espacios de Señales* (en programa: *Espacios de funciones (señales)*).
- **Profesor / Autor en diapositivas:** Carlos Vázquez Antuña (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** Presencial (+ actividades asíncronas: Gago-Ribas Cap. 2, Hoja de Ejercicios Tema 2 y Simulación Tema 2).
- **Archivos en `profesor/`:**
  - [Tema2.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema2.pdf) (74 páginas: portada + slides `1/66` a `65/66` + portadillas + pág. 74 Actividades Asíncronas).
  - [Tema 2- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%202-%20Hoja%20de%20ejercicios.pdf) (3 páginas, 14 ejercicios: adaptados de Oppenheim Cap. 1 + ejercicios teóricos de normas/métricas + cálculos $L^2/\ell^2$ de Gago-Ribas).

---

## 2. Propósito y Rol en la Asignatura
Construye el andamiaje matemático de **Análisis Funcional** sobre el que descansa toda la asignatura: define las señales como vectores en espacios de Hilbert ($L^2$ en VC y espacios de secuencias en VD), demuestra el **Teorema de la Mejor Aproximación** (pieza clave que justifica los Desarrollos en Serie de Fourier de los Temas 6 y 9), establece las descomposiciones por simetría (real/imaginaria, par/impar, hermítica/antihermítica), los parámetros característicos (valor medio, potencia instantánea, energía y potencia media) y las transformaciones básicas sobre la variable independiente.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slides 2–6/66)*
   - Definición formal de señal como función $a: K_1 \to K_2$ y tabla de notaciones según $K_1, K_2$.
   - Clasificación de señales: VC vs VD, reales vs complejas, escalares vs vectoriales, unidimensionales vs multidimensionales, y según el dominio de definición (finitas, a derechas, a izquierdas, indefinidas).
2. **Espacios Vectoriales** *(slides 7–21/66)*
   - Definición de espacio vectorial $V_K$ (leyes interna y externa).
   - Operaciones complementarias: **producto escalar** (espacio pre-Hilbert), **norma** y norma inducida, **métrica** y métrica natural inducida.
   - Combinación lineal, independencia lineal, base, dimensión, bases ortogonales y ortonormales, y cálculo de coeficientes en base ortogonal.
   - **Teorema de la Mejor Aproximación** en subespacios de dimensión finita (enunciado, demostración completa paso a paso con Teorema de Pitágoras, consideraciones y Ejemplo 2.1 en $\mathbb{R}^3$).
3. **Espacios Vectoriales de Dimensión Infinita** *(slides 22–35/66)*
   - Limitaciones de la combinación lineal infinita (Ejemplo 2.2 en $\mathbb{R}^\infty$).
   - **Bases de Hamel** (definición, Ejemplo 2.3, axioma de elección).
   - Combinación lineal de infinitos elementos vía límite de sumas parciales en métrica/norma; **Bases de Hilbert** (ortonormales) y densidad de $\operatorname{gen}\{B\}$ (Ejemplo 2.4).
   - Extensión del **Teorema de la Mejor Aproximación** a subespacios de dimensión infinita numerable (monotonía y acotación de $\|\vec{p}_n\|^2 \le \|\vec{a}\|^2$, desigualdad tipo Bessel).
   - **Secuencias de Cauchy, Completitud** (Ejemplo 2.5: $\mathbb{Q}_\mathbb{Q}$ incompleto vs $\mathbb{R}_\mathbb{Q}$ completo) y definición de **Espacio de Hilbert $H_K$**.
4. **Espacios de Señales** *(slides 36–48/66)*
   - Señales como vectores (operaciones punto a punto).
   - **Variable Continua:** $\mathcal{P}(X_0)$ ($\mathcal{P}(X_0) \subset \mathcal{P}(mX_0)$), $\mathcal{S}(-\infty,\infty)$ y $\mathcal{S}(a,b)$ con producto escalar, norma y distancia.
   - **Construcción de un Espacio de Hilbert en VC:** incompletitud de $\mathcal{S}(-\infty,\infty)$ y $\mathcal{P}(X_0)$ (Ejemplo 2.6: $f_n(x)=x^{1/n}$ en $[0,1]$ convergiendo a una función discontinua), limitaciones de la integral de Riemann, salto a la **integral de Lebesgue** y espacios **$L^2(X_0)$ y $L^2(-\infty,\infty)$** mediante clases de equivalencia salvo conjuntos de medida nula (Ejercicio 2.1).
   - **Variable Discreta:** $\mathcal{D}(N_0)$, $\mathcal{D}(-\infty,\infty)$ y $\mathcal{D}[N_1, N_2]$ con producto escalar, norma y métrica.
5. **Descomposición de Señales** *(slides 49–53/66)*
   - Real e imaginaria ($a_r, a_i$).
   - Par e impar ($a_e, a_o$, Ejercicios 2.2 y 2.3).
   - Hermítica y antihermítica ($a_h, a_{ah}$, Ejercicios 2.4 y 2.5).
6. **Parámetros de Interés de una Señal** *(slides 54–58/66)*
   - Valor medio $\langle a(\tau) \rangle$ en los 6 espacios (Ejercicio 2.6).
   - Potencia instantánea $P[a(\tau)]$.
   - Energía $E[a(\tau)]$ y energía por periodo $E_0[a_0(\tau)]$.
   - Potencia media $\langle P[a(\tau)] \rangle$ (señales de energía vs señales de potencia).
7. **Operaciones Básicas con Señales** *(slides 59–65/66)*
   - Suma y producto por escalar complejo $A = |A|e^{j\phi_A}$ (Ejemplo 2.7: $A = j0{,}5$).
   - Desplazamientos $a(\tau + \tau_0)$ y abatimientos (reflexiones) $a(-\tau)$.
   - Cambios de escala en VC ($f(ax)$: compresión/expansión) y en VD (diezmado $x(nN)$ y ensanchamiento con adición de ceros $x(n/N)$).
   - Combinación de operaciones (no conmutatividad entre desplazamiento y abatimiento/escalado).

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Producto escalar** (lineal en el 1.er argumento, antilineal en el 2.º):
  - En $\mathcal{S}(-\infty,\infty)$ / $L^2(-\infty,\infty)$: $\langle f, g \rangle = \int_{-\infty}^\infty f(x)g^*(x)\,dx$.
  - En $\mathcal{P}(X_0)$ / $L^2(X_0)$: $\langle f_0, g_0 \rangle = \int_{\langle X_0 \rangle} f_0(x)g_0^*(x)\,dx$.
  - En $\mathcal{D}(-\infty,\infty)$: $\langle x, y \rangle = \sum_{n=-\infty}^\infty x(n)y^*(n)$.
  - En $\mathcal{D}(N_0)$: $\langle x_0, y_0 \rangle = \sum_{n=\langle N_0 \rangle} x_0(n)y_0^*(n)$.
- **Norma y métrica inducidas:** $\|\vec{a}\| = \langle \vec{a}, \vec{a} \rangle^{1/2}$, $d(\vec{a}, \vec{b}) = \|\vec{a} - \vec{b}\|$.
- **Teorema de la Mejor Aproximación:** Dada una base ortogonal $\{\vec{u}_i\}$ de un subespacio $S$, la proyección óptima es
  $$\vec{p} = \sum_i \frac{\langle \vec{a}, \vec{u}_i \rangle}{\|\vec{u}_i\|^2}\vec{u}_i,$$
  cumpliendo $(\vec{a} - \vec{p}) \perp \vec{u}_j$ y $\|\vec{a} - \vec{p}\| < \|\vec{a} - \vec{w}\|$ para todo $\vec{w} \in S \setminus \{\vec{p}\}$. En dimensión infinita numerable, $\|\vec{p}_n\|^2 = \sum_{i=-n}^n \frac{|\langle \vec{a}, \vec{u}_i\rangle|^2}{\|\vec{u}_i\|^2} \le \|\vec{a}\|^2$.
- **Descomposiciones unificadas:**
  - Real / imaginaria: $a_r(\tau) = \frac{1}{2}[a(\tau)+a^*(\tau)]$, $a_i(\tau) = \frac{1}{2}[a(\tau)-a^*(\tau)]$ *(nótese que $a_i$ incluye la $j$ de modo que $a = a_r + a_i$)*.
  - Par / impar: $a_e(\tau) = \frac{1}{2}[a(\tau)+a(-\tau)]$, $a_o(\tau) = \frac{1}{2}[a(\tau)-a(-\tau)]$.
  - Hermítica / antihermítica: $a_h(\tau) = \frac{1}{2}[a(\tau)+a^*(-\tau)]$, $a_{ah}(\tau) = \frac{1}{2}[a(\tau)-a^*(-\tau)]$.
- **Parámetros característicos:**
  - Valor medio: $\frac{1}{b-a}\int_a^b f(x)\,dx$, $\lim_{b\to\infty}\frac{1}{2b}\int_{-b}^b f(x)\,dx$, $\frac{1}{X_0}\int_{\langle X_0\rangle} f_0(x)\,dx$ (y análogos discretos con $\frac{1}{N_2-N_1+1}$, $\lim_{N\to\infty}\frac{1}{2N+1}\sum_{-N}^N$, $\frac{1}{N_0}\sum_{\langle N_0\rangle}$).
  - Potencia instantánea: $P[a(\tau)] = |a(\tau)|^2$.
  - Energía: $E[a(\tau)] = \|a(\tau)\|^2$ (en periódicas, energía por periodo $E_0[a_0(\tau)] = \|a_0(\tau)\|^2$).
  - Potencia media: $\langle P[a(\tau)] \rangle = \langle |a(\tau)|^2 \rangle$.

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Espacios:** $\mathcal{P}(X_0)$, $\mathcal{S}(-\infty,\infty)$, $\mathcal{S}(a,b)$, $L^2(X_0)$, $L^2(-\infty,\infty)$, $\mathcal{D}(N_0)$, $\mathcal{D}(-\infty,\infty)$, $\mathcal{D}[N_1,N_2]$.
- **Señal periódica:** siempre con subíndice cero $f_0(x)$ o $x_0(n)$, periodo $X_0$ o $N_0$.
- **Erratas detectadas en `Tema2.pdf` y Hoja 2 (corregir siempre en el libro):**
  1. `Tema2.pdf` slide 3/66: dice "$K_2 = \mathbb{Z}$ Función compleja" $\to$ debe ser $K_2 = \mathbb{C}$.
  2. `Tema2.pdf` slide 39/66: en $\mathcal{S}(-\infty,\infty)$ escribe $f_0(x)$ $\to$ debe ser $f(x)$.
  3. `Tema2.pdf` slide 47/66: en $\mathcal{D}(N_0)$ los sumatorios llevan $n=\langle X_0\rangle$ $\to$ debe ser $n=\langle N_0\rangle$.
  4. `Tema2.pdf` slide 52/66: antihermítica escrita como $a_{ah}(\tau)=-a_{ah}(-\tau)$ sin conjugado $\to$ debe ser $a_{ah}(\tau)=-a_{ah}^*(-\tau)$.
  5. `Tema2.pdf` slide 55/66: Ej. 2.6.1 dice $x(n)=2x^2+3$ $\to$ debe ser $2n^2+3$.
  6. `Tema2.pdf` slide 57/66: $E[x(n)]$ en $\mathcal{D}(-\infty,\infty)$ tiene límite inferior $n=\infty$ $\to$ debe ser $n=-\infty$.
  7. `Tema2.pdf` slide 58/66: $\langle P[x_0(n)]\rangle$ en $\mathcal{D}(N_0)$ lleva factor $\frac{1}{2N_0+1}$ $\to$ debe ser $\frac{1}{N_0}$ (confirmado correcto en `Tema8_jm.pdf` p. 5).
  8. `Tema 2- Hoja de ejercicios.pdf` Ej. 6.6 (Oppenheim 1.25f): aparece $\sum_{n=-\infty}^\infty e^{2x-n}$ sin escalón ni signo negativo (en Oppenheim original es $\sum_{n=-\infty}^\infty e^{-(2t-n)}u(2t-n)$ para que converja).

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Clasificar cualquier señal según todos los ejes (VC/VD, real/compleja, escalar/vectorial, dimensión, soporte y periodicidad).
- [ ] Demostrar los axiomas de norma inducida por un producto escalar (usando Cauchy-Schwarz) y de métrica inducida por una norma.
- [ ] Enunciar y demostrar el **Teorema de la Mejor Aproximación** y el Teorema de Pitágoras en dimensión finita e infinita numerable, diferenciando base de Hamel vs base de Hilbert.
- [ ] Explicar por qué $\mathcal{S}(-\infty,\infty)$ y $\mathcal{P}(X_0)$ no son espacios de Hilbert (contraejemplo $f_n(x)=x^{1/n}$) y cómo $L^2$ con Lebesgue y clases de equivalencia casi en todas partes aporta completitud.
- [ ] Calcular y representar gráficamente partes par/impar y hermítica/antihermítica, deduciendo las simetrías de parte real, parte imaginaria, módulo y fase.
- [ ] Determinar periodicidad y periodo fundamental (incluyendo sumas de sinusoides y efecto de compresión/expansión).
- [ ] Calcular valor medio, energía, potencia media, normas $L^2/\ell^2$ y distancias entre señales concretas.
- [ ] Aplicar transformaciones compuestas de la variable independiente ($f(ax+b)$, $x(pn)$, $x(n/p)$) cuidando el orden no conmutativo.

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema2.pdf`)
- **Ejemplos 2.1–2.7:** Proyección ortogonal en $\mathbb{R}^3$; problemas de suma infinita en $\mathbb{R}^\infty$; base de Hamel vs base de Hilbert; completitud de $\mathbb{R}_\mathbb{Q}$ vs $\mathbb{Q}_\mathbb{Q}$; incompletitud de $\mathcal{S}[0,1]$ con $f_n(x)=x^{1/n}$; producto por escalar complejo $A=j0{,}5$.
- **Ejercicios 2.1–2.6:**
  - *Ej. 2.1:* Distancia en $L^2(2\pi)$ entre dos funciones que difieren solo en $x=2k\pi$ (medida nula $\to d=0$).
  - *Ej. 2.2:* Demostrar $f_e'(0)=0$ y $f_o(0)=0$.
  - *Ej. 2.3:* Partes par e impar del escalón discreto $u(n)$.
  - *Ej. 2.4 y 2.5:* Simetrías de parte real/imaginaria y de módulo/fase en señales hermíticas y antihermíticas.
  - *Ej. 2.6:* Valor medio de $2n^2+3$ en $[-2,3]$, $e^{-x}$ en $(0,2)$ y $|\sin(2\pi x)|+j\cos(4\pi x)$.

### Hoja de ejercicios (`Tema 2- Hoja de ejercicios.pdf`, 14 ejercicios)
- **Energía y potencia (Ej. 1 — Opp. 1.3):** 3 señales VC ($e^{-2x}u(x)$, $e^{j(2x+\pi/4)}$, $\cos x$) y 3 VD ($(1/2)^n u(n)$, $e^{j(\frac{\pi}{2}n+\frac{\pi}{8})}$, $\cos(\frac{\pi}{4}n)$).
- **Periodicidad y periodo fundamental (Ejs. 2, 3, 6, 7 — Opp. 1.6, 1.10, 1.25, 1.32):** Señales truncadas por $u(x)$, tren de impulsos discreto, sumas de sinusoides $2\cos(10x+1)-\sin(4x-1)$, $\cos^2$, partes pares de sinusoides truncadas y efecto de $f(2x), f(x/2)$ sobre la periodicidad (V/F).
- **Transformaciones de variable independiente (Ej. 4, gráfico):** $f(x-1)$, $f(2-x)$, $f(2x+1)$, $f(4-x/2)$, $[f(x)+f(-x)]u(x)$ sobre una señal continua a trozos en $[-2,2]$.
- **Descomposición par/impar y ortogonalidad energética (Ejs. 5 y 8 — Opp. 1.23, 1.34):** Bosquejo gráfico de 3 señales a trozos; demostración de $\sum x^2 = \sum x_e^2 + \sum x_o^2$ y $\int f^2 = \int f_e^2 + \int f_o^2$.
- **Teoría de espacios normados y métricos (Ejs. 9 y 10):** Demostrar que la norma inducida por el producto escalar satisface los axiomas de norma y la distancia inducida los de métrica.
- **Normas $L^2/\ell^2$ y distancia entre señales (Ejs. 11, 12, 13 — Gago-Ribas):** Ordenar por norma $L^2$ las señales $e^{-x^2}, e^{-|x|}, \frac{1}{x^2+1}, \frac{x}{x^2+1}, e^{-|x|}\cos(\xi_0 x), e^{-|x|}\sin(\xi_0 x)$; distancia $L^2$ entre $e^{-x^2}$ y $e^{-|x|}$ vía $\operatorname{erfc}$; normas $\ell^2$ de $e^{-n^2}$ y $e^{-|n|}$.
- **Referencia externa (Ej. 14):** Gago-Ribas Vol. ST-II, ejercicios 4.1–4.4.

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 2
- **Análisis funcional aplicado a señales:** espacios vectoriales, producto escalar, desigualdad de Cauchy-Schwarz, normas, métricas, bases ortogonales, **Teorema de la Mejor Aproximación**, dimensión infinita (Hamel vs Hilbert), completitud, $L^2$ (integral de Lebesgue y conjuntos de medida nula) y espacios de secuencias $\mathcal{D}(\mathbb{Z}), \mathcal{D}(N_0)$.
- **Propiedades y operaciones de señales:** clasificación, simetrías (real/imaginaria, par/impar, **hermítica/antihermítica** con módulo y fase), valor medio, energía, potencia media, periodicidad y transformaciones de variable independiente en VC y VD.
- **Correspondencia esperada en libros:**
  - *Gago-Ribas (Vol. ST-I):* **Capítulo 2 completo** (columna vertebral casi 1:1 con `Tema2.pdf`, especialmente espacios de Hilbert y normas $L^2$).
  - *Oppenheim:* Secciones **1.1** (energía/potencia) y **1.2** (transformaciones de variable independiente, periodicidad, par/impar).
  - *Soliman & Srinath / Hsu:* Secciones del Cap. 1 sobre clasificación, energía/potencia, periodicidad, simetría par/impar, transformaciones temporales y noción de espacio de señales / ortogonalidad.

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 2? | Tema correcto |
| :--- | :--- | :--- |
| Exponenciales complejas, sinusoides y fasores en detalle (Oppenheim Sec. 1.3) | Se estudian como señales de partida en temas dedicados. | **Tema 4** (VC) / **Tema 8** (VD) |
| Escalón $u(x)$ y delta de Dirac $\delta(x)$ como distribuciones (Oppenheim Sec. 1.4) | En Tema 2 solo se usan puntualmente como notación en ejercicios; su teoría rigurosa va después. | **Tema 5** (VC) / **Tema 8** (VD) |
| Sistemas, propiedades de sistemas e interconexiones (Oppenheim Sec. 1.5–1.6) | Pertenecen al tema de operadores. | **Tema 3** |
| Expansión concreta en serie de Fourier o polinomios de Legendre/Walsh | La mejor aproximación aquí es abstracta; los desarrollos concretos van en Fourier. | **Tema 6** / **Tema 9** |
