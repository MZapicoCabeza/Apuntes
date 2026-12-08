#!/usr/bin/env python3
"""Herramienta universal de inspección, OCR y recorte de PDFs para cualquier asignatura.

Comandos:
  1) Inventario de PDFs/textos de una asignatura (sin cargar libros enteros):
     .venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py inventario "<Asignatura>"

  2) Volcar texto de un rango corto de páginas (con OCR automático si es escaneado):
     .venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py paginas "<ruta.pdf>" <ini> <fin> [idioma_ocr]

  3) Recortar todas las fuentes asignadas a un tema en scripts/mapa_fuentes.yaml:
     .venv/bin/python .agents/skills/ingestar-fuentes/scripts/herramienta_pdf.py recortar "<Asignatura>" <tema01|01>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pymupdf as fitz
import yaml

fitz.TOOLS.mupdf_display_errors(False)
TESSDATA = "/usr/share/tesseract-ocr/5/tessdata"


def texto_pagina(page, idioma_ocr: str = "spa+eng") -> str:
    """Extrae texto de una página PDF; aplica OCR con Tesseract si carece de capa de texto útil."""
    texto = page.get_text()
    if len(texto.strip()) >= 180 or (texto.strip() and not page.get_images()):
        return texto
    try:
        tp = page.get_textpage_ocr(language=idioma_ocr, dpi=300, full=True, tessdata=TESSDATA)
        return "[OCR] " + page.get_text(textpage=tp)
    except Exception as exc:
        return f"[SIN_TEXTO_OCR_NO_DISPONIBLE: {exc}]\n" + texto


def normalizar_clave_tema(arg: str) -> str:
    limpio = arg.strip().lower()
    if limpio.isdigit():
        return f"tema{int(limpio):02d}"
    if limpio.startswith("t") and limpio[1:].isdigit():
        return f"tema{int(limpio[1:]):02d}"
    if limpio.startswith("a") and limpio[1:].isdigit():
        return f"anexo{int(limpio[1:]):02d}"
    return limpio


def cmd_inventario(dir_asig: Path) -> None:
    if not dir_asig.is_dir():
        sys.exit(f"No existe el directorio de asignatura: {dir_asig}")

    subcarpetas = ["apuntes", "profesor", "bibliografia", "libros", "examenes", "Examenes"]
    salida_dir = dir_asig / "build" / "indices"
    salida_dir.mkdir(parents=True, exist_ok=True)

    registros = []
    lineas_md = [f"# Inventario de Fuentes — `{dir_asig.name}`", ""]

    for sub in subcarpetas:
        carpeta = dir_asig / sub
        if not carpeta.is_dir():
            continue
        archivos = sorted(p for p in carpeta.rglob("*") if p.is_file() and not p.name.startswith("."))
        if not archivos:
            continue

        lineas_md.append(f"## Carpeta `{sub}/`")
        lineas_md.append("| Archivo | Tipo | Páginas | Capa Texto | Marcadores TOC |")
        lineas_md.append("|---|---|---:|---|---|")

        for arch in archivos:
            rel = arch.relative_to(dir_asig)
            if arch.suffix.lower() == ".pdf":
                with fitz.open(arch) as doc:
                    n_pag = doc.page_count
                    toc = doc.get_toc(simple=True)
                    paso = max(1, n_pag // 10)
                    tiene_texto = any(doc[i].get_text().strip() for i in range(0, n_pag, paso))
                info = {
                    "ruta": str(rel),
                    "carpeta": sub,
                    "tipo": "pdf",
                    "paginas": n_pag,
                    "tiene_texto": tiene_texto,
                    "marcadores": len(toc),
                    "toc": [{"nivel": n, "titulo": t.strip(), "pdf": p} for n, t, p in toc],
                }
                registros.append(info)
                lineas_md.append(
                    f"| `{rel}` | PDF | {n_pag} | {'sí' if tiene_texto else 'NO (requiere OCR)'} | {len(toc)} |"
                )
            else:
                registros.append({"ruta": str(rel), "carpeta": sub, "tipo": arch.suffix.lower()})
                lineas_md.append(f"| `{rel}` | `{arch.suffix}` | - | sí | - |")
        lineas_md.append("")

    (salida_dir / "inventario.json").write_text(json.dumps(registros, ensure_ascii=False, indent=2))
    (salida_dir / "inventario.md").write_text("\n".join(lineas_md) + "\n")
    print(f"Inventario generado en {salida_dir / 'inventario.md'} ({len(registros)} archivos detectados).")


def cmd_paginas(ruta_pdf: Path, ini: int, fin: int, idioma: str = "spa+eng") -> None:
    if not ruta_pdf.is_file():
        sys.exit(f"No existe el PDF: {ruta_pdf}")
    with fitz.open(ruta_pdf) as doc:
        fin_real = min(fin, doc.page_count)
        for i in range(max(1, ini) - 1, fin_real):
            print(f"\n===== {ruta_pdf.name} · página PDF {i + 1} / {doc.page_count} =====")
            print(texto_pagina(doc[i], idioma))


def recortar_rangos(origen: Path, rangos: list[tuple[int, int]], destino_pdf: Path, idioma: str = "spa+eng") -> int:
    with fitz.open(origen) as src, fitz.open() as out:
        for ini, fin in rangos:
            ini_c = max(1, ini)
            fin_c = min(src.page_count, fin)
            out.insert_pdf(src, from_page=ini_c - 1, to_page=fin_c - 1)
        out.save(destino_pdf)
        fragmentos = []
        for idx, page in enumerate(out):
            fragmentos.append(f"\n===== {destino_pdf.stem} · pág. recorte {idx + 1} =====\n{texto_pagina(page, idioma)}")
        destino_pdf.with_suffix(".txt").write_text("".join(fragmentos))
        return out.page_count


def cmd_recortar(dir_asig: Path, arg_tema: str) -> None:
    clave = normalizar_clave_tema(arg_tema)
    mapa_path = dir_asig / "scripts" / "mapa_fuentes.yaml"
    if not mapa_path.is_file():
        sys.exit(f"No se encontró {mapa_path}. Crea primero el mapa de fuentes con ingestar-fuentes.")

    mapa = yaml.safe_load(mapa_path.read_text()) or {}
    if clave not in mapa:
        sys.exit(f"'{clave}' no figura en {mapa_path}. Claves disponibles: {list(mapa.keys())}")

    salida = dir_asig / "build" / "recortes" / clave
    salida.mkdir(parents=True, exist_ok=True)
    entrada_tema = mapa[clave]

    for grupo, items in entrada_tema.items():
        if grupo in ("titulo", "excluir", "notas") or not isinstance(items, list):
            continue
        carpeta_base = dir_asig / grupo
        for item in items:
            archivo = item["archivo"]
            origen = carpeta_base / archivo if (carpeta_base / archivo).is_file() else dir_asig / archivo
            if not origen.is_file():
                sys.exit(f"No se encuentra el archivo fuente: {origen}")

            nombre_limpio = Path(archivo).stem.replace(" ", "_")
            sufijo_tipo = f"_{item['tipo']}" if "tipo" in item else ""
            etiqueta = f"{grupo}_{nombre_limpio}{sufijo_tipo}"

            if origen.suffix.lower() == ".pdf":
                with fitz.open(origen) as d:
                    total = d.page_count
                ini, fin = int(item.get("pdf_ini", 1)), int(item.get("pdf_fin", total))
                idioma = item.get("ocr", "spa+eng")
                p = recortar_rangos(origen, [(ini, fin)], salida / f"{etiqueta}.pdf", idioma)
                print(f"{etiqueta:50s} {p:4d} págs. (PDF {ini}..{fin})")
            else:
                contenido = origen.read_text(errors="replace")
                (salida / f"{etiqueta}.txt").write_text(contenido)
                print(f"{etiqueta:50s} texto copiado")

    print(f"Recortes listos en {salida}/")


def main(argv: list[str]) -> None:
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd = argv[0]
    if cmd == "inventario":
        cmd_inventario(Path(argv[1]).resolve())
    elif cmd == "paginas":
        if len(argv) < 4:
            sys.exit("Uso: herramienta_pdf.py paginas <ruta.pdf> <ini> <fin> [idioma_ocr]")
        idioma = argv[4] if len(argv) >= 5 else "spa+eng"
        cmd_paginas(Path(argv[1]).resolve(), int(argv[2]), int(argv[3]), idioma)
    elif cmd == "recortar":
        if len(argv) < 3:
            sys.exit("Uso: herramienta_pdf.py recortar <Asignatura> <tema01>")
        cmd_recortar(Path(argv[1]).resolve(), argv[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
