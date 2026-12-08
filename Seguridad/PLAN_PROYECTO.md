# PLAN_PROYECTO — Libro Maestro de Seguridad Informática (`Seguridad/` · SLGD)

> **Licencia:** CC BY-SA 4.0 · **Asignatura:** Seguridad y Legislación en Gestión de Datos (Parte de Seguridad Informática, Universidad de Oviedo) · **Módulos activos:** `teorico`, `test`, `casos`, `stem`.
> **Reglas y convenciones:** Ver `Seguridad/AGENTS.md`. **Mapa de páginas PDF:** `Seguridad/scripts/mapa_fuentes.yaml`.

---

## §0 Estado del Proyecto

| Cap. | Parte / Bloque | Título del Capítulo | Fuentes Base (`apuntes/`) | Estado | Evaluación Planificada (Tests · Problemas/Desarr. · Casos) | Verificación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | Parte I (T1) | Fundamentos de Seguridad, SGSI, Normativa ISO 27000 y Políticas | `Tema1-1`, `Tema1-2`, `Tema1-3` (39 p.) | `cerrado` | 25 Tests · 4 Desarrollo · 3 Casos reales | Auditoría + Dual LaTeX OK (2026-12-08) |
| **02** | Parte I (T1) | Análisis y Gestión de Riesgos de Seguridad | `Tema1-4`, `Tema1-Problema` (26 p.) | `cerrado` | 25 Tests · 6 Problemas cuantitativos + 2 Desarr. · 3 Casos reales | Python 39/39 + Dual LaTeX OK (2026-12-08) |
| **03** | Parte II (T2) | Criptografía Simétrica: Modos de Operación y Estándar AES | `Tema2-1` (34 p.) | `cerrado` | 25 Tests · 5 Problemas AES/Modos + 2 Desarr. · 2 Casos reales | Python 28/28 + Dual LaTeX OK (2026-12-08) |
| **04** | Parte II (T2) | Criptografía Asimétrica y el Algoritmo RSA | `Tema2-2` (22 p.) | `cerrado` | 22 Tests · 5 Problemas RSA/OAEP + 2 Desarr. · 2 Casos reales | Python 31/31 + Dual LaTeX OK (2026-12-08) |
| **05** | Parte II (T2) | Funciones Resumen (Hash) e Integridad: MD y Familia SHA | `Tema2-3` (18 p.) | `cerrado` | 20 Tests · 3 Problemas Hash/Colisiones + 2 Desarr. · 2 Casos reales | Python 13/13 + Dual LaTeX OK (2026-12-08) |
| **06** | Parte II (T2) | Certificados Digitales X.509 y Firma Digital (DSA y RSA-PSS) | `Tema2-4`, `Tema2-5` (43 p.) | `cerrado` | 28 Tests · 5 Problemas DSA/PSS + 3 Desarr. · 3 Casos reales | Python 18/18 + Dual LaTeX OK (2026-12-08) |
| **07** | Parte III (T3) | Protocolos de Seguridad en Red: SSL/TLS y Wi-Fi (802.11i / 802.1X) | `Tema3-1`, `Tema3-2` (40 p.) | `cerrado` | 28 Tests · 4 Desarrollo · 3 Casos reales | Auditoría + Dual LaTeX OK (2026-12-08) |
| **08** | Parte III (T3) | Autenticación de Usuarios: Local, Kerberos y Federación (SAML, OpenID, OAuth 2.0) | `Tema3-3`, `Tema3-4` (41 p.) | `cerrado` | 28 Tests · 3 Problemas Entropía/Biometría + 4 Desarr. · 3 Casos reales | Python 12/12 + Dual LaTeX OK (2026-12-08) |
| **09** | Parte IV (T4) | Monitorización de Seguridad (ENS, SIEM, IDS/IPS) y Auditoría Técnica | `Tema4-1`, `Tema4-2` (38 p.) | `cerrado` | 25 Tests · 4 Desarrollo · 3 Casos reales | Auditoría + Dual LaTeX OK (2026-12-08) |

**Volumen global estimado del libro:** **9 capítulos** estructurados en las **4 Partes oficiales del curso**, cubriendo el 100 % de las 301 diapositivas + **~226 preguntas tipo test con refutación de distractores** + **~27 problemas cuantitativos/algorítmicos verificados con Python** + **~27 preguntas de desarrollo con guion de puntuación máxima** + **~24 casos prácticos reales resueltos con la caja de herramientas de cada tema**.

