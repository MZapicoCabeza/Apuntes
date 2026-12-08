# Guía del Capítulo 9 — Monitorización de la Seguridad (ENS, SIEM, IDS/IPS) y Auditoría Técnica

## Fuentes analizadas
- `apuntes/Tema4-1.pdf` (18 págs.): Definición, objetivo y 3 funciones de la monitorización; Esquema Nacional de Seguridad (RD 311/2022, medidas `op.mon.1` Detección de Intrusión, `op.mon.2` Sistema de Métricas, `op.mon.3` Vigilancia, categorías Básica/Media/Alta y refuerzos `+RX`); SIEM (7 capacidades y herramientas QRadar, Splunk, OSSIM, SolarWinds); Monitorización local (agentes) vs. remota/red (ventajas/inconvenientes); herramientas locales (Administrador de tareas, Visor/Auditoría); protocolos de red (ICMP, SNMP, WMI, HTTP 80, HTTPS 443, MySQL 3306); Nagios vs. ManageEngine OpManager; IDS (reactivo, firmas) vs. IPS (proactivo, bloqueo en tiempo real) + Firewall/UTM (limitación ante DoS/DDoS); esquema INCIBE de monitorización en red segmentada (DMZ, corporativa, sensores IDS/IPS, Core y SIEM).
- `apuntes/Tema4-2.pdf` (20 págs.): Auditoría de seguridad, *accountability* y RAS (*Security Audit Trail*, RFC 4949); modelo ITU-T X.816 / ISO/IEC 10181-7; Common Criteria (CC2022R1 partes 1–5 + CEM); qué capturar (compromiso cantidad–eficiencia, 7 categorías, 5 áreas ISO/IEC 27002); niveles (sistema, usuario, aplicación); protección de logs (Confidencialidad e Integridad, RFC 2196: fichero R/W, WORM CD/DVD, solo escritura impresora); sondas (*hooks*) y disparo (*trigger*); Registro de Eventos de Windows (`eventvwr.exe`, 2 categorías, Vistas personalizadas, Suscripciones, propiedades y niveles); sistema de auditoría de Linux (`auditd`, `/etc/audit/audit.rules`, `auditctl`); `syslog` (RFC 5424, UDP 514, máx. 1024 B, 3 partes, `Priority = 8*Facility + Severity`, 4 problemas de seguridad en UDP, TCP/TLS, esquema Cisco); análisis de logs (preparación, contexto, cuándo analizar: post-evento/tiempo real/periódico, y 3 estrategias: Alerting, Baselining [Never Before Seen, Thresholding, Windowing] y Correlation).

## Estructura del capítulo (`src/tema09.tex`)
1. Monitorización de seguridad, ENS (RD 311/2022), SIEM y enfoque Local vs. Red.
2. Protocolos, herramientas (Nagios, OpManager), IDS/IPS y topología INCIBE (+ TikZ `fig:t09-incibe`).
3. Auditoría de seguridad: RFC 4949, ITU-T X.816, Common Criteria, ISO 27002 y protección RFC 2196.
4. Implementación en SO (Windows, Linux `auditd`, `syslog` RFC 5424 + TikZ `fig:t09-syslog`) y estrategias de análisis.
5. Síntesis del capítulo.
6. Banco de **25 preguntas tipo test** con refutación de los 3 distractores.
7. **4 preguntas de desarrollo** con guion de puntuación máxima.
8. **3 casos prácticos reales** resueltos con dictamen (C9.1 topología ENS/IDS/IPS/SIEM; C9.2 política de logs, reglas `syslog` y blindaje contra *insider*; C9.3 investigación forense correlacionando Windows, `syslog` e IDS).
