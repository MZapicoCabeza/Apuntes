# Guía del Capítulo 7 — Protocolos de Seguridad en Red: SSL/TLS y Wi-Fi (IEEE 802.11i / 802.1X)

## Fuentes analizadas
- `apuntes/Tema3-1.pdf` (21 págs.): Enfoques de seguridad en comunicaciones (4 enfoques: separado SSL/TLS, integrado en aplicación S-HTTP, en transporte/red IPsec, paralelo Kerberos), evolución SSL/TLS (SSL 1.0–3.0, TLS 1.0–1.3 con RFCs), roles cliente/servidor, 4 escenarios de handshake (9/9/10/12 mensajes), 4 estados (`WRITE`/`READ` × `Pending`/`Active`), Record Layer (MAC + cifrado + relleno), `ClosureAlert` y ataques por truncación, reutilización de sesiones (`SessionID`, 6 mensajes, caché SSL) y Handshake TLS 1.3 (RFC 8446).
- `apuntes/Tema3-2.pdf` (19 págs.): Estándar IEEE 802.11 (versiones por año, enmiendas por letra, Wi-Fi Alliance/WECA), componentes WLAN (STA, AP, BSS, IBSS, DS, ESS), capas PHY/MAC/LLC, formato MPDU/MSDU y direcciones MAC de 48 bits, capa PHY (2.4/5 GHz, canales, bonding 802.11n/ac, MIMO/MU-MIMO, OFDM, 802.11p DSRC), los 9 servicios 802.11 (6 transferencia + 3 seguridad; transiciones Sin/BSS/ESS; Asociación, Reasociación, Desasociación), evolución de seguridad Wi-Fi (WEP, WPA Draft 802.11i, WPA2/802.11i, WPA3/SAE; Enterprise vs. Personal), 5 fases RSN 802.11i y protocolo IEEE 802.1X (Suplicante, Autenticador, Servidor de Autenticación; Puerto NO controlado vs. Puerto controlado).

## Nota de errata detectada en fuentes
- En `Tema3-2.pdf` (diapositiva 2) aparece escrito `IEEE 802.11-1977` para el estándar inicial; históricamente es una errata tipográfica por **IEEE 802.11-1997**. En el texto se consigna el año correcto (1997).

## Estructura del capítulo (`src/tema07.tex`)
1. Enfoques arquitectónicos de seguridad en comunicaciones (4 enfoques + Herramienta 7.1).
2. Protocolo SSL/TLS: evolución, roles, estados, 4 escenarios de handshake, Record Layer, `ClosureAlert`, reutilización de sesiones y TLS 1.3 (+ diagrama TikZ `fig:t07-tls-handshake` + Herramienta 7.2).
3. Arquitectura y servicios IEEE 802.11 (componentes, capas, PHY/MAC, los 9 servicios y movilidad).
4. Seguridad inalámbrica: WEP $\to$ WPA $\to$ WPA2 (802.11i) $\to$ WPA3 (SAE), fases RSN e IEEE 802.1X (+ diagrama TikZ `fig:t07-8021x` + Herramienta 7.3).
5. Síntesis del capítulo.
6. Banco de **28 preguntas tipo test** con refutación de los 3 distractores.
7. **4 preguntas de desarrollo** con guion de puntuación máxima.
8. **3 casos prácticos reales** resueltos con dictamen (C7.1 microservicios TLS/mTLS 1.3; C7.2 migración Wi-Fi PSK a WPA2/WPA3-Enterprise con 802.1X/RADIUS; C7.3 elección de capa IPsec vs. TLS vs. aplicación/paralelo).
