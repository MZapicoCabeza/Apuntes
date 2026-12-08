# Referencia para /mapear-temario

## Libros (claves de `scripts/mapear_indices.py`)
| Clave | Libro | Páginas | Texto | Notas |
|---|---|---|---|---|
| `oppenheim` | Oppenheim, Willsky y Nawab, *Signals & Systems* 2.ª ed. (inglés) | 985 | sí | Las hojas del profesor usan su numeración de problemas. Problemas al final de cada capítulo (Basic / Basic with answers / Advanced / Extension). |
| `gago` | Gago-Ribas, *Señales y sistemas escalares unidimensionales de variable real* (Vol. ST-I) | 424 | sí | Notación oficial del curso. Temas 2, 3, 4 (Cap. 5.1–5.3), 5, 6 (Cap. 8) y 7 (Cap. 9). |
| `soliman` | Soliman y Srinath, *Señales y sistemas continuos y discretos* (esp.) | 595 | **escaneado** | OCR en español automático y lento: vuelca rangos cortos. Las fórmulas del OCR no son fiables: compruébalas en el PDF. |
| `soliman_sol` | Manual de soluciones de Soliman y Srinath (inglés) | 244 | **escaneado** | OCR en inglés. Úsalo solo para contrastar resultados, nunca para copiar soluciones. |
| `hsu` | Hsu, *Señales y sistemas* (Schaum) 2.ª ed. (esp.) | 361 | sí | Cada capítulo tiene «Problemas resueltos» y «Problemas complementarios» con respuestas. |

Correspondencia por capítulos ya fijada en las guías (`guias_temas/*.md` §8):
- T1: Gago 1; Opp. 1.0; Hsu/Soliman intro y apéndice de complejos.
- T2: Gago 2; Opp. 1.1–1.2.
- T3: Gago 3 (incluida la correlación); Opp. 1.5–1.6 y 2.1–2.3 (solo la operación de convolución); problemas 1.37, 1.45, 2.66.
- T4: Gago 5.1–5.3 (excluye 5.4); Opp. 1.3.1.
- T5: capítulo de distribuciones de Gago; Opp. 1.4.2, 2.2, 2.3 y 2.5.
- T6: Gago 8; Opp. 3.0–3.5 y 3.8 (parte continua).
- T7: Gago 9; Opp. 4.0–4.7 (+ la parte continua del cap. 6 si apoya filtros).
- T8: Opp. 1.3.2–1.3.3, 1.4.1, 2.1, 2.3 y 2.4.2.
- T9: Opp. 3.6–3.8 (parte discreta).
- T10: Opp. 5.0–5.8 + DFT y FFT de Hsu y Soliman.
- T11: Opp. 7.0–7.4 (+ 7.5 para los problemas 7.15–7.18).
- A1: Opp. 9.0–9.8 (excluye 9.9, unilateral).
- A2: Opp. 10.0–10.8 (excluye 10.9, unilateral).

## Reglas de frontera (de `guias_temas/README.md` §3)
1. Complejos, Euler, De Moivre → **T1**.
2. Espacios vectoriales, Hilbert, $L^2$, normas, energía y potencia, periodicidad, simetrías, transformaciones $f(ax+b)$ → **T2** (lo específico de VD se consolida en **T8**).
3. Propiedades de sistemas, interconexiones, operador convolución y correlación → **T3**.
4. Sinusoides, fasores y exponenciales en VC → **T4** (excluir ondas 2D).
5. $\delta,\delta',\delta''$, $u$, sgn como distribuciones + caracterización de SLI por $h(x)$, $h(n)$ → **T5**.
6. Series de Fourier VC, Gibbs, Dirichlet, Parseval, suma de Poisson, SLI con entradas periódicas → **T6**.
7. TF en VC, TF de distribuciones y periódicas, $H(\xi)$, filtros ideales, Hilbert, DEE, ancho de banda → **T7**.
8. Señales discretas básicas, diezmado y relleno con ceros, suma de convolución, SLI discretos, ecuaciones en diferencias en el tiempo → **T8**.
9. DSF VD, convolución periódica, SLI discretos con entradas periódicas → **T9**.
10. DTFT, ecuaciones en diferencias por fracciones en $e^{-j\Omega}$, DFT, zero padding, FFT → **T10**.
11. Muestreo, Nyquist, aliasing, reconstrucción, DTFT↔TF, procesado discreto de señales continuas → **T11** (excluir cuantificación y hardware ADC/DAC).
12. Laplace bilateral, plano $s$, ROC, fracciones simples, $H(s)$, diagramas $1/s$ → **A1**.
13. Transformada Z bilateral, ROC en $z$, inversa, $H(z)$, diagramas $z^{-1}$ → **A2**.

## Exclusiones globales (fuera de programa)
Laplace y Z unilaterales con condiciones iniciales; inversa por Bromwich o residuos; circuitos RLC avanzados; Routh-Hurwitz, lugar de las raíces, márgenes; filtros analógicos clásicos (Butterworth, Chebyshev); modulación AM/FM y comunicaciones (Opp. 8); sistemas realimentados (Opp. 11); variables de estado; señales aleatorias; cuantificación y ADC/DAC; ondas 2D (Gago 5.4).
