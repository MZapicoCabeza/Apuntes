# INDISPENSABLES DE EXAMEN — Señales y Sistemas (13 convocatorias, 2022–2025)

> **INSTRUCCIÓN OBLIGATORIA PARA EL AGENTE**
> Lee este documento **entero antes de redactar o revisar cualquier tema, anexo o apéndice** (`src/temaNN.tex`, `src/anexo01_laplace.tex`, `src/anexo02_z.tex`, `src/apendice_examenes.tex`). Luego ve a la sección §3 del tema que toque y aplica su lista:
> 1. **Fórmulas críticas** → `\[ \destacar{...} \]` (solo las de la lista «Destacar»; con moderación).
> 2. **Trampas** → una caja `\begin{nota}[Clave de examen: ...]` por trampa, breve, diciendo qué error penaliza el profesor.
> 3. **Demostraciones marcadas «desde primeros principios»** → completas, partiendo solo de las definiciones de análisis/síntesis; cada propiedad auxiliar se demuestra aparte (nunca «por tabla»).
> 4. **Ejercicios de examen** → resueltos paso a paso, etiquetados `[Examen]`, con `\fuente{Examen Mayo 2025, Ej. 1}` (o `Examen Mayo 2025 (Datos), Práct. 2`); si piden «por dos vías», se resuelven **las dos** y se comprueba que coinciden.
> 5. Todo resultado numérico citado aquí que entre en un `.tex` necesita su test en `scripts/verificacion/temaNN.py` (CLAUDE.md).
>
> Fuentes: `Examenes/*.pdf` (escaneados, leídos uno a uno) y la tabla maestra `guias_temas/examenes.md` §2 (inventario de los 44 apartados, puntos, dificultad y tema). Este documento es el **destilado**; la tabla es el **inventario**.

---

## 1. Radiografía del examen

### 1.1 Formato
- **Teleco/general** (Enero, Mayo, Junio, Julio): 2–4 problemas largos, 1,5–4 p cada uno.
- **Ciencia e Ingeniería de Datos** (Mayo, Julio, Junio): **Parte teórica** (cuestiones cortas de 0,5–1 p + una demostración larga de 2–4 p) y **Parte práctica** (2 problemas).
- Los apartados están puntuados finamente (0,25–1 p): se puntúa cada paso por separado, así que **cada ejercicio del libro debe mostrar los pasos intermedios con su resultado parcial**.