---

## §1 Desglose Detallado de Partes, Capítulos y Apartados

### Parte I — Gobierno, Políticas y Gestión de Riesgos *(Tema 1 del curso · 65 págs.)*

#### Capítulo 1. Fundamentos de Seguridad, SGSI, Estándares ISO 27000 y Políticas (`src/tema01.tex`)
*Fuentes:* `Tema1-1.pdf` (19 p.), `Tema1-2.pdf` (8 p.), `Tema1-3.pdf` (12 p.).
1. **Seguridad de la Información y la tríada CIA:** Definición operativa e ISO/IEC 27001; Confidencialidad, Integridad y Disponibilidad; taxonomía de amenazas y objetivos de seguridad.
2. **Sistemas de Gestión de la Seguridad de la Información (SGSI):** Servicios proporcionados por un SGSI (autenticación, control de acceso, confidencialidad, integridad, no repudio), técnicas y mecanismos, **principio de defensa en profundidad**, ciclo PDCA de implantación y modelos de niveles de madurez.
3. **Gobierno y Familia de Normas ISO/IEC 27000:** *Information Security Governance* vs. gestión técnica; propósito auditable y certificable de los estándares; estructura de la serie ISO/IEC 27001, 27002, 27003, 27005.
4. **Políticas de Seguridad:** Política frente a mecanismo (*enforcement*); políticas de confidencialidad, integridad y disponibilidad; **jerarquía documental ISO 27003** (Política $\to$ Norma $\to$ Directriz $\to$ Procedimiento); estructura formal, aplicación práctica y viabilidad/utilidad.
* **Caja de herramientas para casos (`mod_casos`):** Matriz de clasificación CIA de incidentes, Arquitectura de Defensa en Profundidad por capas, Plantilla ISO 27003 de diseño de Políticas/Normas/Procedimientos y Modelo de Madurez del SGSI.
* **Casos prácticos propuestos:** (C1.1) Diagnóstico de fallos de gobierno y madurez tras una brecha en un hospital; (C1.2) Redacción y clasificación correcta de Política vs. Norma vs. Directriz vs. Procedimiento para teletrabajo y BYOD en una empresa de datos; (C1.3) Diseño de capas de defensa en profundidad para una plataforma SaaS.

#### Capítulo 2. Análisis y Gestión de Riesgos de Seguridad (`src/tema02.tex`)
*Fuentes:* `Tema1-4.pdf` (24 p.) y `Tema1-Problema.pdf` (2 p.).
1. **Arquitectura del proceso de Análisis y Gestión de Riesgos:** Relación entre Activos, Amenazas, Vulnerabilidades, Impacto, Incidente y Salvaguardas; equilibrio racional coste de medida vs. impacto.
2. **Las 8 Fases detalladas del proceso:** (F1) Objetivos y restricciones; (F2) Inventariado y valoración de activos tangibles e intangibles; (F3) Identificación y frecuencias cualitativas/cuantitativas de amenazas naturales, accidentales e intencionadas; (F4) Seguridad existente; (F5) Vulnerabilidades; (F6) Evaluación del impacto (Alto/Medio/Bajo y cuantitativo); (F7) Cálculo del riesgo (**Inherente, Actual y Residual**) y marcos **ISO 27005, Risk IT, NIST SP 800-30 y MAGERIT / PILAR**; (F8) Selección de medidas (aceptar, reducir, transferir, evitar), reevaluación periódica y externalización (MSS).
3. **Modelado Cuantitativo de Impacto y Riesgo Anualizado (modelo SLGD / MAGERIT):** Fórmulas exactas con reducción de impacto ($\mathrm{RI}$) y reducción de frecuencia ($\mathrm{RF}$), agregación multi-amenaza (suma vs. máximo por dimensión CIA) y **grafos de dependencias entre activos** (Red $\to$ Servidor $\to$ Ficheros $\to$ Servicio).
* **Problemas verificados en Python (`scripts/verificacion/tema02.py`):** Resolución reformulada y ampliada del problema oficial `Tema1-Problema.pdf` + 5 problemas adicionales con múltiples activos, comparación de inversión en salvaguardas preventivas (`RF`) frente a paliativas/respaldo (`RI`), cálculo de riesgo inherente/actual/residual y propagación en grafos de dependencias.
* **Casos prácticos propuestos:** (C2.1) Auditoría cuantitativa y decisión de presupuesto entre controles `RF` y `RI` para un servidor corporativo bajo ataques de exfiltración y ransomware; (C2.2) Análisis de dependencias en cascada de una infraestructura cloud de comercio electrónico; (C2.3) Decisión estratégica de tratamiento del riesgo (mitigar vs. ciberseguro vs. MSSP).

