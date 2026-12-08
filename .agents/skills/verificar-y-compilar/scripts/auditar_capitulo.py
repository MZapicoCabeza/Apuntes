#!/usr/bin/env python3
"""Auditor automático de capítulos LaTeX para cualquier asignatura del repositorio.

Comprueba:
  1. Emparejamiento y completitud de entornos prácticos (ejercicio, preguntatest,
     preguntadesarrollo, casoreal) y sus bloques obligatorios.
  2. Coincidencias literales de >= 8 palabras (8-gramas) entre la prosa del .tex
     y los recortes de fuentes en build/recortes/<tema>/*.txt para prevenir copia literal.

Uso:
  .venv/bin/python .agents/skills/verificar-y-compilar/scripts/auditar_capitulo.py "<Asignatura>" "src/tema01.tex" [tema01]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def limpiar_latex(texto: str) -> list[str]:
    """Elimina comentarios, fórmulas matemáticas y comandos LaTeX para extraer palabras de prosa."""
    sin_comentarios = re.sub(r"(?<!\\)%.*", " ", texto)
    sin_math_disp = re.sub(r"\\\[.*?\\\]|\$\$.*?\$\$", " ", sin_comentarios, flags=re.DOTALL)
    sin_math_inline = re.sub(r"\$[^$]*\$|\\\(.*?\\\)", " ", sin_math_disp, flags=re.DOTALL)
    sin_entornos_cod = re.sub(
        r"\\begin\{(tikzpicture|axis|tabular|tabularx|longtable|align\*?|equation\*?)\}.*?\\end\{\1\}",
        " ",
        sin_math_inline,
        flags=re.DOTALL,
    )
    sin_cmds = re.sub(r"\\[a-zA-Z@]+\*?(?:\[[^\]]*\])?", " ", sin_entornos_cod)
    palabras = re.findall(r"[a-záéíóúüñ]{2,}", sin_cmds.lower())
    return palabras


def auditar_entornos(tex: str) -> tuple[dict[str, int], list[str]]:
    avisos: list[str] = []
    pares = [
        ("ejercicio", "solucion"),
        ("preguntatest", "soluciontest"),
        ("preguntadesarrollo", "respuestadesarrollo"),
        ("casoreal", "resolucioncaso"),
    ]
    conteos: dict[str, int] = {}
    for env_p, env_s in pares:
        n_p = len(re.findall(rf"\\begin\{{{env_p}\}}(?:\[[^\]]*\])?", tex))
        n_s = len(re.findall(rf"\\begin\{{{env_s}\}}(?:\[[^\]]*\])?", tex))
        conteos[env_p] = n_p
        if n_p != n_s:
            avisos.append(f"Desajuste de entornos: {n_p} '\\begin{{{env_p}}}' vs {n_s} '\\begin{{{env_s}}}'.")

    if conteos["preguntadesarrollo"] > 0:
        n_guion = len(re.findall(r"\\guionrespuesta\s*\{", tex))
        if n_guion < conteos["preguntadesarrollo"]:
            avisos.append(
                f"Faltan guiones de respuesta: {n_guion} '\\guionrespuesta' para {conteos['preguntadesarrollo']} preguntas de desarrollo."
            )

    if conteos["casoreal"] > 0:
        n_herr = len(re.findall(r"\\herramientasaplicadas\s*\{", tex))
        n_dict = len(re.findall(r"\\dictamencaso\s*\{", tex))
        if n_herr < conteos["casoreal"] or n_dict < conteos["casoreal"]:
            avisos.append(
                f"Casos reales incompletos: {conteos['casoreal']} casos, {n_herr} '\\herramientasaplicadas', {n_dict} '\\dictamencaso'."
            )

    return conteos, avisos


def auditar_ngramas(palabras_tex: list[str], dir_recortes: Path, n: int = 8) -> list[str]:
    if not dir_recortes.is_dir() or len(palabras_tex) < n:
        return []

    ngramas_fuentes: dict[tuple[str, ...], str] = {}
    for txt_path in sorted(dir_recortes.glob("*.txt")):
        pals = re.findall(r"[a-záéíóúüñ]{2,}", txt_path.read_text(errors="replace").lower())
        for i in range(len(pals) - n + 1):
            ng = tuple(pals[i : i + n])
            if ng not in ngramas_fuentes:
                ngramas_fuentes[ng] = txt_path.name

    hallazgos: list[str] = []
    vistos: set[tuple[str, ...]] = set()
    for i in range(len(palabras_tex) - n + 1):
        ng = tuple(palabras_tex[i : i + n])
        if ng in ngramas_fuentes and ng not in vistos:
            vistos.add(ng)
            hallazgos.append(f"[{ngramas_fuentes[ng]}] \"{' '.join(ng)}\"")
    return hallazgos


def main(argv: list[str]) -> None:
    if len(argv) < 2:
        sys.exit(__doc__)

    dir_asig = Path(argv[0]).resolve()
    tex_rel = Path(argv[1])
    tex_path = tex_rel if tex_rel.is_file() else (dir_asig / tex_rel)
    if not tex_path.is_file():
        sys.exit(f"No existe el archivo LaTeX: {tex_path}")

    clave_tema = argv[2] if len(argv) >= 3 else tex_path.stem
    contenido = tex_path.read_text()

    conteos, avisos_ent = auditar_entornos(contenido)
    print(f"=== Auditoría de {tex_path.relative_to(dir_asig.parent)} ===")
    print(
        "Conteo práctico -> "
        f"Ejercicios: {conteos['ejercicio']} | "
        f"Tests: {conteos['preguntatest']} | "
        f"Desarrollo: {conteos['preguntadesarrollo']} | "
        f"Casos reales: {conteos['casoreal']}"
    )

    if avisos_ent:
        print("\n[AVISOS DE ESTRUCTURA]:")
        for a in avisos_ent:
            print(f"  - {a}")
    else:
        print("Estructura de entornos prácticos: OK")

    dir_recortes = dir_asig / "build" / "recortes" / clave_tema
    palabras = limpiar_latex(contenido)
    coincidencias = auditar_ngramas(palabras, dir_recortes, n=8)
    if dir_recortes.is_dir():
        print(f"Control anti-copia (8-gramas contra {dir_recortes.name}/): {len(coincidencias)} coincidencias detectadas.")
        for c in coincidencias[:15]:
            print(f"  * {c}")
        if len(coincidencias) > 15:
            print(f"  ... y {len(coincidencias) - 15} más.")
    else:
        print(f"Control anti-copia: sin carpeta de recortes en {dir_recortes} (omitido).")

    if avisos_ent:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