### 1.2 Las cinco leyes del profesor
1. **«Desde las definiciones»**: en la demostración larga pide partir *solo* de análisis/síntesis y añade: *«cualquier otro resultado o propiedad que utilice, incluyendo las del formulario, deberá demostrarlo»* (Mayo 2024 Datos, Ej. 2). En Julio 2023 Datos (4 p) incluso reparte: 1,5 p por usar las propiedades y 2,5 p por demostrar cada una.
2. **Doble vía**: «calcule la salida operando *exclusivamente* en el dominio real y después *exclusivamente* en el espectral» (Julio 2022, Enero 2023, Junio 2023, Mayo 2024 Datos, Junio 2024 Datos, Mayo 2025 Datos). Convolución/EDO/ec. en diferencias ↔ TF/DSF/Laplace/Z.
3. **Cuestiones cortas con trampa de hipótesis** (0,5 p): la respuesta correcta suele ser «**no en general / solo si …**» (linealidad, caso $n=m$, ROC, etc.).
4. **Todo con gráficas**: «represente», «esboce», «dibuje módulo y fase», «diagrama de polos y ceros». Los espectros de muestreo se dibujan siempre.
5. **Sistemas desde todos los ángulos**: casi cada sistema se pregunta con la batería completa: linealidad, invarianza, memoria, causalidad, estabilidad BIBO, invertibilidad, $h$ o «conjunto de respuestas al impulso» $h(x;x')$.

### 1.3 Peso por tema (44 apartados)

| Bloque | Principal | Total (incl. secundario) | Qué cae |
|---|---|---|---|
| **T11** Muestreo, C/D–D/C | 8 (+1) | 9 | **Casi todos los exámenes.** Cadena C/D→$H_d$→D/C, trenes no ideales, reconstructores no ideales |
| **T7** TF-VC | 8 | 21 | Pares, propiedades, producto↔convolución, simetrías/causalidad, $\TF[u]$, señales a tramos |
| **A1** Laplace | 5 | 5 | EDO o bloques → $H(s)$, polos/ceros, ROC, causal/estable/inverso |
| **T6** DSF-VC | 5 | 11 | Parseval, media onda, filtrado de armónicos, Gibbs |
| **T3** Sistemas, conv., correl. | 4 | 18 | Propiedades, $h(x;x')$, correlación, convolución |
| **A2** Z | 3 | 3 | Ec. en diferencias, ROC compatible con la entrada |
| **T9** DSF-VD | 3 | 3 | Convergencia (suma finita), producto de periódicas, SLIT con entrada periódica |
| **T10** TF-VD | 2 | 5 | Doble vía con exponenciales, bloques con filtros ideales |
| **T2** Espacios | 2 | 6 | Hamel/Hilbert, ortogonalidad, energía |
| **T5** Distribuciones | 1 | 4 | Derivada generalizada, TF en $\mathcal S'$ |
| **T8** Señales VD | 0 | 7 | Instrumental ($u(n)$, $\delta(n)$, exponenciales, sinc discreta) |
| **T1, T4** | 0 | 1 | Integrados en T2, T6, T7 |

---

## 2. Formulario mínimo que aparece en los exámenes (debe estar destacado en su tema)

| Resultado | Dónde se usó | Tema |
|---|---|---|
| $\langle e^{jn\xi_0x},e^{jm\xi_0x}\rangle=\int_{\langle X_0\rangle}e^{j(n-m)\xi_0x}dx=X_0\,\delta(n-m)$ | Mayo 2025 Datos T2; base de Parseval | T1/T2/T6 |
| $g(x)=\int f(x')h(x;x')dx'$ **solo si el sistema es lineal** | Mayo 2025 Datos T1 | T3 |
| $R_{fg}(x)=\int f(x+x')g^*(x')dx'$, $R_f(0)=E[f]$; $g=\beta f(x-x_0)\Rightarrow R_{gf}(x)=\beta R_f(x-x_0)$ | Enero 2024 C1 | T3 |
| $\langle T',\phi\rangle=-\langle T,\phi'\rangle$; $\frac{d}{dx}\operatorname{sgn}x=2\delta(x)$; $\frac{d}{dx}\rect(\frac{x-x_0}{\Delta})=\delta(x-x_0+\frac\Delta2)-\delta(x-x_0-\frac\Delta2)$ | Mayo 2024 Datos T1; Julio 2023 Datos | T5 |
| $\langle\TF[T],\phi\rangle=\langle T,\TF[\phi]\rangle$ ($\phi\in\mathcal S$); $\TF[\delta^{(n)}]=(j\xi)^n$ | Mayo 2024 Datos T1 | T5/T7 |
| Parseval DSF-VC: $\int_{\langle X_0\rangle}\lvert f_0\rvert^2dx=X_0\sum_m\lvert a(m)\rvert^2$ | Mayo 2024 Datos T2 | T6 |
| $\sum_{m\ge1}\frac{\sin^2(m\pi/4)}{m^2}=\frac{3\pi^2}{32}$ (en general $\sum_{m\ge1}\frac{\sin^2(m\alpha)}{m^2}=\frac{\alpha(\pi-\alpha)}2$, $0\le\alpha\le\pi$) | Mayo 2024 Datos T2 | T6 |
| Media onda: $f_0(x)=-f_0(x+\frac{X_0}2)\iff a(2k)=0\ \forall k$ (incluido $a(0)$) | Enero 2023 Ej. 3 | T6 |
| Gibbs: sobreoscilación $\to\approx8{,}95\,\%$ del salto; en el salto converge a $\tfrac12[f_0(x^+)+f_0(x^-)]$ | Julio 2023 Datos T1 | T6 |
| $\TF[u(x)]=\pi\delta(\xi)+\frac1{j\xi}$; $\TF[1]=2\pi\delta(\xi)$; $\TF[\operatorname{sgn}x]=\frac2{j\xi}$ | Julio 2023 Datos T2 (4 p) | T7 |
| $\frac{a}{a^2+x^2}\leftrightarrow\pi\operatorname{sgn}(a)\,e^{-\lvert a\rvert\lvert\xi\rvert}$ (dualidad de $e^{-a\lvert x\rvert}$) | Julio 2022 Ej. 3 | T7 |
| $\sinc(Wx)\leftrightarrow\frac{\pi}{W}\rect(\frac{\xi}{2W})$ (paso bajo de corte $W$) | Enero 2023, Enero 2024, Mayo 2024, Mayo 2025 Datos | T7 |
| $\TF[f\,g]=\frac1{2\pi}F*G$; $\TF[\lvert f\rvert^2]=\frac1{2\pi}F(\xi)*F^*(-\xi)$; sop$(F*G)$=suma de soportes | Julio 2022 Ej. 2, Mayo 2025 Ej. 3, Enero 2023 Ej. 1 | T7 |
| Real: $f_e\leftrightarrow\Re\{F\}$, $f_o\leftrightarrow j\Im\{F\}$; causal: $f=2f_e\,u$ en $x>0$ | Enero 2022 Ej. 2 | T7 |
| $a^{\lvert n\rvert}\leftrightarrow\frac{1-a^2}{1-2a\cos\Omega+a^2}$ ($\lvert a\rvert<1$); con $a=\frac13$: $\frac{4}{5-3\cos\Omega}$ | Junio 2024 Datos Ej. 4 | T10 |
| $\frac{\Omega_c}{\pi}\sinc(\Omega_cn)\leftrightarrow\rect(\frac{\Omega}{2\Omega_c})$ en $[-\pi,\pi]$; $\delta(n)-\frac12\sinc(\frac\pi2n)\leftrightarrow$ paso alto | Junio 2024 Ej. 4 | T10 |
| $F_s(\xi)=\frac1{X_s}\sum_kF(\xi-k\xi_s)$; $X(\Omega)=F_s(\Omega/X_s)$; $\Omega=X_s\xi$ | T11 en casi todos | T11 |
| $f\cdot p_0$, $p_0=\sum_mc(m)e^{jm\xi_0x}\Rightarrow F_s(\xi)=\sum_mc(m)F(\xi-m\xi_0)$ | Enero 2024, Mayo 2024, Mayo 2025 | T6/T7/T11 |
| ROC a la derecha del polo $\to+Ae^{px}u(x)$; a la izquierda $\to-Ae^{px}u(-x)$ | Todos los de Laplace | A1 |
| ROC $\lvert z\rvert>\lvert p\rvert\to p^nu(n)$; $\lvert z\rvert<\lvert p\rvert\to-p^nu(-n-1)$ | Todos los de Z | A2 |
| Estable BIBO $\iff$ eje $j\xi$ ($\Re s=0$) $\subset$ ROC; en Z, $\lvert z\rvert=1\subset$ ROC | A1, A2 | A1/A2 |

---

## 3. Qué destacar en cada tema

Formato de cada bloque: **Cae** (qué examen) · **Destacar** · **Notas «Clave de examen»** · **Demostraciones desde primeros principios** · **Ejercicios `[Examen]`**.

### Tema 1 — Introducción (números complejos)
- **Cae**: indirectamente (ortogonalidad de exponenciales, Mayo 2025 Datos T2).
- **Destacar**: Euler $e^{j\theta}=\cos\theta+j\sin\theta$; $\int_{\langle X_0\rangle}e^{jk\xi_0x}dx=X_0\,\delta(k)$.
- **Clave de examen**: la integral anterior vale $X_0$ (no $0$) cuando $k=0$; es la base de *todas* las demostraciones de DSF y Parseval.

### Tema 2 — Espacios de funciones (señales)
- **Cae**: Mayo 2023 Datos T1 (tipos de base en dimensión infinita); Mayo 2025 Datos T2 (ortogonalidad); energía en Enero 2024 C1.
- **Destacar**: $\langle e^{jnx},e^{jmx}\rangle_{\mathcal P(2\pi)}=2\pi\,\delta(n-m)$; definición de base de Hilbert (completitud ⇔ Parseval ⇔ $\langle f,\varphi_m\rangle=0\ \forall m\Rightarrow f=0$).
- **Clave de examen**:
  - «¿Es $\{e^{jnx},e^{jmx}\}$ ortogonal para todo $n,m\in\mathbb Z$?» → **No**: solo para $n\ne m$; con $n=m$ el producto vale $2\pi\neq0$. Ortonormal requiere dividir por $\sqrt{2\pi}$.
  - **Hamel** = combinaciones lineales **finitas** (algebraica; en dimensión infinita de un Hilbert es no numerable e inútil para el análisis). **Hilbert** = ortonormal completa con desarrollos **infinitos** convergentes en norma: $\lim_N\lVert f-\sum_{\lvert m\rvert\le N}\langle f,\varphi_m\rangle\varphi_m\rVert=0$. Mencionar sucesión de Cauchy y completitud.
- **Ejercicios `[Examen]`**: Mayo 2023 Datos T1; Mayo 2025 Datos T2; energía de $f(x)=\rect(x-2)+\rect(\frac{x-5}{3})$ (Enero 2024 C1.1: $E=4$, pulsos disjuntos).

### Tema 3 — Sistemas, convolución y correlación
- **Cae**: Enero 2022 Ej. 1 (FIR); Mayo 2023 Datos E4 y Mayo 2024 Datos Ej. 4 (operadores variantes); Mayo 2025 Datos T1; Enero 2024 C1 (correlación). Además, la batería de propiedades se pide en casi todos los problemas de Laplace/Z.
- **Destacar**: $g(x)=\int f(x')h(x;x')dx'$ (lineal); invariante $\iff h(x;x')=h(x-x')$; causal $\iff h(x;x')=0$ para $x<x'$; sin memoria $\iff h(x;x')=c(x)\delta(x-x')$; BIBO (SLIT) $\iff\int\lvert h\rvert<\infty$ / $\sum\lvert h(n)\rvert<\infty$; $R_{gf}(x)=\beta R_f(x-x_0)$.
- **Clave de examen**:
  - «Conocidas todas las $h(x;x')$, ¿queda determinada la salida para toda $f$?» → **solo si el sistema es lineal** (y continuo para meter el operador dentro de la integral $f=\int f(x')\delta(x-x')dx'$). Contraejemplo: $g=f^2$.
  - **Test de invarianza con el núcleo**: si en $h(x;x')$ aparece $2x-x'$, $x-2x'$, $(2x-3)x'$… → **variante**; dar contraejemplo concreto ($\delta(x)$ vs $\delta(x-1)$).
  - **Orden de subíndices en correlación**: $R_{gf}(x)=\beta R_f(x-x_0)$ pero $R_{fg}(x)=\beta^*R_f(x+x_0)$.
  - FIR $y(n)=\sum_{m=1}^{6}(-1)^m x(n-m)$: $h(n)=\sum_{m=1}^6(-1)^m\delta(n-m)$, causal, estable (FIR), **con** memoria; respuesta a $u(n)$ alterna $-1,0,-1,0,\dots$ y se queda en $0$ desde $n=6$.
- **Demostración desde primeros principios**: $R_{gf}$ en función de $R_f$ (cambio de variable $x'\to x'+x_0$ dentro de la integral).
- **Ejercicios `[Examen]`**: Enero 2022 Ej. 1; Mayo 2023 Datos E4 ($g(x)=\int f(\tau)e^{-j(2x-3)\tau}d\tau=F(2x-3)$: lineal, variante, con memoria, no causal, **no** BIBO porque $\int\lvert h(x;\tau)\rvert d\tau=\int1\,d\tau=\infty$; salida para el medio coseno de soporte $[0,2]$); Mayo 2024 Datos Ej. 4 ($G(\xi)=F(2\xi)\rect(\xi/4)$ ⇒ $h(x;x_0)=\frac2\pi\sinc(2(x-2x_0))$: lineal, variante); Mayo 2025 Datos T1; Enero 2024 C1.2–C1.3.

### Tema 4 — Señales de partida (VC)
- **Cae**: transversal. Pulsos $\rect$, $\Lambda$, $\sinc$, escalón, signo, exponenciales en todos los problemas.
- **Destacar**: convención $\sinc(u)=\sin u/u$ (**no normalizada**) — el profesor escribe $\sinc(\pi x)$, $\sinc(6\pi x)$, $\sinc(x)$ con esta convención.
- **Clave de examen**: al leer $\sinc(Wx)$ identificar al instante el paso bajo $\frac\pi W\rect(\frac{\xi}{2W})$ de corte $W$.

### Tema 5 — Distribuciones
- **Cae**: Mayo 2024 Datos T1 (2 p); y como herramienta en Julio 2023 Datos (T2 y Ej. 4) y en todos los «señales a tramos».
- **Destacar**: $\langle T',\phi\rangle=-\langle T,\phi'\rangle$; $\langle\TF[T],\phi\rangle=\langle T,\TF[\phi]\rangle$; $\TF[\delta^{(n)}(x)]=(j\xi)^n$; regla de saltos: cada salto $\Delta_k$ en $x_k$ aporta $\Delta_k\delta(x-x_k)$ a $f'$.
- **Clave de examen**:
  - La TF generalizada se define sobre **distribuciones temperadas** $\mathcal S'$ porque $\TF$ lleva $\mathcal S$ en $\mathcal S$; sobre $\mathcal D'$ (soporte compacto) no se puede, porque la TF de una función test de soporte compacto ya no es de soporte compacto.
  - La derivada de $\Lambda(\frac{x-1}{2})$ es dos pulsos de signo opuesto; la de $\rect$ son dos deltas. Pedidas explícitamente: $\delta$, $\rect(\frac{x-1}{2})$, $\Lambda(\frac{x-1}{2})$.
- **Demostración desde primeros principios** (2 p): derivada generalizada (integración por partes para distribución regular + decaimiento de $\phi$) y TF generalizada aplicada a $\delta'$.
- **Ejercicios `[Examen]`**: Mayo 2024 Datos T1 completo (a–d).

### Tema 6 — DSF en VC
- **Cae**: Enero 2023 Ej. 3 (3 p), Julio 2023 Datos T1 (Gibbs), Mayo 2024 Datos T2 (Parseval), Junio 2024 Ej. 3, Mayo 2025 Datos Práct. 1; y como herramienta en todos los trenes de muestreo no ideales.
- **Destacar**: análisis/síntesis con $m$; Parseval; $a(m)=\frac1{X_0}F_{\text{tramo}}(m\xi_0)$ (periodización ↔ muestreo de la TF del tramo, Enero 2024 C1); respuesta de un SLIT a periódica: $g_0(x)=\sum_m a(m)H(m\xi_0)e^{jm\xi_0x}$; media onda.
- **Clave de examen**:
  - **Armónica impar**: $f_0(x)=-f_0(x+\frac{X_0}2)\iff a(m)=0$ para todo $m$ par, **incluido $m=0$**. El enunciado de Enero 2023 dice «excepto $m=0$»: si se admite $a(0)\neq0$ la relación correcta es $f_0(x)-a(0)=-[f_0(x+\frac{X_0}2)-a(0)]$. Explicarlo en una nota.
  - **Armónica par** ($a(m)=0$ para $m$ impar) $\iff f_0(x)=f_0(x+\frac{X_0}2)$ ⇒ $X_0/2$ ya es periodo ⇒ $X_0$ **nunca** es el periodo fundamental (Enero 2023 3e).
  - **Gibbs**: solo con discontinuidades de salto; al crecer $N$ el pico se estrecha y se acerca al salto pero **no baja** de $\approx9\,\%$; el error en $L^2$ sí tiende a $0$ (convergencia en norma, no uniforme). Ilustrar con la onda cuadrada y $N=5,20,100$.
  - **Ceros de $H(m\xi_0)$**: antes de calcular, mirar qué armónicos anula el filtro. Mayo 2025 Datos: $h(x)=\cos(\frac{3\pi}5x)\rect(\frac x{10})$, $X_0=10$ ⇒ $H(m\frac\pi5)=0$ salvo $m=\pm3$: solo pasan dos armónicos y el sistema **no es invertible**.
  - **Parseval para sumar series**: elegir el tren $\rect_{0,\Delta}$ adecuado, separar $m=0$ y usar $\sum_{m\ge1}=\frac12\sum_{m\neq0}$.
  - Reconstruir entrada desde la salida (Junio 2024 Ej. 3): $a_f(m)=a_g(m)/H(m\xi_0)$ solo donde $H\ne0$; con $H(\xi)=1-\xi^2/100$ y líneas en $0,\pm3$: $H(\pm3)=0{,}91$.
- **Demostraciones desde primeros principios**: Parseval DSF-VC (solo con análisis/síntesis y ortogonalidad demostrada); media onda en los dos sentidos.
- **Ejercicios `[Examen]`**: Enero 2023 Ej. 3 (a–e, con $f_0(x)=x$ en $0<x<1$, $X_0=2$); Mayo 2024 Datos T2; Julio 2023 Datos T1; Junio 2024 Ej. 3; Mayo 2025 Datos Práct. 1 (triangular asimétrica por derivada generalizada, $a(0)$ por área); Mayo 2024 Ej. 1b–c (TF de periódica + filtro $2\sinc(\pi x)$).

### Tema 7 — TF en VC
- **Cae**: Enero 2022 Ej. 2 (3 p), Julio 2022 Ej. 2–3, Julio 2023 Datos T2 (4 p) y Ej. 4, Enero 2024 C1, Mayo 2024 Ej. 1, Mayo 2024 Datos Ej. 4, Mayo 2025 Ej. 3; y es la herramienta de todo T11.
- **Destacar**: análisis/síntesis con $\frac1{2\pi}$ en la síntesis; $\TF[u]$; $\TF[fg]=\frac1{2\pi}F*G$; dualidad; derivación $\TF[f']=j\xi F$; simetrías de señal real; pares $\sinc\leftrightarrow\rect$ y $\frac{a}{a^2+x^2}$.
- **Clave de examen**:
  - **$\TF[u(x)]$ desde las definiciones** (4 p): $u=\frac12+\frac12\operatorname{sgn}$; demostrar aparte $\frac d{dx}\operatorname{sgn}=2\delta$, $\TF[\delta]=1$, $\TF[1]=2\pi\delta$ (dualidad en $\mathcal S'$), $\TF[f']=j\xi F$ y por qué al dividir por $j\xi$ aparece $c\,\delta(\xi)$ con $c=0$ por imparidad de $\operatorname{sgn}$.
  - **Causalidad y simetría** (Enero 2022): para $f$ real y causal, $\Re\{F\}$ determina $f$ entera ($f=2f_e$ en $x>0$); $\Im\{F\}$ **pierde** un posible $c\,\delta(x)$ en el origen (par ⇒ solo aporta a la parte real). Se corrige dando el peso de la delta o sabiendo que no la hay. Módulo y fase por separado tampoco bastan en general.
  - **Factor $\frac1{2\pi}$** en producto ↔ convolución: el error más repetido.
  - **Soportes**: si sop $F=[-\xi_M,\xi_M]$, sop $\TF[\lvert f\rvert^2]=[-2\xi_M,2\xi_M]$. Interferometría $i(x)=\lvert f+e^{j\xi_0x}\rvert^2$: líneas laterales en $\xi_0\pm\xi_M$ (y su imagen), central en $\pm2\xi_M$, delta en $0$ ⇒ sin solape $\iff\xi_0\ge3\xi_M$ (el enunciado dice «máximo $\xi_0$» pero la condición es un **mínimo**).
  - **No linealidad cuadrática** $g=f+\frac1{4\pi}f^2$ con $F$ pasabanda en $[\xi_1,\xi_2]$: $F*F$ ocupa $[-2(\xi_2-\xi_1),2(\xi_2-\xi_1)]$ y $\pm[2\xi_1,2\xi_2]$; recuperar con pasabanda ideal en $[\xi_1,\xi_2]$ exige $2(\xi_2-\xi_1)\le\xi_1$ (⇔ $\xi_2\le\frac32\xi_1$) y $\xi_2\le2\xi_1$ (ya implicada). Datos del examen: $\xi_1=8\pi,\xi_2=12\pi$ (justo en el límite).
  - **Señales a tramos** (también complejas: parte real e imaginaria en gráficas, Julio 2023 Datos Ej. 4): derivar dos veces en sentido generalizado, transformar deltas, dividir por $(j\xi)^2$ y comprobar $F(0)=\int f$. Nunca integrar tramo a tramo.
  - $\frac{a}{a^2+x^2}$ para $a>0$, $a<0$ y unificado con $\operatorname{sgn}(a)$ y $\lvert a\rvert$; cascada con $h(x)=\frac{b}{b^2+x^2}$ y $H(\xi)=\rect(\xi/2B)$ ⇒ $G(\xi)=\pi^2\operatorname{sgn}(a)\operatorname{sgn}(b)\,e^{-(\lvert a\rvert+\lvert b\rvert)\lvert\xi\rvert}\rect(\frac\xi{2B})$ (producto de las tres TF; luego $g(x)$ integrando en $\lvert\xi\rvert<B$).
- **Demostraciones desde primeros principios**: $\TF[u]$ con todas sus propiedades auxiliares; $f$ real ⇒ $F(-\xi)=F^*(\xi)$ y $f_e\leftrightarrow\Re F$.
- **Ejercicios `[Examen]`**: Enero 2022 Ej. 2; Julio 2022 Ej. 2 y 3; Julio 2023 Datos T2 y Ej. 4; Enero 2024 C1.4–5 (TF de dos pulsos y DSF de su periodización con $X_0=12$); Mayo 2024 Ej. 1a ($f_0\rect(\frac{x-1}{5})$, tramo enventanado); Mayo 2024 Datos Ej. 4; Mayo 2025 Ej. 3.

### Tema 8 — Señales de partida (VD)
- **Cae**: transversal (Enero 2022 Ej. 1, todos los problemas de Z y TF-VD).
- **Destacar**: $u(n)$, $\delta(n)$, $a^nu(n)$, $a^nu(-n-1)$, $a^{\lvert n\rvert}$, sinc discreta $\frac{\Omega_c}{\pi}\sinc(\Omega_cn)$; periodicidad de $e^{j\Omega_0n}$ solo si $\Omega_0/2\pi\in\mathbb Q$.
- **Clave de examen**: periodo fundamental de sumas/productos de sinusoides discretas (Junio 2023 Ej. 3: $1+\cos(\frac\pi3n)$ y $\sin(\frac\pi3n+\frac\pi4)$, $N_0=6$).

### Tema 9 — DSF en VD
- **Cae**: Junio 2023 Ej. 3, Junio 2024 Datos Ej. 2 (1 p) y Ej. 4.
- **Destacar**: $a(m)=\frac1{N_0}\sum_{\langle N_0\rangle}x_0(n)e^{-jm\Omega_0n}$ (el $\frac1{N_0}$ en el análisis); $a(m+N_0)=a(m)$; producto de periódicas ↔ **convolución periódica** de coeficientes; salida de SLIT: $y_0(n)=\sum_{\langle N_0\rangle}a(m)H(m\Omega_0)e^{jm\Omega_0n}$.
- **Clave de examen**:
  - «¿Cuándo se usa y qué criterios de convergencia?» → toda $x_0\in\mathcal D(N_0)$; la síntesis es una **suma finita** de $N_0$ términos ⇒ converge **siempre y exactamente**, sin Dirichlet ni Gibbs (contraste explícito con DSF-VC).
  - Coeficientes de un producto: por convolución periódica **y** por desarrollo trigonométrico directo (Junio 2023 3c–d) — deben coincidir.
- **Ejercicios `[Examen]`**: Junio 2023 Ej. 3; Junio 2024 Datos Ej. 2; Junio 2024 Datos Ej. 4 ($h(n)=(\frac13)^{\lvert n+2\rvert}$: no causal, estable con $\sum h=2$, $H(\Omega)=\frac{4e^{j2\Omega}}{5-3\cos\Omega}$; entrada periódica; salida en tiempo y en frecuencia).

### Tema 10 — TF en VD, DFT, FFT
- **Cae**: Mayo 2024 Datos Ej. 3, Junio 2024 Ej. 4, Junio 2024 Datos Ej. 4; base de T11 (diseño de $H_d(\Omega)$).
- **Destacar**: $X(\Omega)\in\mathcal P(2\pi)$; síntesis en un periodo; $a^{\lvert n\rvert}$; $a^nu(n)\leftrightarrow\frac1{1-ae^{-j\Omega}}$; desplazamiento $x(n-n_0)\leftrightarrow e^{-j\Omega n_0}X$; filtros ideales y sus sinc discretas.
- **Clave de examen**:
  - **Doble vía con exponenciales desplazadas** (Mayo 2024 Datos Ej. 3): $h(n)=3^{2-n}u(n)$, $x(n)=2^{-n}u(n+2)$; en tiempo cuidar los límites de la suma ($n\ge-2$); en frecuencia, fracciones simples en $e^{-j\Omega}$.
  - **Bloques con filtros dibujados** (Junio 2024 Ej. 4): obtener $H_4(\Omega)=1-\rect(\frac{\Omega}{\pi})$ en $[-\pi,\pi]$ (paso alto de corte $\pi/2$) desde $h_4(n)=\delta(n)-\frac12\sinc(\frac\pi2n)$, y combinar ramas en serie/paralelo leyendo las gráficas; $h_{eq}(n)$ por TF inversa.
  - **Cuándo no existe TF-VD**: $2^nu(n)$ ⇒ hace falta Z (puente al Anexo 2).
- **Ejercicios `[Examen]`**: Mayo 2024 Datos Ej. 3; Junio 2024 Ej. 4; Junio 2024 Datos Ej. 4b.

### Tema 11 — Muestreo y procesado discreto de señales continuas (**el más preguntado**)
- **Cae**: Enero 2023 Ej. 1, Mayo 2023 Datos E2, Junio 2023 Ej. 1, Enero 2024 C3, Mayo 2024 Ej. 3, Junio 2024 Ej. 1–2, Junio 2024 Datos Ej. 1 (4 p), Mayo 2025 Ej. 1, Mayo 2025 Datos T3.
- **Destacar**: la cadena de §4 Tipo 1 con sus seis ecuaciones; $\Omega=X_s\xi$; Nyquist $\xi_s>2\xi_M$; reconstructor ideal $X_s\rect(\frac{X_s}{2\pi}\xi)$; muestreo con tren arbitrario $F_s=\sum c(m)F(\xi-m\xi_0)$.
- **Clave de examen** (una nota para cada una):
  - Nyquist **no basta** si $H_d$ corta antes de $\pi$: con $H_d=\rect(\Omega/\pi)$ (corte $\pi/2$) hace falta $\xi_M<\frac{\pi}{2X_s}$ para $g=f$.
  - **Aliasing de sinusoides**: barrer $\xi_0\in[0,2\pi/X_s]$; si $\xi_0>\pi/X_s$ aparece en $\xi_s-\xi_0$ y el **seno cambia de signo** ($\sin((\xi_0-\xi_s)x)=-\sin((\xi_s-\xi_0)x)$); el coseno no.
  - Con solape ($X_s=\pi$, $\xi_M=3>1$, Mayo 2023 Datos) **no existe** $g=f$ salvo que $f$ ya sea de banda $<1$; $\sin(\frac34x)$ sí se recupera.
  - Derivador discreto: $H_d(\Omega)=j\frac{\Omega}{X_s}$ en $\lvert\Omega\rvert<\pi$ (Junio 2023 con $X_s=\pi/\xi_M$).
  - **Onda cuadrada bipolar** $p_0=2\rect_{0,\Delta}-1$: $c(0)=\frac{2\Delta}{X_0}-1$, $c(m)=\frac{2\Delta}{X_0}\sinc(m\pi\frac{\Delta}{X_0})$.
    - $\Delta=\frac{2X_0}3$: $c(0)=\frac13$, $c(3k)=0$; réplicas en $m\xi_0$ con $m\not\equiv0\pmod 3$ ⇒ sin solape $\xi_0\ge2\xi_M$ ($X_0\le\pi/\xi_M$); recuperar con paso bajo de ganancia $1/c(0)=3$.
    - $\Delta=\frac{X_0}2$: **$c(0)=0$** y $c(2k)=0$ ⇒ **no hay réplica en banda base**; un paso bajo da $0$. Réplicas en $\pm\xi_0,\pm3\xi_0,\dots$ separadas $2\xi_0$ ⇒ sin solape $\xi_0\ge\xi_M$ ($X_0\le2\pi/\xi_M$). Recuperar **demodulando**: multiplicar por $\cos(\xi_0x)$ y paso bajo de ganancia $1/c(1)=\pi/2$ (o pasabanda en $\xi_0$ y desplazamiento).
  - **Tren de deltas alternantes** $p(x)=\sum_n(-1)^n\delta(x-nX_s)$ (Enero 2024 C3): periodo $2X_s$, solo armónicos impares ⇒ réplicas en $\pm\frac{\xi_s}2,\pm\frac{3\xi_s}2,\dots$, ninguna en $0$; se combina con el pasabanda $h(x)=2\sinc(\pi x)\cos(\frac{2\pi}{X_s}x)$.
  - **Reconstructor producto de sincs** (Enero 2023): $H=\frac1{2\pi}H_1*H_2$ es un **trapecio** con meseta $\lvert\xi\rvert\le\lvert W_2-W_1\rvert$ y soporte $\lvert\xi\rvert\le W_1+W_2$. Condiciones: $\xi_M\le\lvert W_2-W_1\rvert$ **y** $\xi_s-\xi_M\ge W_1+W_2$. Con los datos del enunciado ($W_1=\pi$, $W_2=6\pi$, $\xi_M=6\pi$) la meseta es $5\pi<6\pi$: señalarlo en una nota (la banda de la señal pisa la rampa; si se toma $\xi_M\le5\pi$, $\xi_s\ge\xi_M+7\pi$ y $A=1$).
  - **Pasabanda tras el conversor** (Mayo 2025 Datos T3): $h(x)=\frac{2X_s}{\pi}\sinc(x)\cos(3x)\Rightarrow H(\xi)=X_s$ en $2<\lvert\xi\rvert<4$; buscar qué réplica cae en esa banda para cada $X_s$ ($\pi/2$, $\pi/5$) y para qué $X_s$ la salida reproduce $f$.
- **Ejercicios `[Examen]`**: todos los listados en «Cae». Cada uno con gráficas emparejadas tiempo/frecuencia de $F,F_s,X,Y,G_s,G$.

### Anexo 1 — Transformada de Laplace bilateral
- **Cae**: Enero 2023 Ej. 2, Junio 2023 Ej. 2, Enero 2024 C2, Mayo 2024 Ej. 2, Junio 2024 Datos Ej. 3, Mayo 2025 Ej. 2 (≈1 por examen).
- **Destacar**: ROC = bandas verticales sin polos; $r$ polos distintos en parte real ⇒ $r+1$ ROC posibles; regla de signos al invertir; estable $\iff\Re s=0\subset$ ROC; causal $\iff$ ROC a la derecha del polo más a la derecha (con $H$ racional).
- **Clave de examen**:
  - **Grado**: si $\deg P\ge\deg Q$, dividir primero ⇒ aparecen $\delta,\delta',\dots$ en $h$. Ej.: Junio 2024 Datos, $g'+3g=f'+2f$ ⇒ $H=\frac{s+2}{s+3}=1-\frac1{s+3}$, $h=\delta(x)-e^{-3x}u(x)$; estable e invertible con inverso $\frac{s+3}{s+2}$ causal y estable.
  - **Polos a ambos lados del eje** ⇒ **no puede ser causal y estable a la vez** (Enero 2024: $H=\frac{s-1/2}{(s+4)(s-1)}$, polos $-4$ y $1$; las tres $h$: causal $\Re s>1$, estable $-4<\Re s<1$, ni una cosa ni otra $\Re s<-4$).
  - **Inverso**: los ceros de $H$ son los polos de $H^{-1}$; la ROC del inverso se elige según lo pedido. Enero 2023: $h=\delta+\frac72\delta'+\frac32\delta''$ ⇒ $H=\frac{(3s+1)(s+2)}2$, ceros $-2$ y $-\frac13$; inverso bilateral $-2<\Re s<-\frac13$, **no estable** (el eje no está en la ROC). *(La tabla de `guias_temas/examenes.md` decía $-\frac43<\Re s<-1$; corregido.)*
  - Mayo 2025: $H=\frac{s-1}{s^2-s-4}$, polos $\frac{1\pm\sqrt{17}}2$ (uno a cada lado del eje) ⇒ estable solo la ROC bilateral; inverso $s-\frac4{s-1}$ (impropio: $\delta'$) y estable solo con ROC $\Re s<1$.
  - **Bloques**: reducir lazos con $\frac{H_{\text{directa}}}{1\mp H_{\text{lazo}}}$ cuidando el signo del sumador; obtener la EDO equivalente (Junio 2023: subsistemas dados por EDO de primer orden, $H_1=\frac4{s+2}$, $H_2=\frac{10}{s+5}$). Realizar $H(s)$ con integradores, sumadores y multiplicadores (Mayo 2025 2d).
  - Salida por dos vías (Enero 2023 2c: respuesta al escalón $=u(x)+\frac72\delta(x)+\frac32\delta'(x)$; Junio 2024 Datos 3c con $f=\rect(\frac{x-1}2)+\rect(x+2)$).
- **Ejercicios `[Examen]`**: los seis listados en «Cae».

### Anexo 2 — Transformada Z bilateral
- **Cae**: Julio 2022 Ej. 1, Mayo 2023 Datos E3, Mayo 2025 Datos Práct. 2 (+ Mayo 2024 Datos y Junio 2024 Datos como alternativa a TF-VD).
- **Destacar**: ROC = anillos; causal $\iff\lvert z\rvert>r_{\max}$ (incluido $\infty$); estable $\iff\lvert z\rvert=1\subset$ ROC; $Y=HX$ **solo en** ROC$_H\cap$ROC$_X\neq\emptyset$; fracciones simples de $\frac{Y(z)}{z}$.
- **Clave de examen**:
  - **Compatibilidad de ROC** (Mayo 2025 Datos, sistema **no causal**): $y(n)+2y(n-1)-3y(n-2)=x(n)+2x(n-1)$ ⇒ $H(z)=\frac{z(z+2)}{(z-1)(z+3)}$, $\frac{H}{z}=\frac{3/4}{z-1}+\frac{1/4}{z+3}$. No causal ⇒ ROC $\lvert z\rvert<1$ o $1<\lvert z\rvert<3$. Con $x(n)=2^nu(n)$ (ROC $\lvert z\rvert>2$, **sin TF-VD**) solo vale $1<\lvert z\rvert<3$ ⇒ ROC$_Y=\{2<\lvert z\rvert<3\}$: polos $1,2$ a derechas y $-3$ a izquierdas. Comprobar con la convolución en tiempo.
  - **Entrada anticausal** (Mayo 2023 Datos): $H=\frac{1+3z^{-1}}{1-2z^{-1}}$, $x(n)=3^nu(-n+1)$ (ROC $\lvert z\rvert<3$). **Ambas** ROC de $H$ son compatibles: causal ⇒ $2<\lvert z\rvert<3$; anticausal ⇒ $\lvert z\rvert<2$. Dar las dos salidas o justificar cuál se toma.
  - Julio 2022: $h(n)=(\frac12)^nu(n)+\frac12(\frac14)^nu(n)$ ⇒ $H=\frac{\frac32-\frac12z^{-1}}{1-\frac34z^{-1}+\frac18z^{-2}}$ ⇒ $y(n)-\frac34y(n-1)+\frac18y(n-2)=\frac32x(n)-\frac12x(n-1)$; estabilidad **por dos vías** ($\sum\lvert h\rvert<\infty$ y $\lvert z\rvert=1\subset$ ROC); otras $h$ de la misma ecuación con ROC $\frac14<\lvert z\rvert<\frac12$ y $\lvert z\rvert<\frac14$; salida a $2\delta(n)+\delta(n-1)$ en tiempo y en $z$.
- **Ejercicios `[Examen]`**: los tres listados en «Cae».

### Apéndice C — Exámenes resueltos
- Una sección por convocatoria, todos los apartados; cada solución remite al tema donde está la teoría (`\ref`). Lo que ya esté resuelto como `[Examen]` en un tema se **referencia**, no se duplica.
- Los enunciados incompletos (Julio 2023 Datos Ej. 3, Junio 2024 Ej. 1–2) se indican como «no conservado» sin inventar datos.

---

## 4. Los 7 ejercicios tipo y su receta

### Tipo 1 — Cadena C/D → $H_d(\Omega)$ → D/C (T11 + T7, T10)
*Mayo 2023 Datos, Junio 2023, Junio 2024 Datos, Mayo 2025 Datos.*
$$f\xrightarrow{\times\delta_s}f_s\xrightarrow{x\to n}x(n)\xrightarrow{H_d}y(n)\xrightarrow{n\to x}g_s\xrightarrow{H_r}g,\qquad H_r(\xi)=X_s\rect\!\Big(\frac{X_s}{2\pi}\xi\Big).$$
1. $F_s(\xi)=\frac1{X_s}\sum_kF(\xi-k\xi_s)$, $\xi_s=\frac{2\pi}{X_s}$.
2. $X(\Omega)=F_s(\Omega/X_s)$ ($\xi=\pm\pi/X_s\leftrightarrow\Omega=\pm\pi$).
3. $Y(\Omega)=H_d(\Omega)X(\Omega)$.
4. $G_s(\xi)=Y(X_s\xi)$.
5. $G(\xi)=H_r(\xi)G_s(\xi)$.
6. Sin aliasing: $H_{eq}(\xi)=H_d(X_s\xi)$ en $\lvert\xi\rvert<\pi/X_s$, $0$ fuera.
Después: condición para $g=f$ (Nyquist **y** banda de paso de $H_d$) y barrido de sinusoides.

### Tipo 2 — Muestreo con tren periódico no ideal o reconstructor no ideal (T11 + T6, T7)
*Enero 2023, Enero 2024, Mayo 2024, Mayo 2025, Mayo 2025 Datos.*
1. DSF del tren: $p_0=\sum c(m)e^{jm\xi_0x}$ (usar $2\rect_{0,\Delta}-1$, deltas alternantes, etc., sin integrales largas).
2. $P_0(\xi)=2\pi\sum c(m)\delta(\xi-m\xi_0)$ y $F_s=\sum c(m)F(\xi-m\xi_0)$. Dibujar.
3. Mirar qué $c(m)$ se anulan (¡$c(0)$!) y dónde están las réplicas más próximas.
4. Condición de no solape ⇒ $X_0$ (o $X_s$) máximo.
5. Esquema de recuperación: paso bajo de ganancia $1/c(0)$ o demodulación si $c(0)=0$; si el reconstructor es un trapecio/pasabanda, comprobar meseta y rampas.

### Tipo 3 — SLIT en Laplace: EDO o bloques → $H(s)$ → ROC → propiedades → inverso (A1 + T3)
*Enero 2023, Junio 2023, Enero 2024, Mayo 2024, Junio 2024 Datos, Mayo 2025.*
1. $H(s)$ (transformar la EDO con derivada ↔ $s$, o reducir el diagrama). Diagrama de polos y ceros.
2. Si $\deg P\ge\deg Q$, división ⇒ términos $\delta^{(k)}$.
3. Ordenar polos por parte real ⇒ $r+1$ ROC; para cada una: derecha/izquierda/bilateral, causal, estable.
4. Fracciones simples + regla de signos.
5. Inverso: ceros ↔ polos; elegir ROC.
6. Salida por dos vías; EDO equivalente; realización con integradores.

### Tipo 4 — SLIT en Z con entradas no acotadas o anticausales (A2 + T8, T10)
*Julio 2022, Mayo 2023 Datos, Mayo 2025 Datos.*
1. $H(z)$ de la ecuación en diferencias; polos; ROC posibles según lo que diga el enunciado (causal / no causal / estable).
2. ROC$_X$ de la entrada; **intersección no vacía** ⇒ elegir ROC$_H$.
3. $\frac{Y(z)}z$ en fracciones simples; invertir cada polo según el lado del anillo.
4. Comprobar en el dominio real con la suma de convolución (límites de suma cuidados).

### Tipo 5 — Operador lineal variante dado en forma integral o espectral (T3 + T7)
*Mayo 2023 Datos, Mayo 2024 Datos.*
1. Núcleo: $h(x;x_0)=\mathcal F[\delta(\cdot-x_0)](x)$ (o escribir $g=\int f(x')K(x,x')dx'$).
2. Invarianza: ¿depende solo de $x-x_0$? Si no, contraejemplo.
3. Memoria ($h=c(x)\delta(x-x_0)$?), causalidad ($h=0$ para $x<x_0$?), BIBO ($\sup_x\int\lvert h(x;x_0)\rvert dx_0<\infty$?) con contraejemplo explícito si falla.
4. Aplicar a la entrada pedida (pulso coseno, periódica a tramos).

### Tipo 6 — Señal a tramos (periódica o no) + filtrado (T5, T6, T7, T9)
*Julio 2023 Datos, Mayo 2024, Junio 2024, Mayo 2024 Datos, Mayo 2025 Datos.*
1. $f'$ y $f''$ generalizadas: saltos $\Delta_k$ → $\Delta_k\delta$, cambios de pendiente → $(m^+-m^-)\delta$.
2. TF: $F=\TF[f'']/(j\xi)^2$ y $F(0)=\int f$; DSF: $a(m)=c_{f''}(m)/(jm\xi_0)^2$ para $m\ne0$, **$a(0)$ por área**.
3. Filtrado: primero los ceros de $H(m\xi_0)$; luego $g_0=\sum a(m)H(m\xi_0)e^{jm\xi_0x}$; invertibilidad.

### Tipo 7 — Productos, cuadradores e interferometría (T7)
*Julio 2022, Mayo 2025.*
1. $\TF[fg]=\frac1{2\pi}F*G$; $\TF[\lvert f\rvert^2]=\frac1{2\pi}F(\xi)*F^*(-\xi)$.
2. Soportes por suma de intervalos; dibujar cada término.
3. Condición de guarda entre bandas ⇒ desigualdad sobre $\xi_0$ o $\xi_1,\xi_2$; filtro de recuperación.

---

## 5. Erratas y ambigüedades de los enunciados (avisar en nota si el estudiante puede confundirse)

| Examen | Problema | Qué hacer |
|---|---|---|
| Enero 2023 Ej. 3 | Define armónica impar con «$a(m)=0$ ∀ $m$ par **excepto $m=0$**» | La equivalencia con $f_0(x)=-f_0(x+\frac{X_0}2)$ exige también $a(0)=0$; con $a(0)\ne0$ se aplica a $f_0-a(0)$. |
| Enero 2023 Ej. 1 | Con $W_1=\pi$, $W_2=6\pi$ la meseta del trapecio es $5\pi<\xi_M=6\pi$ | Señalar que $g=f$ exacta requiere $\xi_M\le5\pi$; dar el resultado general y el particular. |
| Mayo 2025 Ej. 3d | «Máximo $\xi_0$» | Es un **mínimo**: $\xi_0\ge3\xi_M$. |
| Mayo 2025 Ej. 1b | «Máximo $\Delta$» | Se refiere al $X_0$ máximo (con $\Delta$ fijado como fracción de $X_0$). |
| Mayo 2024 Ej. 3 | Segundo caso escrito «$\Delta=2/X_0$» | Es $\Delta=X_0/2$ (coincide con Mayo 2025). |
| Mayo 2023 Datos E3 | No dice si el sistema es causal | Ambas ROC son compatibles con la entrada; dar las dos o justificar la elección. |
| `guias_temas/examenes.md` fila 7 | ROC del inverso $-\frac43<\Re s<-1$ | Correcta: $-2<\Re s<-\frac13$ (ceros de $3s^2+7s+2$). |

---

## 6. Lista de comprobación al cerrar cada tema

- [ ] Todas las fórmulas de la línea «Destacar» del tema van en `\destacar{}`.
- [ ] Cada trampa de «Clave de examen» tiene su `\begin{nota}[Clave de examen: …]`.
- [ ] Las demostraciones marcadas «desde primeros principios» no se apoyan en ninguna tabla.
- [ ] Todos los ejercicios `[Examen]` del tema están, con `\fuente{Examen …}`, resueltos paso a paso y, cuando el enunciado lo pide, por las dos vías.
- [ ] Hay gráficas donde el examen pide «represente/esboce».
- [ ] Los resultados citados aquí tienen test en `scripts/verificacion/temaNN.py`.