---

### Parte II — Criptografía, Certificados y Firma Digital *(Tema 2 del curso · 117 págs.)*

#### Capítulo 3. Criptografía Simétrica: Modos de Operación y Estándar AES (`src/tema03.tex`)
*Fuentes:* `Tema2-1.pdf` (34 p.).
1. **Fundamentos de Criptología:** Criptografía vs. criptoanálisis; modelo formal de cifrado/descifrado; simétrica ($K_1=K_2$) vs. asimétrica ($K_1\neq K_2$).
2. **Cifradores de Flujo y de Bloque; Modos de Operación:** Generación de *keystream* y XOR; cifrado por bloques y análisis comparativo exhaustivo (paralelismo, propagación de errores, necesidad de IV, vulnerabilidad a patrones) de **ECB, CBC, CFB y OFB**; panorama de algoritmos (DES, 3DES, Blowfish, RC4, AES).
3. **Arquitectura interna de AES (Rijndael):** Matriz de estado $4\times 4$, longitudes de clave (128/192/256 bits y 10/12/14 rondas), expansión de clave (`RotWord`, `SubWord`, `Rcon`), ronda inicial (`AddRoundKey`) y transformaciones paso a paso de ronda intermedia (`ByteSub` con S-Box, `ShiftRows`, `MixColumns` en $\mathrm{GF}(2^8)$ y `AddRoundKey`), más proceso inverso de descifrado.
* **Problemas verificados en Python (`tema03.py`):** Trazas hexadecimales paso a paso de una ronda de AES (`AddRoundKey`, `ByteSub`, `ShiftRows`, `MixColumns` en $\mathrm{GF}(2^8)$), propagación de un bit corrupto en transmisión bajo ECB/CBC/CFB/OFB y cálculo de relleno de bloques.
* **Casos prácticos:** (C3.1) Fallo crítico por uso de AES-ECB e IV estático en cifrado de imágenes médicas/bases de datos y rediseño seguro; (C3.2) Selección del modo de operación óptimo para telemetría en tiempo real con canal ruidoso frente a almacenamiento transaccional.

#### Capítulo 4. Criptografía Asimétrica y el Algoritmo RSA (`src/tema04.tex`)
*Fuentes:* `Tema2-2.pdf` (22 p.).
1. **Principios de Clave Pública:** Par de claves $(K_{\text{pub}}, K_{\text{priv}})$, confidencialidad frente a autenticidad informal, panorama de familias asimétricas (factorización, logaritmo discreto, curvas elípticas).
2. **El Algoritmo RSA al completo:** Generación matemática de claves ($p, q, n, \varphi(n), e, d$), cifrado $C = M^e \bmod n$ y descifrado $M = C^d \bmod n$; fundamento de seguridad, ataques por factorización y criterios estrictos de elección de parámetros ($p, q, e$).
3. **Vulnerabilidades del RSA «de libro» y Esquemas de Relleno (OAEP):** Ataques a RSA determinista/mensajes cortos y estructura completa de **EME-OAEP** (semilla aleatoria y funciones generadoras de máscara).
4. **El gran problema de RSA (rendimiento) y Aplicaciones reales:** Por qué el cifrado local directo de ficheros con RSA es inútil; **esquema híbrido de intercambio de claves de sesión**; introducción a la firma digital.
* **Problemas verificados en Python (`tema04.py`):** Ejercicios completos de generación de claves RSA con Euclides extendido, cifrado/descifrado modular, detección de parámetros inseguros ($e$ no coprimo con $\varphi(n)$ o primos demasiado próximos) y comparativa de sobrecoste computacional en cifrado híbrido.
* **Casos prácticos:** (C4.1) Criptoanálisis de una implementación defectuosa de RSA sin OAEP en un sistema de mensajería; (C4.2) Diseño completo de un sobre digital híbrido (AES + RSA-OAEP) para intercambio documental bancario.

