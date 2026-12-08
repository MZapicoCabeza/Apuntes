# Guía del Tema 4: Señales de Partida Importantes (Variable Continua)

## 1. Ficha del Tema
- **Bloque:** Parte II — Señales y Sistemas de Variable Continua.
- **Título oficial:** *Tema 4: Señales de partida importantes* (confirmado en [Tema1.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema1.pdf), slide 11/12).
- **Modalidad:** **Asíncrono no presencial.**
- **Archivos en `profesor/`:**
  - **⚠️ No existe archivo PDF de diapositivas ni hoja de ejercicios propia para el Tema 4 en `profesor/`.**
  - Su definición y alcance oficial constan explícitamente en [Tema3ActividadesAsincronas.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema3ActividadesAsincronas.pdf):
    > *«Señales y Sistemas Escalares Unidimensionales de Variable Real - Profesor Emilio Gago Ribas: **Tema 5 (excluyendo la sección 5.4)**. Este tema no se verá en clases presenciales.»*
    > *«Señales y Sistemas Escalares Unidimensionales de Variable Real. Ejercicios Resueltos - Profesor Emilio Gago Ribas. **Ejercicio 4.5**.»*
- **Columna vertebral directa en `libros/`:** [Senales y sistemas escalares unidimensionales de variable real.pdf](file:///home/mar-a-zapico/Documentos/SyS/libros/Senales%20y%20sistemas%20escalares%20unidimensionales%20de%20variable%20real.pdf) (E. Gago-Ribas, Vol. ST-I), **Capítulo 5, secciones 5.1–5.3** (excluyendo la sección 5.4).

---

## 2. Propósito y Rol en la Asignatura
Abre la **Parte II (Señales y Sistemas de Variable Continua)** estudiando en detalle las familias elementales de funciones regulares (no distribucionales) que actúan como bloques constructivos de las transformadas: las **señales sinusoidales** y **exponenciales de exponente imaginario** (en $\mathcal{P}(X_0)$, base de los Desarrollos en Serie y Transformadas de Fourier de los Temas 6 y 7) y las **exponenciales reales y complejas generales** (en $\mathcal{S}(-\infty,\infty)$, base de los sistemas descritos por EDOs y de la Transformada de Laplace del Anexo 1).

---

## 3. Estructura de Apartados y Subapartados (basada en Gago-Ribas Cap. 5, excl. 5.4)
1. **Introducción** *(Gago-Ribas 5.1)*
   - Papel de las señales elementales en $\mathcal{P}(X_0)$ y $\mathcal{S}(-\infty,\infty)$ y su papel posterior como autofunciones de los sistemas lineales e invariantes.
2. **Señales Periódicas Fundamentales en $\mathcal{P}(X_0)$** *(Gago-Ribas 5.2)*
   - **5.2.1 Señales sinusoidales:** $f_0(x) = A\sin(\xi_0 x + \phi_0)$ y $f_0(x) = A\cos(\xi_0 x + \phi_0)$.
     - Relación entre periodo fundamental $X_0$, pulsación angular $\xi_0 = \frac{2\pi}{X_0}$ y frecuencia lineal $f_0 = \frac{1}{X_0}$; particularizaciones temporal ($t \to T_0, \omega_0, f_0$) y espacial ($z \to \lambda_0, k_0/\beta_0$).
     - Representación en parte real/imaginaria y en módulo/fase ($|f_0(x)|$, saltos de fase de $\pi$ en los cambios de signo).
     - Simetrías ($\sin$: real, impar, antihermítica; $\cos$: real, par, hermítica) y efecto de la fase inicial $\phi_0$ (desplazamiento $-\phi_0/\xi_0$).
     - Parámetros característicos: valor medio, potencia instantánea, energía por periodo y potencia media.
   - **5.2.2 Exponenciales de exponente imaginario:** $f_0(x) = A e^{j(\xi_0 x + \phi_0)} = \tilde{F} e^{j\xi_0 x}$.
     - Concepto de **fasor** $\tilde{F} = A e^{j\phi_0}$ y relación con las sinusoides mediante las fórmulas de Euler.
     - Representación en parte real/imaginaria (coseno y seno en cuadratura) y en módulo/fase (módulo constante $A$, fase lineal $\xi_0 x + \phi_0$).
     - Simetría hermítica de $e^{j\xi_0 x}$.
     - Parámetros característicos: valor medio nulo (si $\xi_0 \neq 0$), potencia instantánea constante $A^2$, energía por periodo y potencia media.
     - Relación armónica: colección $\{e^{jm\xi_0 x}\}_{m\in\mathbb{Z}}$ con periodo común $X_0 = 2\pi/\xi_0$.
3. **Señales Aperiódicas Fundamentales en $\mathcal{S}(-\infty,\infty)$** *(Gago-Ribas 5.3)*
   - **5.3.1 Exponenciales reales:** $f(x) = A e^{ax}$ ($A, a \in \mathbb{R}$).
     - Comportamiento según el signo de $a$ ($a > 0$ creciente, $a = 0$ constante, $a < 0$ decreciente); constante de tiempo/decaimiento $\tau = 1/|a|$.
     - Representación parte real/imaginaria, módulo/fase y divergencia de energía/potencia media en todo $\mathbb{R}$.
   - **5.3.2 Exponenciales complejas generales:** $f(x) = F e^{s_0 x}$ con $F = |F|e^{j\phi_F} \in \mathbb{C}$ y $s_0 = s_0' + j s_0'' \in \mathbb{C}$.
     - Factorización en envolvente exponencial real $\times$ exponencial imaginaria: $|F|e^{s_0' x} e^{j(s_0'' x + \phi_F)}$.
     - Comportamiento de las partes real e imaginaria: sinusoides crecientes ($s_0' > 0$), sostenidas ($s_0' = 0$) y amortiguadas ($s_0' < 0$).

---

## 4. Conceptos Básicos, Definiciones y Fórmulas Clave
- **Relaciones de periodicidad VC:**
  $$X_0 = \frac{2\pi}{\xi_0}, \qquad \xi_0 = \frac{2\pi}{X_0} = 2\pi f_0.$$
  *(Contraste importante para recordar en Tema 8: en VC, **toda** exponencial imaginaria $e^{j\xi_0 x}$ con $\xi_0 \neq 0$ es periódica, independientemente de si $\xi_0/\pi$ es racional o irracional.)*
- **Parámetros de una sinusoide $f_0(x) = A\cos(\xi_0 x + \phi_0)$ ($A > 0, \xi_0 \neq 0$):**
  $$\langle f_0(x) \rangle = 0, \quad P[f_0(x)] = \frac{A^2}{2}\big[1 + \cos(2\xi_0 x + 2\phi_0)\big], \quad E_0[f_0(x)] = \frac{A^2}{2}X_0, \quad \langle P[f_0(x)] \rangle = \frac{A^2}{2}.$$
- **Parámetros de una exponencial imaginaria $f_0(x) = \tilde{F}e^{j\xi_0 x}$ ($|\tilde{F}| = A, \xi_0 \neq 0$):**
  $$\langle f_0(x) \rangle = 0, \quad P[f_0(x)] = A^2 \text{ (constante)}, \quad E_0[f_0(x)] = A^2 X_0, \quad \langle P[f_0(x)] \rangle = A^2.$$
- **Exponencial compleja general:**
  $$f(x) = F e^{s_0 x} = |F| e^{s_0' x} \Big[\cos(s_0'' x + \phi_F) + j\sin(s_0'' x + \phi_F)\Big], \qquad s_0 = s_0' + j s_0''.$$

---

## 5. Convenciones de Notación
- **Variable continua:** $x$ (pulsación $\xi_0$, periodo $X_0$); en ejemplos temporales $t$ ($\omega_0, T_0$) y espaciales $z$ ($\beta_0$ o $k_0$, $\lambda_0$).
- **Fasor:** $\tilde{F} = A e^{j\phi_0}$ o $F = |F|e^{j\phi_F}$.
- **Exponente complejo:** $s_0 = s_0' + j s_0''$ (en Gago-Ribas) o $s_0 = \sigma_0 + j\xi_0$ (puente hacia el Anexo 1 de Laplace).
- **Señales periódicas:** subíndice cero $f_0(x)$.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Relacionar amplitud, periodo, frecuencia lineal, pulsación angular y desplazamiento espacial/temporal a partir de la fase inicial $\phi_0$ en cualquier sinusoide.
- [ ] Representar con precisión tanto la parte real/imaginaria como el **módulo y la fase** de sinusoides, exponenciales imaginarias, exponenciales reales y exponenciales complejas (cuidando los saltos de $\pi$ en la fase de señales reales que cambian de signo).
- [ ] Calcular exactamente valor medio, potencia instantánea, energía por periodo y potencia media de sinusoides, exponenciales imaginarias y combinaciones ortogonales de armónicos.
- [ ] Expresar cualquier combinación de senos y cosenos de igual frecuencia mediante un único fasor (suma fasorial) o mediante exponenciales complejas (Euler).
- [ ] Analizar el comportamiento cualitativo y gráfico de $F e^{s_0 x}$ en función de los signos de $\Re\{s_0\}$ e $\Im\{s_0\}$.
- [ ] Reconocer la familia armónica $\{e^{jm\xi_0 x}\}$ y comprobar la periodicidad (o ausencia de ella) de sumas de dos o más exponenciales continuas (condición $\xi_1/\xi_2 \in \mathbb{Q}$).

---

## 7. Mapa de Ejercicios Recomendados (según `profesor/`)
Dado que este tema es asíncrono y carece de hoja propia en `profesor/`, los ejercicios de referencia indicados por el curso y el paralelismo directo con Oppenheim Sec. 1.3.1 son:
1. **Referencia explícita del profesor (`Tema3ActividadesAsincronas.pdf`):** **Ejercicio 4.5** de E. Gago-Ribas (*Vol. ST-II. Ejercicios Resueltos*).
2. **Tipologías clave a recabar de los libros (para equilibrar la ausencia de hoja propia):**
   - Representación en parte real/imaginaria y módulo/fase de señales sinusoidales y exponenciales complejas.
   - Cálculo de valor medio, energía por periodo y potencia media de sinusoides, exponenciales imaginarias y sumas armónicas (ej. $A_1\cos(\xi_0 x+\phi_1)+A_2\cos(2\xi_0 x+\phi_2)$).
   - Determinación de si una suma de exponenciales/sinusoides continuas es periódica y obtención de su periodo fundamental $X_0$ (cuando $\xi_1/\xi_2 \in \mathbb{Q}$ vs $\notin \mathbb{Q}$).
   - Suma fasorial de sinusoides de igual frecuencia y conversión entre $A\cos(\xi_0 x + \phi_0)$ y $a\cos(\xi_0 x) + b\sin(\xi_0 x)$.
   - Clasificación y dibujo de envolventes para exponenciales complejas $Ce^{s_0 x}$ (amortiguadas, crecientes, puramente oscilatorias, reales puras).

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Tema 4
- **Gago-Ribas (Vol. ST-I):** **Capítulo 5, secciones 5.1, 5.2 y 5.3** (fuente primaria del tema).
- **Oppenheim (2.ª ed.):** **Sección 1.3.1** (*Continuous-Time Complex Exponential and Sinusoidal Signals*: exponenciales reales, exponenciales imaginarias periódicas, armónicos y exponenciales complejas generales) y problemas asociados del Cap. 1 en VC.
- **Soliman & Srinath / Hsu:** Secciones del Cap. 1 dedicadas a señales elementales **de tiempo continuo** (sinusoides, fasores, exponenciales reales y complejas).

### Qué NO incluir (Exclusiones Explícitas y Fronteras)
| Contenido en libros | ¿Por qué se excluye del Tema 4? | Tema correcto |
| :--- | :--- | :--- |
| **Gago-Ribas Sección 5.4** (*Señales bidimensionales / ondas propagativas* $f(t,z)=\sin(\omega_0 t \pm \beta_0 z)$) | **Excluida explícitamente** en `Tema3ActividadesAsincronas.pdf`. | **Fuera de programa** |
| Exponenciales complejas y sinusoides de **variable discreta** (Oppenheim Sec. 1.3.2 y 1.3.3) | Tienen tema propio al inicio de la Parte III (con la diferencia clave de la periodicidad discreta). | **Tema 8** |
| Escalón unitario $u(x)$, signo $\operatorname{sgn}(x)$, pulso $\Pi(x)$, rampa y **delta de Dirac $\delta(x)$** (Oppenheim Sec. 1.4.2) | En esta asignatura se construyen rigurosamente dentro de la Teoría de Distribuciones. | **Tema 5** |
| Espacios $L^2$, normas, simetrías generales y transformaciones $f(ax+b)$ | Ya tratados de forma general en la Parte I. | **Tema 2** |
