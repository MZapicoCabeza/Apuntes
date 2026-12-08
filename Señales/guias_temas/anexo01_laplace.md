# Guía del Anexo 1: Variable Continua — Transformada de Laplace *(+ nota sobre Anexo 2: Transformada Z)*

## 1. Ficha del Anexo
- **Bloque:** Anexos — Transformadas de Variable Compleja (confirmado en [Tema1.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema1.pdf) slide 11/12 y [Tema10_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema10_jm.pdf) pág. 45: *"material sobre descomposición en fracciones parciales — importante para los Anexos I y II"*).
- **Título oficial:** *Anexo 1: Variable continua — Transformada de Laplace* (y *Anexo 2: Variable discreta — Transformada Z*).
- **Archivos en `profesor/`:**
  - *(No existen diapositivas PDF propias para los Anexos 1 y 2 en `profesor/`).*
  - [EJERCICIOS LAPLACE.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/EJERCICIOS%20LAPLACE.pdf) (7 páginas, cuaderno de Academia Fourier Online con **16 ejercicios completos de Oppenheim 2.ª ed., Cap. 9**).

---

## 2. Propósito y Rol en la Asignatura
Generaliza la Transformada de Fourier en variable continua (Tema 7) sustituyendo las exponenciales imaginarias $e^{j\xi x}$ por **exponenciales complejas generales $e^{sx}$** ($s = \sigma + j\omega$, estudiadas en el Tema 4), permitiendo analizar señales sin TF convencional (crecientes, inestables) y caracterizar de forma algebraica unificada los **SLI continuos racionales** mediante **polos, ceros y Región de Convergencia (ROC)**.

> **Hallazgo clave de `EJERCICIOS LAPLACE.pdf`:** El 100 % de los ejercicios del archivo corresponde a la **Transformada de Laplace BILATERAL** (Oppenheim Cap. 9, secciones 9.1–9.8). No hay ningún ejercicio de Transformada de Laplace unilateral ni de EDOs con condiciones iniciales no nulas.

---

## 3. Estructura de Apartados y Subapartados Recomendada (deducida de `EJERCICIOS LAPLACE.pdf` + Oppenheim Cap. 9)
1. **Definición de la Transformada de Laplace Bilateral y Relación con la TF**
   - Definición integral $X(s) = \int_{-\infty}^\infty x(t)e^{-st}\,dt$ con $s = \sigma + j\omega$.
   - Relación exacta con Fourier: $X(\sigma + j\omega) = \mathbf{TF}\{x(t)e^{-\sigma t}\}$; la TF existe si el eje imaginario $\Re\{s\} = 0$ pertenece a la ROC.
2. **Región de Convergencia (ROC) y Diagrama de Polos y Ceros**
   - Polos ($\times$) y ceros ($\circ$) en el plano $s$ (incluyendo cancelaciones polo-cero y ceros/polos en el infinito).
   - Propiedades fundamentales de la ROC: franjas verticales paralelas al eje $j\omega$; no contiene polos; señales de duración finita ($\text{ROC}=\mathbb{C}$), derechas ($\Re\{s\}>\sigma_{\max}$), izquierdas ($\Re\{s\}<\sigma_{\min}$) y bilaterales ($\sigma_1 < \Re\{s\} < \sigma_2$).
   - Número de señales distintas compatibles con una expresión racional $X(s)$ (una por cada franja sin polos).
