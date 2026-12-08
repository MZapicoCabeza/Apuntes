---
name: verificar-ejercicios
description: Verifica con Python (SymPy, SciPy y NumPy) cada resultado calculado de un tema (integrales, transformadas, coeficientes de Fourier, convoluciones, correlaciones, energías, fracciones simples, ROC) y compila el libro en los dos modos (con y sin soluciones), revisando el .log. Úsala siempre antes de dar un tema por terminado o tras cambiar cualquier solución.
argument-hint: "NN | A1 | A2"
---

# /verificar-ejercicios $ARGUMENTS

## 1. Inventario
Recorre `src/<tema>.tex` y lista cada `ejercicio` y cada `ejemplo` con resultado calculable: `Ej. k → resultado → tipo de comprobación`. Los dibujos, V/F conceptuales y demostraciones puras son «no aplica» (pero si una demostración da una fórmula cerrada, compruébala con un caso particular).

## 2. Tests
Crea o actualiza `scripts/verificacion/<tema>.py` según `plantilla_verificacion.py` (en esta carpeta):
- Una función `test_ejNN_k()` por ejercicio (y `test_exNN_k()` por ejemplo), que llama a `comprobar(...)` o `comprobar_num(...)` de `scripts/sys_helpers.py`.
- Calcula de forma **independiente** de la derivación del `.tex`: transcribe el enunciado y deja que sympy o scipy lo resuelva. No copies el resultado de la solución ni lo reescribas para que pase.
- Estrategia según el caso:
  - **TF / DSF / DTFT / Laplace / Z simbólicas** → `tf_vc`, `dsf_vc`, `dtft`, `dsf_vd`, `laplace_bilateral`, `z_bilateral`. Si sympy no resuelve, haz un contraste numérico (`tf_vc_num`, `scipy.integrate.quad`, sumas truncadas) en 3–5 puntos.
  - **TF inversa / fracciones simples** → comprueba en sentido directo (transforma el resultado propuesto y compáralo con el dato) y usa `fracciones_simples` o `residuos`.
  - **ROC** → evalúa numéricamente la integral o suma en un punto dentro (converge al valor) y comprueba que diverge o crece fuera.
  - **Convoluciones** → simbólica por tramos con `conv_vc`; contraste numérico con `np.convolve` sobre una malla fina (paso ≤ 1e-3, escalado por el paso); en VD, `conv_vd` / `conv_circular`.
  - **Energía, potencia y Parseval** → calcula en los dos dominios.
  - **Ecuaciones en diferencias** → `scipy.signal.lfilter` frente a la forma cerrada en n = 0…20.
  - **Muestreo y aliasing** → frecuencias aparentes con `np.fft` sobre señales muestreadas.
- Convenciones: las de `sys_helpers` (sinc no normalizada, $1/2\pi$ en la síntesis de la TF, $1/N_0$ en el análisis de la DSF VD, DFT = `np.fft.fft`).

## 3. Ejecución
`.venv/bin/python scripts/verificacion/<tema>.py` (devuelve un código ≠ 0 si algo falla).
Si algo falla: decide si el error está en el `.tex` o en el test, releyendo el enunciado. Corrige la derivación en el `.tex` (también los pasos intermedios, no solo el resultado) y repite hasta que todo pase. Nunca debilites un test para que pase.

## 4. Compilación (documento único con soluciones)
```bash
latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=SyS_con_soluciones main.tex
grep -nE '^!|LaTeX Error|Undefined control|undefined|Overfull' build/SyS_con_soluciones.log
```
Criterio: 0 errores y 0 referencias o citas indefinidas; `Overfull` > 10pt corregidos.

## 5. Informe
Tabla `Ejercicio | Resultado | Método | Estado (OK / corregido / no aplica)` + estado de la compilación. Anota en PLAN §0 el número de ejercicios verificados.
