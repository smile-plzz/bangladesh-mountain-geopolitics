"""Export the integrated paper (ARS Stage 5).

Usage:  python scripts/export_publication.py
Needs:  pip install pypandoc_binary openpyxl ; Microsoft Edge or Chrome (headless PDF print).

Inputs:  publications/final-edition/*.md (every Markdown file there is exported)
Outputs: publications/final-edition/out/<name>.docx / .html / .pdf
         database/exports/evidence_database.xlsx (all tables of database/mountains.db)
"""
import glob
import os
import sqlite3
import subprocess

import openpyxl
import pypandoc
from openpyxl.styles import Font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "publications", "final-edition")
OUT = os.path.join(SRC, "out")
BROWSER = next((p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                            r"C:\Program Files\Google\Chrome\Application\chrome.exe"] if os.path.exists(p)), None)
CSS = """body{font-family:Georgia,'Times New Roman',serif;max-width:46em;margin:2em auto;line-height:1.5;color:#191919;font-size:11pt}
h1,h2,h3,h4{font-family:Arial,Helvetica,sans-serif;color:#191919}h2{border-bottom:1px solid #ccc;padding-bottom:.2em;margin-top:1.8em}
table{border-collapse:collapse;font-size:8.5pt;margin:1em 0;width:100%}th,td{border:1px solid #ccc;padding:3px 5px;vertical-align:top}
th{background:#f2f2f2}code{font-size:8.5pt}blockquote{color:#444;border-left:3px solid #ccc;margin-left:0;padding-left:1em}
@page{size:A4;margin:18mm}"""


def export(path):
    name = os.path.splitext(os.path.basename(path))[0]
    base = os.path.join(OUT, name)
    title = open(path, encoding="utf-8").readline().lstrip("# ").strip() or name
    pypandoc.convert_file(path, "docx", outputfile=base + ".docx", extra_args=["--toc", "--metadata", f"title={title}"])
    css = os.path.join(OUT, "paper.css")
    with open(css, "w", encoding="utf-8") as f:
        f.write(CSS)
    pypandoc.convert_file(path, "html", outputfile=base + ".html",
                          extra_args=["-s", "--toc", "--embed-resources", "--css", css, "--metadata", f"pagetitle={title}"])
    if BROWSER:
        subprocess.run([BROWSER, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={base}.pdf", "file:///" + (base + ".html").replace("\\", "/")],
                       check=False, timeout=240, capture_output=True)
    return [p for p in (base + e for e in (".docx", ".html", ".pdf")) if os.path.exists(p)]


def xlsx():
    con = sqlite3.connect(os.path.join(ROOT, "database", "mountains.db"))
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    for t in tables:
        cur = con.execute(f"SELECT * FROM {t}")
        ws = wb.create_sheet(t[:31])
        ws.append([d[0] for d in cur.description])
        for c in ws[1]:
            c.font = Font(bold=True)
        for row in cur:
            ws.append([v if not isinstance(v, str) else v[:32000] for v in row])
        ws.freeze_panes = "A2"
    out = os.path.join(ROOT, "database", "exports", "evidence_database.xlsx")
    wb.save(out)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(SRC, "*.md"))):
        print(os.path.basename(p), export(p))
    print(xlsx())