3. **Transformada Inversa de Laplace por Descomposición en Fracciones Simples**
   - Polos reales simples, polos múltiples, polos complejos conjugados y **fracciones impropias** (división polinómica $\to$ términos $\delta(t), \delta'(t)$).
   - Uso obligatorio de la ROC para decidir si cada término es causal ($u(t)$) o anticausal ($-u(-t)$).
4. **Propiedades de la Transformada de Laplace Bilateral**
   - Linealidad (intersección de ROCs, posible ampliación por cancelación polo-cero), desplazamiento en tiempo y en $s$, escalado temporal, inversión temporal ($x(-t) \leftrightarrow X(-s)$, $\text{ROC} = -R$), conjugación, derivación en tiempo ($sX(s)$) y en $s$, integración y convolución ($X(s)H(s)$).
5. **Análisis y Caracterización de SLI Continuos mediante $H(s)$**
   - Función del sistema $H(s) = \mathcal{L}\{h(t)\}$ a partir de EDOs lineales con coeficientes constantes.
   - **Causalidad** (ROC a la derecha del polo más a la derecha + grado numerador $\le$ grado denominador) y **Estabilidad BIBO** (el eje imaginario $\Re\{s\}=0$ pertenece a la ROC; para sistemas causales racionales, todos los polos en el semiplano izquierdo $\Re\{s\}<0$).
   - **Representación en diagramas de bloques** usando integradores $1/s$, sumadores y ganancias: cascada, paralelo, forma directa I y forma directa II (canónica).

---

## 4. Conceptos Básicos, Definiciones y Fórmulas Clave
- **Transformada de Laplace bilateral:**
  $$X(s) = \int_{-\infty}^{\infty} x(t)e^{-st}\,dt, \qquad s = \sigma + j\omega \in \text{ROC}(X).$$
- **Pares elementales clave (con ROC obligatoria):**
  - $\delta(t - t_0) \leftrightarrow e^{-st_0}$, $\text{ROC} = \mathbb{C}$.
  - $e^{-at}u(t) \leftrightarrow \frac{1}{s+a}$, $\Re\{s\} > -\Re\{a\}$.
  - $-e^{-at}u(-t) \leftrightarrow \frac{1}{s+a}$, $\Re\{s\} < -\Re\{a\}$.
  - $\frac{t^{n-1}}{(n-1)!}e^{-at}u(t) \leftrightarrow \frac{1}{(s+a)^n}$, $\Re\{s\} > -\Re\{a\}$.
  - $e^{-at}\cos(\omega_0 t)u(t) \leftrightarrow \frac{s+a}{(s+a)^2+\omega_0^2}$ y $e^{-at}\sin(\omega_0 t)u(t) \leftrightarrow \frac{\omega_0}{(s+a)^2+\omega_0^2}$, $\Re\{s\} > -\Re\{a\}$.
- **Criterios de causalidad y estabilidad en el plano $s$:**
  - Sistema **causal** y racional $\implies$ ROC es semiplano derecho $\Re\{s\} > \sigma_{\max}$.
  - Sistema **estable BIBO** $\iff$ el eje imaginario $\Re\{s\} = 0$ está incluido en la ROC.
  - Sistema racional **causal y estable** $\iff$ todos los polos de $H(s)$ tienen $\Re\{p_i\} < 0$.

---

## 5. Convenciones de Notación Observadas
- En `EJERCICIOS LAPLACE.pdf` (Oppenheim Cap. 9) se utiliza la notación estándar universal: $t$, $x(t), y(t), h(t)$, variable compleja $s = \sigma + j\omega$, ejes $\Re$ e $\Im$, polos $\times$, ceros $\circ$, integradores $1/s$ y ROC escrita como $\Re\{s\} > \sigma_0$ o $\sigma_1 < \Re\{s\} < \sigma_2$.
- *Decisión a confirmar en `PLAN_PROYECTO.md`:* decidir si en el Anexo 1 se mantiene $(t, s=\sigma+j\omega)$ (universal en Laplace) o se adapta a $(x, s=\sigma+j\xi)$ como en los Temas 1–7.

---

## 6. Hitos de Conocimiento (Checklist de Dominio)
- [ ] Calcular $X(s)$ y determinar con rigor su ROC (por convergencia integral y por propiedades).
- [ ] Representar mapas de polos y ceros (contando correctamente ceros en $\infty$ y cancelaciones) y enumerar todas las señales compatibles con una $X(s)$ racional.
- [ ] Relacionar la ROC con propiedades temporales (derecha, izquierda, bilateral, finita, absolutamente integrable / existencia de TF de $e^{-\sigma_0 t}x(t)$).
- [ ] Invertir cualquier $X(s)$ racional (polos simples, múltiples, complejos conjugados, fracciones impropias) mediante **fracciones simples** respetando la ROC dada.
- [ ] Resolver sistemas de EDOs acopladas y hallar $H(s)$ y la EDO a partir de diagramas de bloques (paralelo, forma directa I y II con integradores $1/s$).
- [ ] Analizar estabilidad BIBO y causalidad de sistemas paramétricos en función de la ubicación de los polos en el plano $s$.

---

## 7. Mapa Completo de los 16 Ejercicios de `EJERCICIOS LAPLACE.pdf` (Oppenheim Cap. 9)
| Bloque | Ejercicios (Oppenheim Cap. 9) | Técnicas y conceptos evaluados |
| :--- | :--- | :--- |
| **Definición, convergencia y ROC** | `9.1, 9.2, 9.3, 9.4` | Convergencia de 6 integrales; misma $X(s)$ con distinta ROC ($u(t-1)$ vs $u(-t-t_0)$); intersección de ROCs; polos complejos conjugados con ROC izquierda. |
| **Polos/ceros, relación con Fourier y restricciones ROC** | `9.5, 9.6, 9.7, 9.8, 9.23` | Conteo de ceros finitos y en $\infty$ (con cancelación); compatibilidad de polo en $s=2$ con $L^1$; 4 franjas ROC posibles; existencia de TF de $e^{2t}x(t) \implies -3<\Re\{s\}<-1$; cruce de 4 diagramas polo-cero con 4 propiedades temporales/integrabilidad. |
| **Transformada inversa y propiedades** | `9.9, 9.13, 9.22` | Fracciones simples con ROC derecha, izquierda y franja; polos múltiples, complejos conjugados y **fracción impropia** con $\delta(t)$; inversión temporal $x(t)+\alpha x(-t)$. |
| **EDOs, estabilidad y diagramas de bloques** | `9.15, 9.16, 9.17, 9.35` | Sistema acoplado de 2 EDOs con $\delta(t)$; EDO paramétrica de 3.er orden (cancelación de polo y rango de $\alpha$ para estabilidad BIBO); diagrama en paralelo y **forma directa II** con integradores $1/s$. |

---

## 8. Guía de Recopilación y Clasificación en Libros (`libros/`)

### Qué SÍ incluir para el Anexo 1 (Transformada de Laplace)
- **Oppenheim (2.ª ed.):** **Capítulo 9, secciones 9.0–9.8** (Laplace bilateral, ROC, polos/ceros, inversa por fracciones simples, propiedades, caracterización de SLI y diagramas de bloques con integradores $1/s$).
- **Soliman & Srinath / Hsu:** Capítulos de Transformada de Laplace en la parte **bilateral** (definición, ROC, fracciones simples, $H(s)$, causalidad/estabilidad, diagramas de bloques).

### Qué NO incluir (Exclusiones)
- **Transformada de Laplace unilateral con condiciones iniciales no nulas** (Oppenheim Sec. 9.9): no aparece en ningún ejercicio de `EJERCICIOS LAPLACE.pdf` (incluir, a lo sumo, una breve nota comparativa si el usuario lo desea).
- **Integración compleja de contorno (fórmula de Bromwich / teorema de los residuos)** para la inversa.
- **Análisis de circuitos RLC complejos** y teoría avanzada de control (criterio de Routh-Hurwitz completo, lugar geométrico de las raíces, margen de fase/ganancia).

---

## Nota sobre el Anexo 2: Variable Discreta — Transformada Z
Aunque en [Tema1.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema1.pdf) (slide 11/12) y [Tema10_jm.pdf](file:///home/mar-a-zapico/Documentos/SyS/profesor/Tema10_jm.pdf) (pág. 45) figura el **Anexo 2: Transformada Z**, **no hay ningún archivo PDF de diapositivas ni ejercicios de Transformada Z en `profesor/`**. Por paralelismo exacto con el Anexo 1 y Oppenheim Cap. 10 (secciones 10.0–10.8), su alcance natural si se decide incluirlo en el libro maestro sería: Transformada Z **bilateral** $X(z)=\sum_{n=-\infty}^\infty x(n)z^{-n}$, ROC en el plano $z$ (anillos concéntricos, interior/exterior de círculos), relación con la DTFT en el círculo unidad $|z|=1$, inversa por fracciones parciales en $z^{-1}$ y series de potencias, propiedades, caracterización de SLI discretos ($H(z)$, causalidad y estabilidad BIBO respecto a $|z|=1$) y diagramas de bloques con retardos $z^{-1}$.
