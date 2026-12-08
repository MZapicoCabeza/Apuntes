#!/usr/bin/env python3
"""Recorta en PDFs temporales las páginas asignadas a un tema.

Lee scripts/mapa_libros.yaml (generado y aprobado con /mapear-temario) y crea
build/recortes/temaNN/<fuente>.pdf + <fuente>.txt (texto plano para leer
solo lo necesario).

Uso:
    .venv/bin/python scripts/extraer_paginas.py 07      # Tema 7
    .venv/bin/python scripts/extraer_paginas.py A1      # Anexo 1 (Laplace)

Formato esperado de mapa_libros.yaml:
    tema07:
      profesor:
        - {archivo: "Tema7_jm.pdf"}                     # PDF completo
        - {archivo: "Tema 7- Hoja de ejercicios.pdf"}
      oppenheim:
        - {seccion: "4.0-4.7", pdf_ini: 310, pdf_fin: 370, tipo: teoria}
        - {seccion: "Problemas cap. 4", pdf_ini: 371, pdf_fin: 400, tipo: problemas}
      excluir:
        - "Oppenheim 4.8: ... (motivo)"
"""
from __future__ import annotations

import sys
from pathlib import Path

import pymupdf as fitz
fitz.TOOLS.mupdf_display_errors(False)  # p. ej. anotaciones de vídeo en las diapositivas
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mapear_indices import CLAVES, ruta_libro, texto_pagina  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
MAPA = RAIZ / "scripts" / "mapa_libros.yaml"


def clave_tema(arg: str) -> str:
    arg = arg.upper()
    for prefijo in ("TEMA", "ANEXO"):
        if arg.startswith(prefijo):
            arg = arg[len(prefijo):] if prefijo == "TEMA" else "A" + arg[len(prefijo):]
    return f"anexo{int(arg[1:]):02d}" if arg.startswith("A") else f"tema{int(arg):02d}"


def recortar(origen: Path, rangos: list[tuple[int, int]], destino: Path,
             clave: str | None = None) -> int:
    with fitz.open(origen) as src, fitz.open() as out:
        for ini, fin in rangos:
            out.insert_pdf(src, from_page=ini - 1, to_page=fin - 1)
        out.save(destino)
        texto = []
        for i, page in enumerate(out):
            texto.append(f"\n===== {destino.stem} · página recorte {i + 1} =====\n{texto_pagina(page, clave)}")
        destino.with_suffix(".txt").write_text("".join(texto))
        return out.page_count


def main(arg: str) -> None:
    clave = clave_tema(arg)
    mapa = yaml.safe_load(MAPA.read_text())
    if clave not in mapa:
        sys.exit(f"'{clave}' no está en {MAPA.name}. Ejecuta antes /mapear-temario.")
    salida = RAIZ / "build" / "recortes" / clave
    salida.mkdir(parents=True, exist_ok=True)

    for fuente, entradas in mapa[clave].items():
        if fuente == "excluir" or not entradas:
            continue
        if fuente == "profesor":
            for e in entradas:
                origen = RAIZ / "profesor" / e["archivo"]
                with fitz.open(origen) as d:
                    n = d.page_count
                ini, fin = e.get("pdf_ini", 1), e.get("pdf_fin", n)
                nombre = "profesor_" + Path(e["archivo"]).stem.replace(" ", "_")
                p = recortar(origen, [(ini, fin)], salida / f"{nombre}.pdf")
                print(f"{nombre:45s} {p:4d} p.")
            continue
        if fuente not in CLAVES:
            sys.exit(f"Fuente desconocida '{fuente}' en {clave}")
        for tipo in ("teoria", "problemas", "soluciones"):
            rangos = [(e["pdf_ini"], e["pdf_fin"]) for e in entradas if e.get("tipo", "teoria") == tipo]
            if rangos:
                p = recortar(ruta_libro(fuente), rangos, salida / f"{fuente}_{tipo}.pdf", fuente)
                print(f"{fuente + '_' + tipo:45s} {p:4d} p.")
    print(f"Recortes en {salida.relative_to(RAIZ)}/")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
