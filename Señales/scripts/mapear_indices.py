#!/usr/bin/env python3
"""Extrae el índice (marcadores) de los PDFs de libros/ sin cargarlos enteros.

Uso:
    .venv/bin/python scripts/mapear_indices.py            # todos los libros
    .venv/bin/python scripts/mapear_indices.py oppenheim  # uno concreto
    .venv/bin/python scripts/mapear_indices.py --paginas oppenheim 5 20
        -> vuelca el texto de las páginas PDF 5..20 (1-based) para localizar
           el índice impreso (ningún PDF trae marcadores). Soliman y su
           manual de soluciones son escaneados: se aplica OCR automáticamente.

Salida: build/indices/<clave>.json y build/indices/<clave>.md con
nivel, título y página PDF (1-based) de cada entrada del TOC.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pymupdf as fitz

RAIZ = Path(__file__).resolve().parent.parent
LIBROS = RAIZ / "libros"
SALIDA = RAIZ / "build" / "indices"

# Clave -> patrón (prefijo) del nombre de archivo en libros/
CLAVES = {
    "oppenheim": "Libro.pdf",
    "gago": "Senales y sistemas escalares",
    "soliman": "pdf-senales-y-sistemas-soliman",
    "soliman_sol": "ilide.info-continuous-and-discrete",
    "hsu": "Señales y Sistemas - 2_ edición",
}

# Idioma OCR (tesseract) para los PDFs escaneados sin capa de texto.
IDIOMA_OCR = {"soliman": "spa", "soliman_sol": "eng"}
TESSDATA = "/usr/share/tesseract-ocr/5/tessdata"


def texto_pagina(page, clave: str | None = None) -> str:
    """Texto de una página; si no tiene capa de texto útil, aplica OCR con tesseract.

    Se considera «sin texto útil» una página vacía o una que tiene imágenes y
    menos de 200 caracteres de texto (p. ej. los cuadernos EJERCICIOS *.pdf de
    profesor/, que son imágenes con solo la cabecera en texto)."""
    texto = page.get_text()
    if len(texto.strip()) >= 200 or (texto.strip() and not page.get_images()):
        return texto
    idioma = IDIOMA_OCR.get(clave or "", "spa+eng")
    tp = page.get_textpage_ocr(language=idioma, dpi=300, full=True, tessdata=TESSDATA)
    return "[OCR] " + page.get_text(textpage=tp)


def ruta_libro(clave: str) -> Path:
    patron = CLAVES[clave]
    for p in sorted(LIBROS.glob("*.pdf")):
        if p.name.startswith(patron):
            return p
    raise FileNotFoundError(f"No encuentro el PDF de '{clave}' (patrón '{patron}')")


def extraer_toc(clave: str) -> dict:
    ruta = ruta_libro(clave)
    with fitz.open(ruta) as doc:
        toc = doc.get_toc(simple=True)  # [[nivel, título, página 1-based], ...]
        info = {
            "clave": clave,
            "archivo": ruta.name,
            "paginas": doc.page_count,
            "tiene_marcadores": bool(toc),
            "tiene_texto": any(doc[i].get_text().strip()
                               for i in range(0, doc.page_count, max(1, doc.page_count // 10))),
            "toc": [{"nivel": n, "titulo": t.strip(), "pdf": p} for n, t, p in toc],
        }
    return info


def guardar(info: dict) -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    clave = info["clave"]
    (SALIDA / f"{clave}.json").write_text(json.dumps(info, ensure_ascii=False, indent=1))
    lineas = [
        f"# Índice de `{info['archivo']}`",
        "",
        f"- Páginas: {info['paginas']}",
        f"- Marcadores: {'sí' if info['tiene_marcadores'] else 'NO (usar --paginas para leer el índice impreso)'}",
        f"- Capa de texto: {'sí' if info['tiene_texto'] else 'NO (escaneado: requiere OCR)'}",
        "",
        "| Nivel | Título | Pág. PDF |",
        "|---|---|---|",
    ]
    for e in info["toc"]:
        sangria = "&nbsp;&nbsp;" * (e["nivel"] - 1)
        lineas.append(f"| {e['nivel']} | {sangria}{e['titulo']} | {e['pdf']} |")
    (SALIDA / f"{clave}.md").write_text("\n".join(lineas) + "\n")


def volcar_paginas(clave: str, ini: int, fin: int) -> None:
    with fitz.open(ruta_libro(clave)) as doc:
        for i in range(ini - 1, min(fin, doc.page_count)):
            print(f"\n===== {clave} · página PDF {i + 1} =====")
            print(texto_pagina(doc[i], clave))


def main(argv: list[str]) -> None:
    if argv and argv[0] == "--paginas":
        volcar_paginas(argv[1], int(argv[2]), int(argv[3]))
        return
    claves = argv or list(CLAVES)
    for clave in claves:
        info = extraer_toc(clave)
        guardar(info)
        print(f"{clave:12s} {info['paginas']:4d} p.  marcadores={len(info['toc']):4d}  "
              f"texto={'sí' if info['tiene_texto'] else 'NO'}  -> build/indices/{clave}.md")


if __name__ == "__main__":
    main(sys.argv[1:])
