#!/usr/bin/env python3
"""verificar_office.py — Evidencia objetiva opt-in para archivos DOCX, PPTX y XLSX.

Herramienta opcional de Race Control (stdlib únicamente; multiplataforma).
Reporta metadatos, idiomas XML, textos prohibidos, años mencionados, estructura
y errores de fórmulas. Opcionalmente renderiza a PDF (Office COM en Windows o
LibreOffice multiplataforma) y recalcula XLSX sobre una copia temporal aislada
con hash de ruta (evita colisiones entre archivos con el mismo nombre).

Uso:
  python tools/verificar_office.py ARCHIVO [--render DIR] [--recalcular]
                                   [--texto] [--idioma es-MX]
                                   [--prohibido TEXTO --prohibido OTRO]
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter
from xml.etree import ElementTree as ET

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "cp": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
    "dc": "http://purl.org/dc/elements/1.1/",
    "dcterms": "http://purl.org/dc/terms/",
}
W = "{%s}" % NS["w"]
A = "{%s}" % NS["a"]
YEAR_RE = re.compile(r"\b(19[5-9]\d|20[0-4]\d)\b")
EXCEL_ERRORS = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!")
OFFICE_WIN_PS1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "office_win.ps1")


def read_xml(zf: zipfile.ZipFile, name: str) -> ET.Element | None:
    try:
        return ET.fromstring(zf.read(name))
    except KeyError:
        return None


def core_props(zf: zipfile.ZipFile) -> dict[str, str]:
    root = read_xml(zf, "docProps/core.xml")
    out: dict[str, str] = {}
    if root is None:
        return out
    fields = [
        ("dc:title", "titulo"),
        ("dc:creator", "autor"),
        ("dcterms:created", "creado"),
        ("dcterms:modified", "modificado"),
        ("dc:language", "idioma"),
        ("cp:lastModifiedBy", "modificado_por"),
    ]
    for tag, key in fields:
        el = root.find(tag, NS)
        if el is not None and el.text:
            out[key] = el.text
    return out


def docx_info(zf: zipfile.ZipFile):
    langs: Counter[str] = Counter()
    for name in zf.namelist():
        if name.startswith("word/") and name.endswith(".xml"):
            root = read_xml(zf, name)
            if root is None:
                continue
            for el in root.iter(W + "lang"):
                val = el.get(W + "val")
                if val:
                    langs[val] += 1
    doc = read_xml(zf, "word/document.xml")
    paras, tables, texts = 0, 0, []
    if doc is not None:
        tables = len(list(doc.iter(W + "tbl")))
        for p in doc.iter(W + "p"):
            txt = "".join(x.text or "" for x in p.iter(W + "t")).strip()
            if txt:
                paras += 1
                texts.append(txt)
    extra = []
    for name in zf.namelist():
        if re.match(r"word/(header|footer)\d*\.xml", name):
            root = read_xml(zf, name)
            if root is not None:
                extra.append(" ".join(x.text or "" for x in root.iter(W + "t")))
    return langs, {"parrafos_con_texto": paras, "tablas": tables}, texts, extra


def pptx_info(zf: zipfile.ZipFile):
    langs: Counter[str] = Counter()
    slides = sorted(
        (n for n in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)),
        key=lambda s: int(re.findall(r"\d+", s)[-1]),
    )
    notes = [n for n in zf.namelist() if re.match(r"ppt/notesSlides/notesSlide\d+\.xml$", n)]
    for name in zf.namelist():
        if name.startswith("ppt/") and name.endswith(".xml"):
            root = read_xml(zf, name)
            if root is None:
                continue
            for tag in ("rPr", "defRPr", "endParaRPr"):
                for el in root.iter(A + tag):
                    for attr in ("lang", "altLang"):
                        val = el.get(attr)
                        if val:
                            langs[val] += 1
    texts, extra, ilegibles = [], [], []
    for idx, slide_path in enumerate(slides, start=1):
        root = read_xml(zf, slide_path)
        if root is None:
            ilegibles.append(slide_path)
            continue
        txt = " | ".join((x.text or "").strip() for x in root.iter(A + "t") if (x.text or "").strip())
        texts.append(f"[Diapositiva {idx}] {txt}")
    for note_path in notes:
        root = read_xml(zf, note_path)
        if root is None:
            ilegibles.append(note_path)
            continue
        extra.append(" ".join(x.text or "" for x in root.iter(A + "t")))
    struct: dict[str, object] = {
        "diapositivas": len(slides),
        "diapositivas_con_notas": sum(1 for item in extra if item.strip()),
    }
    if ilegibles:
        struct["partes_ilegibles"] = ilegibles
    return langs, struct, texts, extra


def xlsx_info(path: str):
    """Inspecciona XML de hojas XLSX detectando formulas sin valor cacheado y errores."""
    ns_s = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    ns_r = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    formulas, sin_valor, errores, texts, nombres = 0, [], [], [], []
    with zipfile.ZipFile(path) as zf:
        wb = read_xml(zf, "xl/workbook.xml")
        hojas = wb.find(ns_s + "sheets") if wb is not None else None
        rels = read_xml(zf, "xl/_rels/workbook.xml.rels")
        relmap = {r.get("Id"): r.get("Target") for r in rels} if rels is not None else {}
        shared: list[str] = []
        sst = read_xml(zf, "xl/sharedStrings.xml")
        if sst is not None:
            for si in sst.findall(ns_s + "si"):
                shared.append("".join(t.text or "" for t in si.iter(ns_s + "t")))
        for sh in hojas if hojas is not None else []:
            nombre = sh.get("name") or ""
            nombres.append(nombre)
            target = relmap.get(sh.get(ns_r + "id"), "") or ""
            target = target.lstrip("/") if target.startswith("/") else posixpath.join("xl", target)
            root = read_xml(zf, target)
            if root is None:
                continue
            for cell in root.iter(ns_s + "c"):
                ref, ctype = cell.get("r"), cell.get("t")
                f_el, v_el = cell.find(ns_s + "f"), cell.find(ns_s + "v")
                val = v_el.text if v_el is not None else None
                if f_el is not None:
                    formulas += 1
                    if (v_el is None or v_el.text is None) and ctype != "str":
                        sin_valor.append(f"{nombre}!{ref}")
                if ctype == "e" or (val in EXCEL_ERRORS):
                    errores.append(f"{nombre}!{ref}={val}")
                if f_el is None and ctype == "s" and val is not None:
                    try:
                        texts.append(f"[{nombre}!{ref}] {shared[int(val)]}")
                    except (ValueError, IndexError):
                        pass
                elif f_el is None and ctype == "inlineStr":
                    texts.append(f"[{nombre}!{ref}] " + "".join(x.text or "" for x in cell.iter(ns_s + "t")))
    struct: dict[str, object] = {
        "hojas": nombres,
        "formulas": formulas,
        "formulas_sin_valor_cacheado": len(sin_valor),
        "celdas_con_error": len(errores),
    }
    if sin_valor:
        struct["ejemplos_sin_valor"] = sin_valor[:15]
    if errores:
        struct["ejemplos_error"] = errores[:30]
    return Counter(), struct, texts, []


def run_office_win(accion: str, entrada: str, salida: str | None = None) -> tuple[bool, str]:
    powershell = shutil.which("powershell") or shutil.which("pwsh")
    if os.name != "nt" or not powershell or not os.path.exists(OFFICE_WIN_PS1):
        return False, "Microsoft Office COM no disponible (opcional solo en Windows)"
    cmd = [
        powershell,
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        OFFICE_WIN_PS1,
        "-Accion",
        accion,
        "-Entrada",
        os.path.abspath(entrada),
    ]
    if salida:
        cmd += ["-Salida", os.path.abspath(salida)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)
    except subprocess.TimeoutExpired:
        return False, "Microsoft Office no respondio en 5 minutos"
    if proc.returncode != 0:
        msg = (proc.stderr or proc.stdout).strip()[:300]
        return False, msg or f"office_win.ps1 termino con codigo {proc.returncode}"
    return True, proc.stdout.strip()


def find_libreoffice() -> str | None:
    return shutil.which("soffice") or shutil.which("libreoffice")


def temp_copy_path(path: str) -> str:
    """Ruta temporal determinista con hash de la ruta absoluta para evitar colisiones."""
    abs_path = os.path.abspath(path)
    digest = hashlib.sha256(abs_path.encode("utf-8")).hexdigest()[:8]
    tmpdir = os.path.join(tempfile.gettempdir(), "race_control_office")
    os.makedirs(tmpdir, exist_ok=True)
    return os.path.join(tmpdir, f"{digest}_{os.path.basename(abs_path)}")


def render_pdf(path: str, outdir: str) -> tuple[bool, str]:
    os.makedirs(outdir, exist_ok=True)
    if path.lower().endswith(".pdf"):
        return True, f"PDF listo para inspeccion visual pagina por pagina: {path}"
    base = os.path.splitext(os.path.basename(path))[0]
    pdf = os.path.join(outdir, base + ".pdf")
    ok, msg = run_office_win("pdf", path, pdf)
    if ok and os.path.exists(pdf):
        match = re.search(r"PAGINAS=(\S+)", msg)
        paginas = match.group(1) if match and match.group(1) != "?" else "ver en PDF"
        return True, f"PDF (Microsoft Office): {pdf} · paginas: {paginas}"
    soffice = find_libreoffice()
    if soffice:
        try:
            proc = subprocess.run(
                [soffice, "--headless", "--convert-to", "pdf", "--outdir", outdir, path],
                capture_output=True,
                text=True,
                timeout=180,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return False, "LibreOffice no respondio en 3 minutos"
        if os.path.exists(pdf):
            return True, f"PDF (LibreOffice): {pdf}"
        msg += f" · LibreOffice fallo: {(proc.stderr or proc.stdout).strip()[:200]}"
    return False, f"No se pudo exportar a PDF: {msg}"


def recalcular_xlsx(path: str) -> tuple[str | None, str]:
    copia = temp_copy_path(path)
    shutil.copy2(path, copia)
    ok, msg = run_office_win("recalcular", copia)
    if ok:
        return copia, f"Valores recalculados con Excel COM sobre copia aislada ({copia})"
    soffice = find_libreoffice()
    if soffice:
        outdir = os.path.dirname(copia)
        recalc_dir = os.path.join(outdir, "lo_" + os.path.basename(copia).split("_", 1)[0])
        os.makedirs(recalc_dir, exist_ok=True)
        try:
            proc = subprocess.run(
                [soffice, "--headless", "--convert-to", "xlsx", "--outdir", recalc_dir, copia],
                capture_output=True,
                text=True,
                timeout=180,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return None, "LibreOffice no respondio al recalcular"
        out_file = os.path.join(recalc_dir, os.path.basename(copia))
        if os.path.exists(out_file):
            return out_file, f"Valores recalculados con LibreOffice sobre copia aislada ({out_file})"
        msg += f" · LibreOffice fallo: {(proc.stderr or proc.stdout).strip()[:200]}"
    return None, msg


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("archivo")
    parser.add_argument("--render", metavar="DIR")
    parser.add_argument("--recalcular", action="store_true")
    parser.add_argument("--texto", action="store_true")
    parser.add_argument("--prohibido", action="append", default=None)
    parser.add_argument("--idioma", default=None)
    args = parser.parse_args()

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    prohibidos = args.prohibido or []
    path = args.archivo
    ext = os.path.splitext(path)[1].lower()
    alertas: list[str] = []

    print(f"# Verificación Office (Race Control): {path}")
    if not os.path.exists(path):
        print("ALERTA: el archivo no existe")
        return 1

    if ext in (".docx", ".pptx", ".xlsx") and not zipfile.is_zipfile(path):
        print("\n## ALERTAS\n- [!] El archivo no es un paquete Office valido (ZIP corrupto o extension incorrecta)")
        return 1

    if ext in (".docx", ".pptx", ".xlsx"):
        with zipfile.ZipFile(path) as zf:
            meta = core_props(zf)
            if ext == ".docx":
                langs, struct, texts, extra = docx_info(zf)
            elif ext == ".pptx":
                langs, struct, texts, extra = pptx_info(zf)
        if ext == ".xlsx":
            origen_valores = path
            if args.recalcular:
                copia, msg = recalcular_xlsx(path)
                print(f"\n## Recálculo\n- {msg}")
                if copia:
                    origen_valores = copia
                else:
                    alertas.append(
                        f"No se pudo recalcular ({msg}): criterios sobre valores calculados quedan NO VERIFICABLE salvo calculo independiente"
                    )
            langs, struct, texts, extra = xlsx_info(origen_valores)
        if args.recalcular and ext != ".xlsx":
            alertas.append("--recalcular solo aplica a XLSX; se ignoro")

        print("\n## Metadatos")
        for k, v in meta.items():
            print(f"- {k}: {v}")
        anio = str(datetime.date.today().year)
        if meta.get("creado") and not meta["creado"].startswith(anio):
            alertas.append(f"Fecha de creacion en metadatos = {meta['creado'][:10]} (distinta de {anio}; posible plantilla antigua)")
        if not meta.get("idioma"):
            alertas.append("core.xml sin dc:language")

        print("\n## Estructura")
        for k, v in struct.items():
            print(f"- {k}: {v}")
        if ext == ".xlsx":
            if struct.get("celdas_con_error", 0):
                alertas.append(f"XLSX contiene {struct['celdas_con_error']} celda(s) con error")
            if struct.get("formulas_sin_valor_cacheado", 0):
                alertas.append(f"XLSX contiene {struct['formulas_sin_valor_cacheado']} formula(s) sin valor cacheado")

        if ext in (".docx", ".pptx"):
            print("\n## Idiomas XML")
            if langs:
                for lang_code, count in langs.most_common():
                    print(f"- {lang_code}: {count}")
                    if args.idioma and lang_code.lower() != args.idioma.lower():
                        alertas.append(f"Idioma XML inesperado: {lang_code} ({count}) != {args.idioma}")
            else:
                print("- (sin etiquetas de idioma)")

        todo = "\n".join(texts + extra)
        print("\n## Contenido y marcas")
        if not prohibidos:
            print("- Texto prohibido: no especificado (usa --prohibido)")
        for term in prohibidos:
            hits = len(re.findall(re.escape(term), todo, re.IGNORECASE))
            print(f"- '{term}': {hits} aparicion(es)")
            if hits:
                alertas.append(f"Texto prohibido '{term}' aparece {hits} vez/veces")
        years = Counter(YEAR_RE.findall(todo))
        print(f"- Anos mencionados: {dict(years) if years else 'ninguno'}")

        if args.texto:
            print("\n## Texto extraído")
            for item in texts:
                print(item)
            for item in extra:
                if item.strip():
                    print(f"[Notas/encabezados] {item.strip()}")
    elif ext != ".pdf":
        print(f"Tipo {ext} no soportado; consulta references/verificacion-por-tipo.md")
        alertas.append(f"Tipo {ext} no soportado por este script")
    elif not args.render:
        alertas.append("PDF: inspecciona visualmente el archivo (ver references/verificacion-por-tipo.md §4)")

    if args.render:
        print("\n## Render")
        ok, msg = render_pdf(path, args.render)
        print("- " + msg)
        if not ok:
            alertas.append("Sin render PDF: criterios visuales quedan NO VERIFICABLE salvo revision humana")

    print("\n## ALERTAS")
    if alertas:
        for alerta in alertas:
            print(f"- [!] {alerta}")
    else:
        print("- ninguna")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
