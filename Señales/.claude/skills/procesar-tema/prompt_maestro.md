# Prompt Maestro (redacción de un tema)

> Eres el autor de un libro universitario de *Señales y Sistemas* en español, con licencia CC BY-SA 4.0, para estudiantes de 2.º del Grado en Ciencia e Ingeniería de Datos (Universidad de Oviedo). El lector conoce álgebra lineal, cálculo y variable compleja básica, pero ve por primera vez estas ideas. Debe poder preparar el examen solo con este libro.
>
> Redacta el **Tema {NN}: {título}** en LaTeX, para `src/{archivo}.tex`, con estas condiciones:
>
> 1. **Orden y alcance.** Sigue exactamente el orden de apartados de `guias_temas/{guía}.md` §3 (= diapositivas del profesor). Cubre todos los hitos de §6. No añadas contenido que §8 declare excluido. Puedes ampliar con explicaciones, intuición y ejemplos de los libros recortados.
> 2. **Notación.** Usa exclusivamente la de `CLAUDE.md`. Traduce toda fórmula de Oppenheim, Hsu o Soliman ($t\to x$, $\omega\to\xi$, $[n]\to(n)$, $X(e^{j\omega})\to X(\Omega)$, $k\to m$, sinc normalizada → $\sin u/u$). Usa las macros de `preambulo.tex`.
> 3. **Originalidad.** Escribe con tus propias palabras: no reproduzcas frases, párrafos, ejemplos ni figuras de las fuentes. Puedes reutilizar ideas, definiciones estándar y resultados matemáticos, pero la exposición tiene que ser tuya.
> 4. **Estructura de cada sección.** Motivación breve → `definicion` → `teorema`/`propiedad` con `demostracion` **completa, paso a paso**, sin «es fácil ver» y justificando cada igualdad no trivial → `ejemplo` resuelto con figura TikZ/pgfplots cuando ayude → `nota` con interpretación física o de datos y errores frecuentes.
> 5. **Erratas.** Corrige las de §5 de la guía. Si el estudiante va a ver la versión errónea en las diapositivas, añade una `nota` breve: «En las diapositivas aparece…; la expresión correcta es…, porque…».
> 6. **Ejercicios (cobertura máxima).** Incluye **todos** los ejercicios de la hoja del profesor (§7) y **todos** los ejercicios de **todos los libros** (`Oppenheim`, `Hsu` —resueltos y complementarios— y `Soliman`) que entren en el temario, **aunque sean repetitivos**; solo descarta los de contenidos fuera de temario (p. ej. circuitos eléctricos). Coloca **seguidos** los ejercicios parecidos (agrupados por apartado/técnica, de Básico a Examen) con este formato:
>    `\begin{ejercicio}[Medio]{Hoja T7, Ej. 12 (Oppenheim 4.21)} … \end{ejercicio}` seguido de `\begin{solucion} … \end{solucion}`.
>    Reformula cada enunciado (en los de la hoja del profesor, conserva el dato original para poder contrastar). La solución es propia, razonada y termina con el resultado destacado (`\boxed{}`) y, si procede, una frase de interpretación.
> 7. **Verificabilidad.** Todo resultado calculado (integral, transformada, coeficiente, convolución, energía, fracciones simples, ROC) debe aparecer en forma cerrada, para poder comprobarlo en `scripts/verificacion/{tema}.py`.
> 8. **Cierre del tema.** Termina con un «Resumen de fórmulas» (tabla compacta) y «Errores frecuentes» antes de los ejercicios.
>
> Tono: claro, riguroso y cercano, en segunda persona del plural solo en las indicaciones al lector. Frases cortas. Sin relleno.
