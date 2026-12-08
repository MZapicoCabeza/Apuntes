# AGENTS.md — Asignatura: Seguridad Informática (`Seguridad/` · SLGD)

Libro universitario completo de teoría, esquemas de arquitectura, bancos de preguntas tipo test, problemas cuantitativos y resolución de casos reales en LaTeX (licencia **CC BY-SA 4.0**) para la parte de **Seguridad Informática** de la asignatura *SLGD* (Departamento de Informática, Campus de Gijón, Universidad de Oviedo).

> **Rutas de ejecución:** Compila LaTeX desde dentro de `Seguridad/` y ejecuta todos los scripts de Python con el entorno compartido de la raíz (`../.venv/bin/python`).

---

## 1. Perfil Pedagógico y Módulos Activos (`teorico` + `test` + `casos` + `stem`)

Esta asignatura combina **gestión normativa/organizativa**, **algoritmos criptográficos matemáticos** y **arquitectura de protocolos y sistemas**. Por ello integra los cuatro módulos de la plataforma:

1. **`teorico`:** Desarrollo completo y profundo de cada subtema (transformando las diapositivas telegráficas en prosa académica rigurosa, con mapas conceptuales `TikZ`, diagramas de secuencia de protocolos —TLS, Kerberos, SAML, OAuth 2.0, 802.1X—, tablas comparativas y cuadros `\begin{sintesis}`) + preguntas de desarrollo (`preguntadesarrollo` + `\guionrespuesta`).
2. **`test`:** Alertas `\begin{trampatest}` integradas en la teoría sobre matices clásicos (p. ej. Política vs. Norma vs. Directriz vs. Procedimiento; Riesgo Inherente vs. Actual vs. Residual; ECB vs. CBC/CFB/OFB; Cifrado vs. Firma en RSA; RSASSA-PKCS1 vs. PSS; SAML vs. OpenID vs. OAuth; IDS vs. IPS vs. SIEM) y un **banco exhaustivo de preguntas tipo test** al final de cada capítulo con refutación detallada de los 3 distractores.
3. **`casos`:** Fichas operativas `\begin{herramienta}` durante la teoría y **casos reales de ingeniería/consultoría de seguridad** (`casoreal` + `resolucioncaso`) donde el alumno debe diagnosticar un escenario empresarial/institucional real, elegir las herramientas del tema (`\herramientasaplicadas`) y emitir un `\dictamencaso`.
4. **`stem` (Verificación Python obligatoria en cálculos):** Todos los problemas numéricos y ejemplos algorítmicos deben verificarse mediante scripts en `Seguridad/scripts/verificacion/` (cálculo de Impacto y Riesgo anualizado con controles `RF`/`RI` tipo MAGERIT, rondas hexadecimales y operaciones en $\mathrm{GF}(2^8)$ de AES, generación/cifrado/firma modular en RSA y DSA, tasas FAR/FRR/CER en biometría y entropía/tiempos de ataque a contraseñas).

---

## 2. Convenciones y Fórmulas Oficiales del Curso (Obligatorias)