#### Capítulo 5. Funciones Resumen (Hash) e Integridad: MD y Familia SHA (`src/tema05.tex`)
*Fuentes:* `Tema2-3.pdf` (18 p.).
1. **Propiedades criptográficas de una Función Hash $h = H(M)$:** Compresión a longitud fija, eficiencia, **unidireccionalidad (resistencia a preimagen)**, resistencia a segunda preimagen y **resistencia fuerte a colisiones** (paradoja del cumpleaños).
2. **Patrones de aplicación en autenticación e integridad:** Detección de modificaciones con y sin canal seguro, combinación con cifrado simétrico/asimétrico, códigos de autenticación y papel esencial del hash dentro de la firma digital.
3. **Familias MD y SHA (SHA-1 y SHA-512 a nivel interno):** Evolución MD4/MD5 (rotos) $\to$ SHA-1 (obsoleto por colisiones) $\to$ SHA-2 (SHA-256/SHA-512) y SHA-3; relleno de mensajes (*padding*), registros de encadenamiento, funciones lógicas por ronda y procesamiento de bloques de 512 y 1024 bits en **SHA-1** y **SHA-512**.
* **Problemas verificados en Python (`tema05.py`):** Cálculo exacto de bits de relleno (*padding*) en SHA-1 y SHA-512 para mensajes de distintas longitudes, probabilidad de colisión por cumpleaños y análisis de esquemas vulnerables de autenticación de mensajes.
* **Casos prácticos:** (C5.1) Auditoría de integridad de distribución de firmware y migración desde MD5/SHA-1 tras ataque de colisión; (C5.2) Diagnóstico de fallos en esquemas caseros de integridad `H(M)` sin autenticación de origen.

