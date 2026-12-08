# Guía del Tema 1: Introducción a la Asignatura

## 1. Ficha del Tema
- **Bloque:** Parte I — Introducción y Análisis General.
- **Título oficial:** *Tema 1: Introducción* (en programa: *Introducción a la asignatura*).
- **Profesor / Autor en diapositivas:** Carlos Vázquez Antuña (Área de Teoría de la Señal y Comunicaciones, Universidad de Oviedo).
- **Modalidad:** Presencial.
- **Archivos en `profesor/`:**
  - [Tema1.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema1.pdf) (13 páginas: portada + slides `1/12` a `12/12`).
  - [Tema 1- Hoja de ejercicios.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema%201-%20Hoja%20de%20ejercicios.pdf) (1 página, 8 ejercicios sobre números complejos).
- **Bibliografía oficial citada en este tema (slides 5–6/12):**
  - *Básica:* E. Gago-Ribas (*Vol. ST-I*), Oppenheim/Willsky/Young (2.ª ed., 1997), Soliman & Srinath (2.ª ed., 1992), Richards & Youn (*Theory of Distributions*, 1990).
  - *Complementaria:* Haykin & Van Veen (2001), Gasquet & Witomski (1999), Oppenheim & Schafer (1975), Poularikas & Seeley (1985).
  - *Ejercicios:* E. Gago-Ribas (*Vol. ST-II. Ejercicios Resueltos*, 2009), Oppenheim (2.ª ed.).

---

## 2. Propósito y Rol en la Asignatura
Establece el marco conceptual general de la Teoría de Señales y Sistemas (puente entre la modelización matemática mediante Análisis Funcional / Teoría de Operadores y los problemas físicos reales de ingeniería y ciencia de datos) y presenta el mapa completo de los 11 temas + 2 anexos. En el plano operativo, la hoja de ejercicios fija el prerrequisito indispensable de **cálculo con números complejos, exponenciales complejas y fórmulas de Euler/De Moivre**, herramienta ubicua desde el Tema 2 hasta los Anexos.

---

## 3. Estructura de Apartados y Subapartados (según diapositivas)
1. **Contextualización** *(slides 1–6/12; contexto académico — resumible en un breve prólogo en el libro)*
   - Ubicación en el plan de estudios (prerrequisitos: Álgebra Lineal, Cálculo I y II, Ampliación de Matemáticas; continuación: Procesado de Señal).
   - Ficha de la asignatura (`GCINGD01-2-004`, 6 ECTS), estructura semipresencial, evaluación y bibliografía.
2. **Visión General de la Teoría de Señales y Sistemas** *(slides 7–12/12)*
   - Conexión entre Matemáticas (Análisis Funcional, Teoría de Operadores) y Problemas Físicos (magnitudes y relaciones).
   - Modelo de **caja negra**: $a(\tau) \xrightarrow{F} b(\tau)$ y aplicación entre espacios funcionales $\mathcal{F}_{\mathcal{K}} \xrightarrow{F} \mathcal{G}_{\mathcal{K}}$.
   - **Ejemplo 1.1 (Variable Continua):** Resistencia eléctrica ($t \in \mathbb{R}$, señales reales $i(t), v(t)$, operador multiplicación por $R$).
   - **Ejemplo 1.2 (Variable Discreta):** Suma móvil de 3 posiciones consecutivas en un vector de datos ($n \in \mathbb{N}$, $x(n), y(n) \in \mathbb{R}$, operador discreto $y(n) = x(n-1) + x(n) + x(n+1)$).
   - **Estructura del Temario** (Partes I–IV y Anexos 1–2) y **Bloques Conceptuales** (Señales, Sistemas, Transformadas [Dominio Real $\leftrightarrow$ Espectral] y Muestreo).
3. **Anexo operativo del Tema 1 (impulsado por la Hoja de Ejercicios): Repaso de Números Complejos**
   - Forma binómica, polar y exponencial; módulo, fase y conjugado complejo.
   - Álgebra de potencias, cocientes y propiedades del conjugado.
   - Fórmula de Euler, fórmula de De Moivre e identidades trigonométricas vía exponenciales complejas.
   - Ortogonalidad de exponenciales complejas periódicas $\phi_m(x) = e^{jm\xi_0 x}$ en $[0, X_0]$.

