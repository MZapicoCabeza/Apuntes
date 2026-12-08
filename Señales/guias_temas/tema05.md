# Guía del Tema 5: Introducción a la Teoría de Distribuciones

## 1. Ficha del Tema
- **Bloque:** Parte II — Señales y Sistemas de Variable Continua.
- **Título oficial:** *Tema 5: Introducción a la Teoría de Distribuciones*.
- **Profesor / Autor en diapositivas:** Carlos Vázquez Antuña (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** Presencial (+ Hoja de Ejercicios Tema 5).
- **Archivos en `profesor/`:**
  - [Tema5.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema5.pdf) (43 páginas: portada + slides `1/36` a `35/36` + portadillas + pág. 43 Actividades Asíncronas).
  - [Tema 5- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%205-%20Hoja%20de%20ejercicios.pdf) (7 páginas, **25 ejercicios**: 9 sobre distribuciones + 16 sobre sistemas lineales/SLI, casi todos adaptados de Oppenheim 2.ª ed. Caps. 1–2 + ref. a Gago-Ribas Vol. ST-II Ej. 4.6).
- **Bibliografía específica citada en Tema 1 para este tema:** J. Ian Richards & Heekyung Youn, *Theory of Distributions: a Non-Technical Introduction* (Cambridge Univ. Press, 1990) + E. Gago-Ribas (*Vol. ST-I*).

---

## 2. Propósito y Rol en la Asignatura
Es uno de los temas más distintivos de esta asignatura frente a cursos estándar: en lugar de tratar la delta de Dirac de manera informal ("cero fuera del origen e infinito en cero"), la construye **rigurosamente como un funcional lineal y continuo (distribución)** sobre funciones de prueba $C_c^\infty$ (y menciona las funciones de Schwartz $\mathcal{S}$ / distribuciones atemperadas para Fourier). Sobre esa base rigurosa introduce las señales singulares continuas ($u(x), \operatorname{sgn}(x), \Pi(x), \delta(x), \delta'(x), \delta''(x)$) y da el gran salto de caracterización de sistemas: **cualquier sistema lineal queda caracterizado por $h(x; x')$ y cualquier SLI por su respuesta al impulso $h(x)$ (y análogamente $h(n)$ vía $\delta(n)$ en VD), expresando $g = f * h$ y las 4 propiedades de los SLI en función de $h$**.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Introducción** *(slides 2–11/36)*
   - *Contexto físico y matemático:* limitaciones de las funciones ordinarias — **Ejemplo 5.1** (densidad de una carga puntual $\rho_Q(x)$) y **Ejemplo 5.2** (corriente inicial en un condensador ideal $i(t) = C\,dv_c/dt$ ante escalón de tensión).
   - *Funciones de prueba:*
     - Soporte compacto $C_c^\infty$ (ejemplo clásico $e^{-1/(1-x^2)}$ para $|x|\le 1$, $0$ fuera).
     - Soporte abierto o **funciones de Schwartz $\mathcal{S}$** (decrecimiento rápido $\lim_{x\to\pm\infty} x^N f^{(k)}(x) < \infty$; ejemplo $e^{-x^2}$; inclusión $C_c^\infty \subset \mathcal{S}$).
   - *Definición de distribución $D(x)$:* funcional lineal y continuo $D: C_c^\infty \to \mathbb{C}$, $f(x) \mapsto \langle f(x), D(x) \rangle_s = \int_{-\infty}^\infty f(x)D(x)\,dx$ (producto escalar simétrico, sin conjugar); distribuciones regulares asociadas a funciones continuas a trozos vs distribuciones singulares.
   - *Propiedades operacionales de distribuciones (7 propiedades, slides 8–10/36):* linealidad, derivada distribucional (por integración por partes), escalado, desplazamiento, producto por función $C^\infty$, convolución de distribuciones (condición de soporte compacto) y **advertencia crítica: el producto de dos distribuciones NO está definido en general**.
   - *Dos formas de definir una distribución:* por acción sobre $f \in C_c^\infty$ o como límite de una sucesión de funciones de buen comportamiento $d_\Delta(x)$.
2. **Algunas Distribuciones Importantes** *(slides 12–24/36)*
   - **Distribución de Heaviside** $u(x)$ (acción, límite $\frac{1}{2}+\frac{1}{\pi}\arctan(x/\Delta)$, irrelevancia del valor en $x=0$ por medida nula, propiedad de $u(-x)$).
   - **Distribución Signo** $\operatorname{sgn}(x)$ (acción, límite $\frac{2}{\pi}\arctan(x/\Delta)$).
   - **Distribución Pulso Rectangular** $\Pi(x)$ ($1$ en $|x|<1/2$, $0$ en $|x|>1/2$).
   - **Delta de Dirac** $\delta(x)$: definición $\langle f, \delta \rangle_s = f(0)$, soporte compacto $\{0\}$, inexistencia como función clásica, límite de gaussianas $\frac{1}{\Delta\sqrt{\pi}}e^{-x^2/\Delta^2}$, y 5 propiedades demostradas ($f(x)\delta(x)=f(0)\delta(x)$, $\delta(ax)=\frac{1}{|a|}\delta(x)$, paridad $\delta(x)=\delta(-x)$, unidades inversas a $x$ con **Ejemplo 5.3** carga puntual $\rho_Q(x)=Q\delta(x-b)$, y $u'(x)=\delta(x)$ con **Ejemplo 5.4** corriente del condensador $i(t)=C\delta(t)$).
   - **Primera derivada de la Delta de Dirac** $\delta'(x)$: definición $\langle f, \delta' \rangle_s = -f'(0)$, límite de derivadas de gaussianas, representación gráfica (doblete: dos flechas opuestas), y 4 propiedades demostradas ($\delta'(-x)=-\delta'(x)$, $\langle f, \delta'(x-x_0)\rangle_s = -f'(x_0)$, $f(x)\delta'(x) = -f'(0)\delta(x)+f(0)\delta'(x)$, $f(x)*\delta'(x)=f'(x)$).
   - **Segunda derivada de la Delta de Dirac** $\delta''(x)$: definición $\langle f, \delta'' \rangle_s = f''(0)$, límite de $d_\Delta''(x)$ y propiedad $f(x)*\delta''(x)=f''(x)$.
3. **Consideraciones** *(slide 25/36)*
   - Validez de la teoría: distribuciones sobre $C_c^\infty$, **distribuciones atemperadas** sobre $\mathcal{S}$ (necesarias para la TF en Tema 7), distribuciones de soporte compacto aplicables sobre cualquier función $C^\infty$, e interés local de $u(x)$ y $\operatorname{sgn}(x)$ en torno a la discontinuidad.
4. **La Delta de Dirac en la Caracterización de Sistemas (VC)** *(slides 26–31/36)*
   - *Sistemas lineales:* descomposición $f(x) = f(x)*\delta(x) \implies g(x) = \int_{-\infty}^\infty f(x')h(x;x')\,dx'$ con $h(x;x') = L[\delta(x-x')]$.
   - *Sistemas lineales e invariantes (SLI):* $h(x) = L[\delta(x)] \implies g(x) = f(x)*h(x)$ (Ejercicio 5.1).
   - *Propiedades de los SLI en términos de $h(x)$:* sin memoria, causal, invertible (Ejercicio 5.2 + contraejemplo crucial de que $h*h^{-1}=\delta$ **no garantiza** invertibilidad: $\delta'(x)*u(x)=\delta(x)$ pero el derivador no es invertible), y estabilidad BIBO.
5. **La Delta Discreta en la Caracterización de Sistemas Discretos (VD)** *(slides 32–34/36)*
   - Definición de $\delta(n)$ (señal convencional, **no es una distribución**), $y(n) = \sum_{m=-\infty}^\infty x(m)h(n;m)$ para lineales, $y(n) = x(n)*h(n)$ para SLI, y las 4 propiedades de SLI discretos en función de $h(n)$.
6. **Caracterización de Sistemas — Esquema General** *(slide 35/36)*
   - Diagrama integrador de sistemas lineales y SLI en VC y VD.

---

## 4. Conceptos Básicos, Definiciones, Teoremas y Fórmulas Clave
- **Producto escalar simétrico:** $\langle f(x), D(x) \rangle_s = \int_{-\infty}^\infty f(x)D(x)\,dx$ (sin conjugado).
- **Igualdad de distribuciones:** $D_1 = D_2 \iff \langle f, D_1 \rangle_s = \langle f, D_2 \rangle_s, \; \forall f \in C_c^\infty$.
- **Reglas operacionales fundamentales:**
  - Derivada $k$-ésima: $\langle f, D^{(k)} \rangle_s = (-1)^k \langle f^{(k)}, D \rangle_s$.
  - Escalado ($a \neq 0$): $\langle f(x), D(ax) \rangle_s = \frac{1}{|a|}\langle f(x/a), D(x) \rangle_s$.
  - Desplazamiento: $\langle f(x), D(x-a) \rangle_s = \langle f(x+a), D(x) \rangle_s$.
  - Convolución: $\langle f(x), D(x)*T(x) \rangle_s = \langle f(x)*T(-x), D(x) \rangle_s$ (si $T$ tiene soporte compacto).
- **Propiedades de $\delta(x)$ y sus derivadas:**
  - $f(x)\delta(x-x_0) = f(x_0)\delta(x-x_0)$, $\quad \delta(ax) = \frac{1}{|a|}\delta(x)$, $\quad \delta(-x) = \delta(x)$, $\quad u'(x) = \delta(x)$.
  - $\langle f, \delta^{(k)}(x-x_0) \rangle_s = (-1)^k f^{(k)}(x_0)$, $\quad f(x)*\delta^{(k)}(x) = f^{(k)}(x)$.
  - $f(x)\delta'(x) = -f'(0)\delta(x) + f(0)\delta'(x)$ (y en $x_0$: $f(x)\delta'(x-x_0) = -f'(x_0)\delta(x-x_0)+f(x_0)\delta'(x-x_0)$).
  - **Derivada de una función con saltos:** si $f$ tiene salto $\Delta_i = f(x_i^+) - f(x_i^-)$ en $x_i$, su derivada distribucional suma $\sum_i \Delta_i \delta(x-x_i)$ a la derivada clásica.
  - **Integrales reiteradas (Hoja 5, Opp. 2.73):** $u_{-n}(x) = \frac{x^{n-1}}{(n-1)!}u(x)$.
- **Caracterización de SLI por respuesta al impulso (VC y VD):**
  | Propiedad del SLI | Variable Continua ($h(x)$) | Variable Discreta ($h(n)$) |
  | :--- | :--- | :--- |
  | **Salida** | $g(x) = f(x)*h(x)$ | $y(n) = x(n)*h(n)$ |
  | **Sin memoria** | $h(x) = A\delta(x)$ ($A\in\mathbb{C}$) | $h(n) = A\delta(n)$ ($A\in\mathbb{C}$) |
  | **Causal** | $h(x) = 0, \; \forall x < 0$ | $h(n) = 0, \; \forall n < 0$ |
  | **Invertible (cond. necesaria)** | $h(x)*h^{-1}(x) = \delta(x)$ *(¡no suficiente en general!)* | $h(n)*h^{-1}(n) = \delta(n)$ |
  | **Estable BIBO** | $\int_{-\infty}^\infty |h(x)|\,dx < \infty$ | $\sum_{n=-\infty}^\infty |h(n)| < \infty$ |

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Notación:** $\langle f, D \rangle_s$ (subíndice $s$ de simétrico); espacio de prueba $C_c^\infty$ y Schwartz $\mathcal{S}$; operador lineal $L[\cdot]$; respuesta al impulso $h(x; x')$ (lineal) y $h(x)$ (SLI); pulso rectangular $\Pi(x)$ (ancho $1$ en $[-1/2, 1/2]$); pulso triangular en Hoja 5 aparece como $T(x/2)$ (y en Temas 6–7 como $\Lambda(x/\Delta)$).
- **Erratas detectadas en `Tema5.pdf` y Hoja 5:**
  1. `Tema5.pdf` slides 6–7/36 (págs. 8–9): el límite inferior de $\int_{\infty}^\infty$ carece del signo menos ($-\infty$).
  2. `Tema5.pdf` slide 21/36 (pág. 24): escribe $-\langle f'(x), (x)\delta(x) \rangle_s$ con un `$(x)$` sobrante.
  3. `Tema 5- Hoja de ejercicios.pdf` pág. 4 (Opp. 2.45.4): escribe $\int_{-\infty}^\infty f'(y)*s(x-y)\,dy$ con un asterisco `*` de convolución dentro de la propia integral (debe ser producto $f'(y)s(x-y)$).
  4. `Tema 5- Hoja de ejercicios.pdf` pág. 5 (Opp. 2.48.5): escribe $\int |s(x)dx| < \infty$ (debe ser $\int |s(x)|\,dx < \infty$).

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Explicar por qué $\delta(x)$ no es una función convencional y definirla rigurosamente tanto como funcional sobre $C_c^\infty$ como límite de sucesiones de funciones ($p_\Delta$, gaussianas, etc.).
- [ ] Demostrar las propiedades de distribuciones y de $\delta(x), \delta'(x), \delta''(x)$ probando igualdad de acción sobre una función de prueba genérica $f \in C_c^\infty$.
- [ ] Calcular derivadas distribucionales de funciones discontinuas / a trozos / periódicas y evaluar integrales que contengan $\delta(ax+b)$ o $\delta'(ax+b)$.
- [ ] Obtener $h(x; x')$ para sistemas lineales variantes y $h(x)$ para SLI, y comprobar $g = f * h$.
- [ ] Demostrar las caracterizaciones de memoria, causalidad, invertibilidad (incluyendo el contraejemplo $\delta'*u=\delta$ y el fallo de asociatividad en distribuciones) y estabilidad BIBO a partir de $h(x)$.
- [ ] Usar derivación/integración en la convolución ($g' = f'*h = f*h'$, respuesta a partir de respuesta al escalón $s(x)$) para simplificar convoluciones y hallar $h(x)$ desde pares entrada-salida.
- [ ] Formular y diseñar filtros adaptados (*matched filters*) y sistemas de cancelación de ecos con trenes de impulsos, aplicando la desigualdad de Cauchy-Schwarz a la autocorrelación.

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema5.pdf`)
- **Ejemplos 5.1–5.4:** Densidad de carga puntual $\rho_Q(x) = Q\delta(x-b)$; corriente inicial de condensador ideal $i(t) = C\delta(t)$.
- **Ejercicio 5.1 (slide 28/36):** Hallar $h(x)$ o $h(x;x')$ y verificar $g(x)$ para 5 sistemas lineales ($f(x-3)$, $f(x)\sin(\omega x)$, $f(-x)$, $\int f(y)e^{-(x-2y)^2}dy$, $\int f(x-y)e^{-y^2}dy$).
- **Ejercicio 5.2 (slide 30/36):** Demostrar que si un SLI tiene inverso $L^{-1}$, entonces $L^{-1}$ también es SLI.

### Hoja de ejercicios (`Tema 5- Hoja de ejercicios.pdf`, 25 ejercicios)
- **Bloque 1 — Distribuciones (9 ejercicios):**
  1. Demostración desde la definición de las propiedades en tabla de $\delta(x)$ y derivadas.
  2. *(Opp. 1.13)* Energía de $g(x) = \int_{-\infty}^x [\delta(y+2)-\delta(y-2)]\,dy$.
  3. *(Opp. 1.14)* Derivada distribucional de una onda rectangular periódica expresada como suma de trenes de deltas $A_1\delta_s(x-x_1)+A_2\delta_s(x-x_2)$.
  4. *(Opp. 1.21, gráfico)* Producto $f(x)[\delta(x+3/2)-\delta(x-3/2)]$.
  5. *(Opp. 1.38, gráfico)* Demostración de $\delta(2x)=\frac{1}{2}\delta(x)$ vía límite de $p_\Delta(x)$ y análisis de 6 familias $p_{i\Delta}(x)$ (incluidas algunas con $p_{i\Delta}(0)=0$) que convergen a $\delta(x)$ bajo integral.
  6. *(Opp. 2.20)* Evaluación de 3 integrales con $\delta(x)$, $\delta(x+3)$ fuera del intervalo $[0,5]$ y $\delta'(1-x)$ dentro de $[-5,5]$.
  7. *(Opp. 2.72)* Derivada distribucional de $p(x)=\frac{1}{\Delta}\Pi(\frac{x-\Delta/2}{\Delta})$.
  8. *(Opp. 2.73)* Inducción para integrales reiteradas de la delta: $u_{-n}(x)=\frac{x^{n-1}}{(n-1)!}u(x)$.
  9. *(Gago-Ribas Vol. ST-II)* Ejercicio 4.6 sobre distribuciones.
- **Bloque 2 — Sistemas lineales y SLI (16 ejercicios, Oppenheim Cap. 2):**
  - *Convolución con deltas, trenes y señales a trozos:* Opp. 2.8, 2.11 ($g_1=f*h$ vs $g_2=f'*h$), 2.12 (convolución de $e^{-x}u(x)$ con tren de deltas $\sum\delta(x-3k)$), 2.22 (5 convoluciones analíticas y gráficas, incluido caso $\alpha=\beta$), 2.23 (pulso triangular * tren de deltas para $X_0=4, 2, 3/2, 1$).
  - *Estabilidad, causalidad y propiedades vía $h(x)$:* Opp. 2.14, 2.29 (7 respuestas al impulso: causales, anticausales, bilaterales, crecientes), 2.40 (extraer $h(x)$ de una integral), 2.44 (soportes y ventana de entrada necesaria para $g(0)$), 2.48 (5 afirmaciones V/F clásicas de examen sobre SLI, causalidad, estabilidad y respuesta al escalón).
  - *Derivación/integración en SLI y deducción de $h(x)$:* Opp. 2.45 (3 demostraciones de $f'\to g'$, $g=f'*s$, hallar $h$ desde $f=e^{-5x}u(x)\to \sin(\xi_0 x)$), 2.46 (hallar $h(x)$ sabiendo la respuesta a $f'(x)$), 2.47 (transformaciones simultáneas de entrada y $h_0(x)$).
  - *Sistemas inversos, cancelación de ecos y fallo de asociatividad:* Opp. 2.64 (modelo de eco acústico con tren $\sum a_k\delta(x-kX)$, realimentación con $\alpha$, estabilidad y diseño de $h^{-1}(x)$), Opp. 2.71 (fallo de asociatividad en $1*(\delta'*u)$ vs $(1*\delta')*u$ y en $e^{-x}*((\delta'+\delta)*e^{-x}u(x))$, e invertibilidad condicionada de $h(x)=u(x)$ y $\delta'(x)$).
  - *Correlación, Cauchy-Schwarz, filtro adaptado y radar:* Opp. 2.67 (filtro adaptado en comunicaciones binarias con desigualdad de Schwarz) y Opp. 2.68 (principio del radar y máximo de $R_{fp}(x_0)$).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 5
- **Teoría formal de distribuciones (nivel introductorio riguroso):** funciones de prueba $C_c^\infty$ y $\mathcal{S}$, funcionales lineales y continuos, producto escalar simétrico, propiedades (derivada, escalado, traslación, producto por $C^\infty$, convolución, no existencia del producto general), definiciones como límite de sucesiones.
- **Distribuciones y funciones singulares continuas:** $u(x)$, $\operatorname{sgn}(x)$, $\Pi(x)$, $\delta(x)$, $\delta'(x)$, $\delta''(x)$, integrales $u_{-n}(x)$ y derivadas distribucionales de señales a trozos.
- **Caracterización de sistemas lineales y SLI en VC** (y breve presentación paralela de $\delta(n)$ y SLI en VD): $h(x; x')$, $h(x)$, $g=f*h$, propiedades (memoria, causalidad, invertibilidad + contraejemplo, BIBO), respuesta al escalón $s(x)$, fallos de asociatividad con distribuciones, cancelación de ecos y filtro adaptado.
- **Correspondencia esperada en libros:**
  - *Gago-Ribas (Vol. ST-I):* Capítulo de Distribuciones y Caracterización de Sistemas Lineales (columna vertebral exacta del enfoque con $C_c^\infty$, $\mathcal{S}$ y $\langle\cdot,\cdot\rangle_s$).
  - *Oppenheim (2.ª ed.):* Sec. **1.4.2** ($\delta(t), u(t)$ continuas), **2.2** (integral de convolución y representación de SLI en VC), **2.3** (propiedades de SLI vía $h(t)$) y **2.5** (funciones singulares $\delta'(t), u_{-n}(t)$).
  - *Soliman & Srinath / Hsu:* Secciones sobre funciones singulares ($\delta, u, \delta'$) y caracterización de SLI continuos mediante respuesta al impulso $h(t)$.

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 5? | Tema correcto |
| :--- | :--- | :--- |
| Definición básica del operador convolución y las 6 propiedades de sistemas generales (sin $h(x)$) | Ya tratados en la Parte I. | **Tema 3** |
| Desarrollo profundo de señales discretas, diezmado, periodicidad de $e^{j\Omega_0 n}$ y ecuaciones en diferencias discretas | En Tema 5 solo se introduce $\delta(n)$ y el paralelismo directo de $y=x*h$ en 3 slides; el estudio completo de VD va en la Parte III. | **Tema 8** |
| DSF y TF de distribuciones ($\delta_0(x), \delta(x), u(x), \operatorname{sgn}(x)$) y TF generalizada en $\mathcal{S}$ | Se tratan en los temas de Fourier. | **Tema 6** (DSF) y **Tema 7** (TF) |
| Resolución de EDOs de orden superior con condiciones iniciales por Laplace o coeficientes indeterminados | No forma parte del núcleo del Tema 5 (las EDOs en frecuencia se ven en Temas 6–7 y Anexo 1). | **Temas 6–7** / **Anexo 1** |