| Ámbito | Convención exacta de los apuntes (SLGD) | Atención / Evitar |
|---|---|---|
| **Tríada CIA** | **C** (*Confidencialidad*), **I** (*Integridad*), **A** (*Disponibilidad* / *Availability*). En tablas cuantitativas se conserva la sigla **C, I, A**. | No mezclar `D` y `A` sin aclararlo: en las tablas de riesgo del curso la columna es **A**. |
| **Jerarquía documental (ISO 27003)** | **Política** (qué está permitido/prohibido, alto nivel, obligatoria) $\to$ **Norma/Estándar** (reglas concretas cuantificables y obligatorias) $\to$ **Directriz/Guía** (*Guideline*, recomendaciones opcionales) $\to$ **Procedimiento** (pasos operativos detallados del «cómo»). | No usar «norma» y «directriz» como sinónimos (la primera es obligatoria, la segunda orientativa). |
| **Tipos de Riesgo** | **Inherente** (sin controles existentes), **Actual** (con los controles actuales implantados), **Residual** (tras aplicar además las nuevas salvaguardas planificadas). | No confundir Riesgo Actual con Riesgo Residual. |
| **Fórmulas de Análisis de Riesgos (`Tema1-Problema.pdf` y `Tema1-4.pdf`)** | Para cada dimensión $d \in \{C, I, A\}$, con Valor $V_d$, Degradación $D_d \in [0,1]$, Frecuencia anual $F$, eficacia de reducción de impacto $\mathrm{RI}_d \in [0,1]$ y eficacia de reducción de frecuencia $\mathrm{RF} \in [0,1]$:<br>$\text{Impacto}_d = V_d \cdot D_d \cdot (1 - \mathrm{RI}_d)$<br>$F_{\text{efectiva}} = F \cdot (1 - \mathrm{RF})$<br>$\text{Riesgo}_d = \text{Impacto}_d \cdot F \cdot (1 - \mathrm{RF})$<br>Agregación multi-amenaza sobre un activo: especificar siempre si se aplica **Opción 1 (suma por dimensión)** u **Opción 2 (máximo por dimensión)**. | Si hay varios controles, seguir estrictamente cómo el enunciado combina `RF` y `RI` y verificar siempre con Python. |
| **Criptografía Simétrica y AES** | Distinguir cifrado de **flujo** vs. **bloque**; modos **ECB, CBC, CFB, OFB**. En **AES**: matriz de estado $4\times 4$ bytes rellenada **por columnas**, ronda inicial (`AddRoundKey`), rondas intermedias (`ByteSub` $\to$ `ShiftRow` $\to$ `MixColumns` $\to$ `AddRoundKey`), ronda final (sin `MixColumns`) y expansión de clave (`RotWord`, `SubWord`, `Rcon`). | Cuidar el orden columna-mayor de la matriz de estado AES. |
| **RSA y Firma Digital** | Módulo $n = p\cdot q$, $\varphi(n)=(p-1)(q-1)$ (o $\operatorname{mcm}(p-1,q-1)$ según diapositiva), $e\cdot d \equiv 1 \pmod{\varphi(n)}$. Destacar la vulnerabilidad del RSA «de libro» determinista y los esquemas de relleno **OAEP** (cifrado) y **RSASSA-PKCS1-v1_5 / RSASSA-PSS** (firma con `MGF1` y *salt*), además del estándar **DSS / DSA** $(r, s)$. | Aclarar siempre por qué «cifrar localmente con RSA archivos grandes» es ineficiente/inútil y se usa **cifrado híbrido** (intercambio de clave de sesión simétrica). |
| **Protocolos, Identidad y Auditoría** | Diagramas de mensajes en `TikZ` para **SSL/TLS (1.2 y 1.3)**, **IEEE 802.11i (RSN) + 802.1X (EAP / puertos controlado y no controlado)**, **Kerberos (AS, TGS, tickets)**, **SAML 2.0**, **OpenID** y **OAuth 2.0 (RFC 6749)**, arquitectura **ENS (RD 311/2022) / SIEM / IDS-IPS** y marco de auditoría **ITU-T X.816 (ISO/IEC 10181-7)** con registros **Windows Event Log**, **Linux Audit** y **syslog** (Facility + Severity). | Distinguir nítidamente **Autenticación** (Kerberos, OpenID, SAML SSO) de **Autorización delegada** (OAuth 2.0). |

---

## 3. Estructura Capitular Recomendada
Dado el volumen y cohesión de los 16 PDFs (301 diapositivas densas), cada unidad o bloque debe cerrarse con:
1. **Teoría completa + Esquemas TikZ + Herramientas operativas (`\begin{herramienta}`) + Alertas `\begin{trampatest}`.**
2. **Síntesis y tablas comparativas de repaso rápido (`\begin{sintesis}`).**
3. **Problemas cuantitativos / técnicos resueltos (`\begin{ejercicio}` + `\begin{solucion}`)** cuando el tema tenga parte algorítmica o numérica (verificados en Python).
4. **Banco intensivo de preguntas tipo test (`\begin{preguntatest}` + `\begin{soluciontest}`)** con análisis de todos los distractores.
5. **Preguntas clave de desarrollo (`\begin{preguntadesarrollo}` + `\guionrespuesta` + `\begin{respuestadesarrollo}`)** para fijar redacción de examen.
6. **Casos prácticos reales (`\begin{casoreal}` + `\begin{resolucioncaso}`)** aplicando la caja de herramientas teóricas a organizaciones reales.

---

## 4. Compilación Dual (desde `Seguridad/`)
* **Libro Maestro Completo (con soluciones, análisis de distractores y dictámenes de casos):**
  `latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=Seguridad_con_soluciones -usepretex="\newif\ifsoluciones\solucionestrue" main.tex`
* **Cuaderno de Simulacro y Autoevaluación (enunciados limpios sin soluciones):**
  `latexmk -pdf -interaction=nonstopmode -outdir=build -jobname=Seguridad_autoevaluacion -usepretex="\newif\ifsoluciones\solucionesfalse" main.tex`
