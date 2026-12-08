# Checklist de salida de un tema

## Contenido
- [ ] Las secciones siguen el orden de `guias_temas/temaNN.md` §3 (diapositivas).
- [ ] Todos los hitos de §6 tienen su sección o ejemplo.
- [ ] Ningún contenido marcado como excluido en §8.
- [ ] Las diapositivas ausentes están cubiertas (T3 correlación, T7 DEE y ancho de banda).
- [ ] Cada teorema o propiedad del tema tiene su demostración completa.
- [ ] Están corregidas **todas** las erratas de §5, con `nota` en las que confunden.
- [ ] Hay «Resumen de fórmulas» y «Errores frecuentes».

## Notación (búsquedas rápidas en `src/temaNN.tex`)
- [ ] No hay `[n]` en señales discretas: `grep -n '\[n\]' src/temaNN.tex`.
- [ ] No hay `\omega` en VC ni en VD (salvo citas explícitas a otra notación): `grep -n 'omega' ...`.
- [ ] No aparece `e^{j\omega}` como argumento de $X$.
- [ ] La sinc es la no normalizada (no hay `\sin(\pi`… `/(\pi`).
- [ ] La TF lleva $1/2\pi$ solo en la síntesis; la DSF VD lleva $1/N_0$ en el análisis.
- [ ] El imaginario es $j$ (no hay `i` como unidad imaginaria).

## Ejercicios
- [ ] Están todos los ejercicios de la hoja del profesor (cuenta frente a §7).
- [ ] Cada `ejercicio` tiene dificultad y `\fuente`, y va seguido de su `solucion`.
- [ ] Enunciados reformulados (ninguno copiado literalmente).
- [ ] Todos los resultados calculables tienen test en `scripts/verificacion/temaNN.py` y pasan.

## Propiedad intelectual y figuras
- [ ] Ningún párrafo copiado (el subagente `revisor-tema` no detecta n-gramas largos coincidentes).
- [ ] Todas las figuras son TikZ/pgfplots o salen de un script en `src/figuras/`.

## Compilación
- [ ] `SyS_con_soluciones` compila con 0 errores y 0 referencias indefinidas.
- [ ] No hay `Overfull \hbox` de más de 10pt en el tema.
- [ ] PLAN §0 está actualizado.
