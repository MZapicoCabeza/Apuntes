# Guía del Capítulo 8 — Autenticación de Usuarios: Local, Kerberos e Identidad Federada (SAML, OpenID y OAuth 2.0)

## Fuentes analizadas
- `apuntes/Tema3-3.pdf` (17 págs.): Fases de autenticación (identificación y verificación), 4 factores (conoce, posee, es, hace), contraseñas resumidas y *salt* (UNIX clásico MD5 ×1000 con salt $\le 12$ b / 128 b; OpenBSD `bcrypt` basado en Blowfish con salt 128 b y resumen 192 b, $\le 55$ chars), ataques a contraseñas (diccionario con/sin salt, Rainbow Tables, contraseña popular, adivinar por datos del usuario, errores/ingeniería social, uso múltiple, cuenta específica), políticas seguras (longitud $\ge 10$, ISO/IEC 27002 control 5.17, comprobación reactiva con *John the Ripper* / *Hash Suite* y proactiva en 2 pasos), tokens (hardware/software/tarjeta inteligente; sin/con conexión; estática, desafío-respuesta, dinámica síncrona/asíncrona), tarjetas (memoria vs. inteligentes ISO/IEC 7810, 7816 T=0/T=1, 14443 sin contactos), DNIe (3 zonas: Pública, Privada con PIN, Seguridad en PAD; chip ST19WL34, 34 KB EEPROM, DNIe 3.0 en reverso) y biometría (estática vs. dinámica, enrolamiento/verificación/identificación, curvas FAR/FRR, punto EER/CER, aplicaciones alta seguridad vs. civiles vs. forenses).
- `apuntes/Tema3-4.pdf` (24 págs.): Diferencia entre login local en dominio (AD), acceso remoto (SSH+PuTTY, RDP) y sistemas distribuidos; Kerberos (MIT Athena v1–v5, RFC 1510/4120, AS, TGS, 6 mensajes, 3 frecuencias de uso, *realms* y *principals*, autenticación inter-dominios); SSO y *Single-Sign-Off* (beneficios/riesgos), Web-SSO (cookies/redirección) vs. E-SSO/Legacy SSO; Gestión de identidades (IdM), Proveedores de Identidad corporativos (X.500+LDAP, AD, Kerberos) vs. globales (*Social Login* sin roles laborales); Gestión de identidades federadas; SAML (OASIS, XML, v1.0/1.1/2.0 incompatibles, Aserciones/Protocolos/Bindings/Perfiles, Web Browser SSO: UA, SP, IdP); OpenID (descentralizado, RP, OP, UA, End User, URL/XRI, hoy OpenID Connect sobre OAuth); OAuth 2.0 (IETF RFC 6749/6750/8628, incompatible con OAuth 1.0 RFC 5849, 4 roles, clientes confidenciales vs. públicos, 3 perfiles y 4 flujos de concesión).

## Estructura del capítulo (`src/tema08.tex`)
1. Fundamentos de autenticación local, contraseñas, *salt* y políticas ISO 27002.
2. Tokens, tarjetas inteligentes (DNIe) y autenticación biométrica (FAR/FRR/CER).
3. Autenticación distribuida con Kerberos, SSO y Web-SSO (+ diagrama TikZ `fig:t08-kerberos`).
4. Gestión de identidades, federación y estándares web: SAML 2.0, OpenID y OAuth 2.0 (+ diagrama TikZ `fig:t08-oauth`).
5. Síntesis del capítulo.
6. **3 ejercicios cuantitativos** verificados en `scripts/verificacion/tema08.py` (entropía/crackeo, impacto del *salt*, umbrales biométricos FAR/FRR/CER).
7. Banco de **28 preguntas tipo test** con refutación de los 3 distractores.
8. **4 preguntas de desarrollo** con guion de puntuación máxima.
9. **3 casos prácticos reales** resueltos con dictamen (C8.1 robo de tabla de hashes sin salt; C8.2 umbral biométrico cámara acorazada vs. comedor universitario; C8.3 arquitectura integral Kerberos + SAML 2.0 + OAuth 2.0 Authorization Code).