#### Capítulo 6. Certificados Digitales X.509 y Esquemas de Firma Digital (`src/tema06.tex`)
*Fuentes:* `Tema2-4.pdf` (20 p.) y `Tema2-5.pdf` (23 p.).
1. **El problema de distribución de claves públicas y la PKI:** Ataque *Man-in-the-Middle* sobre claves públicas sin autenticar; concepto de Autoridad de Certificación (CA), certificados de usuario vs. certificados raíz autofirmados y cadenas de confianza.
2. **Estándar X.509, Ciclo de Vida y Formatos:** Clasificaciones y estados de un certificado (emisión, validez, expiración, revocación CRL/OCSP); anatomía campo a campo de X.509 v3; sintaxis **ASN.1**, codificaciones **DER / PEM (Base64)** y contenedores criptográficos (**PKCS#7/CMS, PKCS#12/.pfx**).
3. **Problemas de Autenticación, Repudio y Teoría de la Firma Digital:** Autenticidad de emisor/contenido, repudio de emisor y de receptor; clasificación de esquemas (con recuperación de mensaje vs. **con anexo basado en hash**).
4. **Estándar DSS / Algoritmo DSA:** Parámetros de dominio $(L, N, p, q, g)$, par de claves $(X, Y)$, generación aleatoria de $K$ por mensaje, firma $(r, s)$ y verificación matemática con $w, u_1, u_2, v$.
5. **Firma Digital basada en RSA (`RSASSA-PKCS1-v1_5` y `RSASSA-PSS`):** Codificación EMSA-PKCS1, debilidades frente a esquemas probabilísticos y arquitectura completa de **RSASSA-PSS** (*salt*, `MGF1`, generación y verificación de `EM`).
* **Problemas verificados en Python (`tema06.py`):** Generación y verificación numérica completa de firmas **DSA** (incluyendo el peligro catastrófico de reutilizar el efímero $K$, que revela la clave privada $X$) y trazas de verificación RSA-PKCS1 / PSS.
* **Casos prácticos:** (C6.1) Resolución de una disputa legal de no repudio y verificación de cadena X.509 con certificado intermedio revocado; (C6.2) Incidente real por reutilización del nonce $K$ en DSA/ECDSA y recuperación de clave; (C6.3) Diseño de flujo de firma electrónica corporativa y custodia PKCS#12.

---

### Parte III — Seguridad en Comunicaciones y Gestión de Identidades *(Tema 3 del curso · 81 págs.)*

#### Capítulo 7. Protocolos de Seguridad en Red: SSL/TLS y Redes Wi-Fi (`src/tema07.tex`)
*Fuentes:* `Tema3-1.pdf` (21 p.) y `Tema3-2.pdf` (19 p.).
1. **Arquitectura de Seguridad en la Pila de Comunicaciones:** Los 4 enfoques (protocolo separado, integrado en aplicación, en transporte o en red: IPsec vs. TLS vs. SSH/PGP) y sus compromisos de transparencia/granularidad.
2. **Protocolo SSL/TLS (TLS 1.2 y TLS 1.3):** Roles cliente/servidor, subprotocolos y máquina de estados; **análisis mensaje a mensaje del Handshake** en sus tres variantes (solo cifrado anónimo —vulnerable a MitM—, autenticación de servidor y **mTLS con autenticación mutua cliente+servidor**); fase de transferencia de datos, cierre seguro, reanudación de sesiones (*Session ID* / *Tickets*) y las mejoras de latencia y seguridad de **TLS 1.3**.
3. **Arquitectura IEEE 802.11 y Servicios WLAN:** Componentes (STA, AP, BSS, IBSS, DS, ESS), capas PHY y MAC, evolución del estándar y los 9 servicios de distribución/estación de IEEE 802.11.
4. **Seguridad Inalámbrica: de WEP a IEEE 802.11i (RSN / WPA2 / WPA3) e IEEE 802.1X:** Fracaso de WEP, fases de operación de una **RSN** (descubrimiento, autenticación, gestión de claves, transferencia cifrada) y control de acceso basado en puertos **IEEE 802.1X** (Suplicante, Autenticador, Servidor de Autenticación RADIUS, puerto controlado vs. no controlado).
* **Casos prácticos:** (C7.1) Diagnóstico de vulnerabilidad en microservicios con TLS mal configurado y diseño de arquitectura mTLS con TLS 1.3; (C7.2) Migración de una red Wi-Fi universitaria/hospitalaria desde PSK compartida a WPA2/WPA3-Enterprise con IEEE 802.1X y RADIUS; (C7.3) Elección justificada de capa de seguridad (IPsec vs. TLS vs. seguridad de aplicación) para tres escenarios de interconexión empresarial.

#### Capítulo 8. Autenticación de Usuarios: Local, Kerberos e Identidad Federada (`src/tema08.tex`)
*Fuentes:* `Tema3-3.pdf` (17 p.) y `Tema3-4.pdf` (24 p.).
1. **Fundamentos de Autenticación Local y Contraseñas:** Fase de identificación vs. verificación; los 4 factores (conoce, posee, es, hace) y MFA; almacenamiento seguro con **funciones hash + *salt***; ataques (fuerza bruta, diccionario, *rainbow tables*, *shoulder surfing*, ingeniería social) y políticas ISO 27002 (comprobación **proactiva vs. reactiva** con herramientas tipo *John the Ripper*).
2. **Tokens, Tarjetas Inteligentes (DNIe) y Biometría:** Tokens de memoria/desafío-respuesta/OTP, arquitectura del **DNI electrónico** y sistemas biométricos (enrolamiento vs. verificación/identificación, curvas **FAR / FRR** y punto de equilibrio **CER/EER** según perfil de seguridad).
3. **Autenticación en Red y Sistemas Distribuidos — Kerberos:** Diferencia entre login local en dominio (AD), acceso remoto y sistemas distribuidos; arquitectura completa de **Kerberos** (AS, TGS, KDC, tickets TGT y de servicio, autenticadores temporales) y autenticación inter-dominios (*realms*).
4. **SSO, Gestión de Identidades Federadas y Estándares Web (SAML, OpenID y OAuth 2.0):** SSO frente a Web-SSO; proveedores de identidad corporativos vs. globales; arquitectura y perfil Web Browser SSO de **SAML 2.0** (User Agent, SP, IdP); autenticación descentralizada con **OpenID / OpenID Connect**; y delegación de autorización con **OAuth 2.0 (RFC 6749)** (roles Resource Owner, Client, Resource Server, Authorization Server y sus 4 flujos de concesión: *Authorization Code*, *Implicit*, *Resource Owner Password Credentials* y *Client Credentials*).
* **Problemas verificados en Python (`tema08.py`):** Cálculo de espacio de claves, entropía en bits y tiempo esperado de crackeo con/sin *salt*; dimensionamiento del umbral biométrico (trade-off FAR vs. FRR).
* **Casos prácticos:** (C8.1) Respuesta y rediseño tras robo de tabla de hashes de usuarios sin *salt* adecuado; (C8.2) Selección de umbral biométrico para cámara acorazada frente a acceso ágil a comedor universitario; (C8.3) Arquitectura integral de identidad para una corporación: Kerberos interno + Federación SAML con socios + API móvil con OAuth 2.0 Authorization Code.

---

### Parte IV — Monitorización y Auditoría de Seguridad *(Tema 4 del curso · 38 págs.)*

#### Capítulo 9. Monitorización de la Seguridad y Auditoría de Sistemas (`src/tema09.tex`)
*Fuentes:* `Tema4-1.pdf` (18 p.) y `Tema4-2.pdf` (20 p.).
1. **Monitorización Preventiva/Reactiva y Esquema Nacional de Seguridad (ENS):** Objetivos de detección temprana; requisitos de monitorización del **ENS (Real Decreto 311/2022)** y métricas/indicadores.
2. **Plataformas SIEM y Monitorización Local vs. de Red:** Correlación de eventos en un **SIEM**; monitorización local de host frente a monitorización de tráfico de red; herramientas locales y de red (*sniffers*, analizadores, **IDS vs. IPS**, HIDS vs. NIDS) y **arquitectura de despliegue en red segmentada (esquema INCIBE con DMZ, red corporativa, sensores y core IDS/IPS)**.
3. **Marco Formal de Auditoría de Seguridad (ITU-T X.816 / ISO/IEC 10181-7):** Definición de auditoría independiente, objetivos, componentes del modelo X.816 y funciones de alarma/análisis.
4. **Registros de Auditoría (*Logs*) según ISO/IEC 27002 y Protección:** Qué eventos capturar a nivel sistema, red y aplicación; amenazas contra los propios registros y medidas críticas de protección (integridad, sincronización horaria NTP, retención, acceso de solo adición / servidor remoto).
5. **Implementación en Sistemas Operativos y Análisis de Logs:** Arquitectura del **Registro de Eventos de Windows** (registros Aplicación/Seguridad/Sistema, propiedades e IDs de evento), **Sistema de Auditoría de Linux** (`auditd`) y estándar **`syslog`** (arquitectura cliente-servidor, *Facilities*, *Severities* y reglas de encaminamiento); estrategias de análisis (*Alerting*, *Baselining*, investigación forense).
* **Casos prácticos:** (C9.1) Diseño de topología de sensores NIDS/NIPS, HIDS y SIEM centralizado para una administración pública sujeta al ENS (RD 311/2022); (C9.2) Diseño de política de recolección, reglas `syslog` y blindaje criptográfico de logs frente a un administrador malicioso (*insider*); (C9.3) Investigación forense paso a paso correlacionando eventos Windows, `syslog` de cortafuegos y alertas IDS ante una intrusión lateral.

---

## §2 Decisiones Abiertas para tu Aprobación

1. **División en 9 capítulos dentro de las 4 Partes del curso:** He agrupado los 16 PDFs en **4 Partes** (que respetan exactamente los Temas 1, 2, 3 y 4 del profesor) subdivididas en **9 capítulos muy equilibrados** (~20–40 diapositivas de base por capítulo), de modo que temas densos como *Análisis de Riesgos*, *AES*, *RSA*, *SHA* o *Firma Digital + X.509* tengan su propio capítulo con su propio banco de 20–28 preguntas tipo test, problemas verificados y casos reales. ¿Te gusta esta división en 9 capítulos o prefieres 4 capítulos largos (uno por Tema 1..4)?
2. **Modo Dual activado (`Seguridad_con_soluciones.pdf` + `Seguridad_autoevaluacion.pdf`):** He dejado configurado el proyecto para generar tanto el **Libro Maestro con todas las soluciones, refutaciones de test y dictámenes de casos** como el **Cuaderno de Autoevaluación sin soluciones** para que puedas practicar los tests y casos en limpio.
3. **Orden de redacción:** En cuanto apruebes este plan, empezaremos por el **Capítulo 1** (o por el que prefieras, p. ej. si tienes un parcial próximo de un bloque concreto).