---

## 4. Conceptos Básicos, Definiciones y Fórmulas Clave
- **Señal:** Modelo matemático de una magnitud física de entrada o salida, descrita como función perteneciente a un espacio funcional ($\mathcal{F}_{\mathcal{K}}$).
- **Sistema:** Modelo matemático de la relación física entre entrada(s) y salida(s), formulado como un **operador** $F: \mathcal{F}_{\mathcal{K}} \to \mathcal{G}_{\mathcal{K}}$ bajo enfoque de caja negra.
- **Variable continua vs variable discreta:** Dominio continuo ($t$ o $x \in \mathbb{R}$) frente a dominio discreto ($n \in \mathbb{Z}$ o $\mathbb{N}$).
- **Fórmulas esenciales de variable compleja:**
  - $z = a + jb = |z|e^{j\theta}$, con $j^2 = -1$, $|z| = \sqrt{a^2+b^2}$, $z^* = a - jb = |z|e^{-j\theta}$.
  - Propiedades del conjugado: $(z_1 + z_2)^* = z_1^* + z_2^*$, $(z_1 z_2)^* = z_1^* z_2^*$, $|z|^2 = zz^*$.
  - **Fórmula de Euler:** $e^{j\theta} = \cos\theta + j\sin\theta$, $\cos\theta = \frac{e^{j\theta}+e^{-j\theta}}{2}$, $\sin\theta = \frac{e^{j\theta}-e^{-j\theta}}{2j}$.
  - **Fórmula de De Moivre:** $(\cos\theta + j\sin\theta)^n = \cos(n\theta) + j\sin(n\theta)$.
  - **Ortogonalidad básica de exponenciales periódicas** ($\xi_0 = 2\pi / X_0$):
    $$\int_0^{X_0} e^{jm\xi_0 x}\left(e^{jn\xi_0 x}\right)^* dx = \begin{cases} X_0 & \text{si } m = n \\ 0 & \text{si } m \neq n \end{cases}$$

---

## 5. Convenciones de Notación y Erratas Detectadas
- **Unidad imaginaria:** siempre $j$ (nunca $i$).
- **Conjugado:** asterisco superíndice $z^*$.
- **Señal discreta:** con paréntesis $x(n), y(n)$ ya desde el Ejemplo 1.2 (nunca corchetes $x[n]$).
- **Errata detectada en `Tema 1- Hoja de ejercicios.pdf` (Ejercicio 6):**
  - El enunciado pide verificar $e^{j\pi n} + 1 = \{0 \text{ si } n \text{ impar};\; 1 \text{ si } n \text{ par}\}$. Para $n$ par se tiene $e^{j\pi n} = 1$, por lo que el valor correcto es **$2$** (no $1$). Corregir al redactar el ejercicio.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Identificar en un problema físico o de ingeniería de datos cuál es la variable independiente (continua o discreta), cuáles son las señales de entrada/salida y qué operador modela el sistema.
- [ ] Entender la relación entre los cuatro grandes pilares del curso: señales, sistemas, transformadas (dominio real $\leftrightarrow$ espectral) y muestreo.
- [ ] Operar sin errores con números complejos (cocientes, potencias altas de $j$ y de $a+jb$, módulo, argumento en el cuadrante correcto, conjugados).
- [ ] Demostrar identidades trigonométricas y la fórmula de De Moivre a partir de la fórmula de Euler.
- [ ] Evaluar potencias $e^{j\pi n}$, $e^{j2\pi n}$ y calcular la integral de ortogonalidad $\int_0^{X_0} \phi_m(x)\phi_n^*(x)\,dx$ (preparación directa para los Temas 2 y 6).

---

## 7. Mapa Completo de Ejercicios (`profesor/`)
### Diapositivas (`Tema1.pdf`)
- **Ejemplo 1.1 (slide 9/12):** Modelado de una resistencia eléctrica como sistema continuo $v(t) = R\,i(t)$.
- **Ejemplo 1.2 (slide 10/12):** Modelado de una suma móvil de 3 posiciones de un vector como sistema discreto $y(n) = x(n-1)+x(n)+x(n+1)$.

### Hoja de ejercicios (`Tema 1- Hoja de ejercicios.pdf`, 8 ejercicios)
| Ej. | Contenido / Técnica entrenada | Hito / Conexión |
| :---: | :--- | :--- |
| **1** | Parte real e imaginaria de $z = \frac{j-4}{2j-3}$ (racionalización por conjugado). | Álgebra compleja básica. |
| **2** | Módulo y conjugado de $z=(1+j)^6$ y $w=j^{17}$ (paso a forma polar/exponencial y periodicidad de $j^k$). | Potencias complejas. |
| **3** | Módulo y fase de $z=\frac{1}{1+j}$ (cuadrante correcto del argumento). | Representación polar. |
| **4** | Simplificación de dos expresiones complejas largas con cocientes, conjugados y cubos ($[(\sqrt{3}+j)^*]^3$). | Soltura algebraica (uso en $H(\xi)$ y Laplace). |
| **5** | Demostración de la fórmula de De Moivre $[\cos(\xi_0 x)+j\sin(\xi_0 x)]^n = \cos(n\xi_0 x)+j\sin(n\xi_0 x)$ vía Euler. | Exponenciales complejas. |
| **6** | Evaluación de $e^{j\pi n} + 1$ según paridad de $n \in \mathbb{Z}$ *(con errata: para $n$ par vale $2$)*. | Factores $(-1)^n$ en coeficientes de Fourier. |
| **7** | Verificación de $e^{j2\pi n}=1$ e integral de ortogonalidad $\int_0^{X_0} \phi_m(x)\phi_n^*(x)\,dx$ con $\phi_m(x)=e^{jm\xi_0 x}$. | Base ortogonal del DSF (Tema 6). |
| **8** | Demostración de $\cos^2 x = \frac{1+\cos(2x)}{2}$ mediante exponenciales complejas. | Linealización trigonométrica en Fourier. |

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 1
- **Presentación conceptual de la Teoría de Señales y Sistemas:** qué es una señal, qué es un sistema, modelo entrada-salida (caja negra), ejemplos físicos sencillos en VC (eléctricos, mecánicos, acústicos) y en VD (series temporales, datos, promedios móviles).
- **Repaso autocontenido de números complejos y exponenciales complejas** (suele aparecer en el Apéndice o en las primeras páginas de los libros de referencia): forma polar/exponencial, Euler, De Moivre, conjugados, raíces/potencias y cálculo de integrales de exponenciales complejas.
- **Correspondencia esperada en libros:**
  - *Gago-Ribas (Vol. ST-I):* Capítulo 1 completo (motivación, enfoque análisis funcional + teoría de operadores, problemas directos/inversos, notación).
  - *Oppenheim:* Secciones 1.0 y 1.1 (solo la introducción conceptual) + repaso de complejos si hay problemas preliminares.
  - *Soliman & Srinath / Hsu:* Introducción del Cap. 1 + apéndice/sección de números complejos.

### Qué NO incluir (Exclusiones y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 1? | Tema correcto |
| :--- | :--- | :--- |
| Espacios vectoriales, producto escalar, normas, Hilbert, $L^2$, energía/potencia, periodicidad, par/impar, transformaciones $f(ax+b)$ | Se tratan con rigor en el tema siguiente. | **Tema 2** |
| Propiedades de sistemas (linealidad, invarianza, causalidad, BIBO, invertibilidad) e interconexiones | Constituyen el núcleo del tema de operadores. | **Tema 3** |
| Estudio detallado de sinusoides, fasores y exponenciales reales/complejas | Tienen tema propio en VC y en VD. | **Tema 4** (VC) / **Tema 8** (VD) |
| Escalón unitario $u(x)$ y delta de Dirac $\delta(x)$ | En este curso se definen rigurosamente como distribuciones. | **Tema 5** |
| Análisis detallado de circuitos RLC (leyes de Kirchhoff avanzadas, impedancias) | Fuera del alcance introductorio del Tema 1 (en Tema 1 solo aparece la resistencia como ejemplo de 1 línea). | **Excluido** (solo EDOs sencillas en Temas 6–7 y Anexo 1) |
