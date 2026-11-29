#!/usr/bin/env python3
"""Build the report (HTML -> PDF) and the Excel workbook from data/, and refresh the README counts.

Usage:
    py -3.10 build/build.py [--out DIR] [--no-pdf] [--skeleton]

Validates first and stops on any error. PDF uses headless Chrome/Edge (set CHROME=path if needed);
without a browser the HTML and workbook are still written.
"""
from __future__ import annotations

import argparse
import datetime
import os
import subprocess
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup, escape
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core  # noqa: E402
import validate  # noqa: E402

LABEL = "Fictional organisation. Portfolio exercise. Not a certification audit."
CHROME_CANDIDATES = [
    os.environ.get("CHROME"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
]


# ---------------- README ----------------
def update_readme(c: dict, readme: Path = core.ROOT / "README.md") -> bool:
    text = readme.read_text(encoding="utf-8")
    block = core.readme_counts_block(text)
    if block is None:
        raise SystemExit("README.md has no counts block markers")
    new = text.replace(block, core.counts_markdown(c))
    if new != text:
        readme.write_text(new, encoding="utf-8", newline="\n")
        return True
    return False


# ---------------- HTML / PDF ----------------
# Same colours as the severity pills in report.html.j2.
LEVEL_FILL = {"Critical": "#b3123a", "High": "#d9534f", "Medium": "#c98f00", "Low": "#5a9bd4"}


def maturity_rows(data: dict) -> list[tuple[str, float, int]]:
    """Average maturity per Annex A theme and for clauses 4-10 (label, average, item count)."""
    rows = []
    for num, (name, _) in core.THEMES.items():
        xs = [c["maturity"] for c in data["controls"]
              if c["theme"] == name and c.get("applicable") is not False and core.is_int(c.get("maturity"))]
        if xs:
            rows.append((f"Theme {num} {name}", sum(xs) / len(xs), len(xs)))
    xs = [c["maturity"] for c in data["clauses"] if core.is_int(c.get("maturity"))]
    if xs:
        rows.append(("Clauses 4-10", sum(xs) / len(xs), len(xs)))
    return rows


def maturity_chart_svg(rows: list[tuple[str, float, int]]) -> str:
    """Horizontal bars of average maturity (0-5) with the target of 3 marked. Inline SVG."""
    lw, bw, bh, gap, top = 170, 300, 18, 10, 18
    unit = bw / 5
    h = top + len(rows) * (bh + gap) + 24
    parts = []
    for i, (label, avg, n) in enumerate(rows):
        y = top + i * (bh + gap)
        parts.append(f'<text x="{lw - 8}" y="{y + bh - 5}" text-anchor="end" class="ml">{escape(label)} ({n})</text>'
                     f'<rect x="{lw}" y="{y}" width="{bw}" height="{bh}" fill="#eef1f5"/>'
                     f'<rect x="{lw}" y="{y}" width="{avg * unit:.1f}" height="{bh}" fill="#1f3a5f"/>'
                     f'<text x="{lw + avg * unit + 6:.1f}" y="{y + bh - 5}" class="mv">{avg:.1f}</text>')
    tx = lw + core.DEFAULT_TARGET * unit
    parts.append(f'<line x1="{tx}" y1="{top - 6}" x2="{tx}" y2="{h - 18}" stroke="#b3123a" stroke-dasharray="4 3"/>'
                 f'<text x="{tx}" y="{top - 8}" text-anchor="middle" class="mt">target {core.DEFAULT_TARGET}</text>')
    for v in range(6):
        parts.append(f'<text x="{lw + v * unit}" y="{h - 4}" text-anchor="middle" class="ml">{v}</text>')
    w = lw + bw + 40
    return Markup(f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Average maturity by area">'
                  '<style>.ml{font:10px sans-serif;fill:#444}.mv{font:700 10px sans-serif;fill:#1f3a5f}'
                  '.mt{font:700 9px sans-serif;fill:#b3123a}</style>' + "".join(parts) + "</svg>")


def heatmap_svg(risks: list[dict], lk: str, ik: str, title: str) -> str:
    """5x5 likelihood x impact grid with the number of risks in each cell. Inline SVG, no plotting library."""
    cell, pad = 46, 34
    counts = {}
    for r in risks:
        if core.is_int(r.get(lk)) and core.is_int(r.get(ik)):
            counts[(r[lk], r[ik])] = counts.get((r[lk], r[ik]), 0) + 1
    parts = [f'<text x="{pad + 2.5 * cell}" y="14" text-anchor="middle" class="ht">{escape(title)}</text>']
    for li in range(1, 6):
        for im in range(1, 6):
            x, y = pad + (im - 1) * cell, 22 + (5 - li) * cell
            n = counts.get((li, im), 0)
            parts.append(f'<rect x="{x}" y="{y}" width="{cell - 2}" height="{cell - 2}" rx="3" '
                         f'fill="{LEVEL_FILL[core.risk_level(li * im)]}" fill-opacity="{0.95 if n else 0.25}"/>')
            if n:
                parts.append(f'<text x="{x + cell / 2 - 1}" y="{y + cell / 2 + 5}" text-anchor="middle" class="hn">{n}</text>')
        parts.append(f'<text x="{pad - 8}" y="{22 + (5 - li) * cell + cell / 2 + 4}" text-anchor="end" class="hl">{li}</text>')
    for im in range(1, 6):
        parts.append(f'<text x="{pad + (im - 1) * cell + cell / 2 - 1}" y="{22 + 5 * cell + 14}" text-anchor="middle" class="hl">{im}</text>')
    w, h = pad + 5 * cell + 6, 22 + 5 * cell + 30
    parts.append(f'<text x="{pad + 2.5 * cell}" y="{h - 2}" text-anchor="middle" class="hl">Impact</text>')
    parts.append(f'<text x="10" y="{22 + 2.5 * cell}" text-anchor="middle" class="hl" '
                 f'transform="rotate(-90 10 {22 + 2.5 * cell})">Likelihood</text>')
    return Markup(f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">'
                  '<style>.ht{font:700 12px sans-serif;fill:#1f3a5f}.hn{font:700 14px sans-serif;fill:#fff}'
                  '.hl{font:10px sans-serif;fill:#555}</style>' + "".join(parts) + "</svg>")


def render_html(data: dict, c: dict) -> str:
    # autoescape=True unconditionally: the template is HTML but ends in .j2, which
    # select_autoescape would not recognise. Data text is never marked safe.
    env = Environment(loader=FileSystemLoader(str(HERE / "templates")), autoescape=True)
    env.filters["nl2br"] = lambda s: Markup("<br>").join(escape(s or "").splitlines())
    for x in data["controls"]:
        x["implemented"] = implemented(x)
    themes = [(num, name, [x for x in data["controls"] if x["theme"] == name])
              for num, (name, _) in core.THEMES.items()]
    rows = maturity_rows(data)
    summary = {
        "maturity_chart": maturity_chart_svg(rows),
        "top_risks": sorted(data["risks"], key=lambda r: (-(r.get("score") or 0), r.get("id", "")))[:10],
        "roles": {r["id"]: r["title"] for r in data["profile"].get("roles") or []},
        "target": core.DEFAULT_TARGET,
        "residual_high": [r for r in data["risks"] if r.get("residual_level") in ("High", "Critical")],
        "windows": {w: [i for i in data["roadmap"] if i.get("window") == w] for w in (30, 60, 90)},
    }
    heat = (heatmap_svg(data["risks"], "likelihood", "impact", "Inherent risk"),
            heatmap_svg(data["risks"], "residual_likelihood", "residual_impact", "Residual risk (after treatment)"))
    return env.get_template("report.html.j2").render(
        d=data, p=data["profile"], c=c, labels=core.COUNT_LABELS, themes=themes, label=LABEL, heat=heat, ex=summary,
        built=datetime.date.today().isoformat())


def find_chrome() -> str | None:
    return next((x for x in CHROME_CANDIDATES if x and Path(x).exists()), None)


def html_to_pdf(html_path: Path, pdf_path: Path) -> bool:
    chrome = find_chrome()
    if not chrome:
        print("No Chrome/Edge found; skipping PDF (set CHROME=path).", file=sys.stderr)
        return False
    try:
        r = subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                            f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
                           timeout=180, capture_output=True, text=True)
    except (subprocess.TimeoutExpired, OSError) as e:
        print(f"PDF step failed ({e}); HTML is written.", file=sys.stderr)
        return False
    if r.returncode != 0 or not pdf_path.exists():
        print(f"PDF step exit {r.returncode}; HTML is written.\n{r.stderr[-400:]}", file=sys.stderr)
        return False
    return True


# ---------------- Excel ----------------
HEAD_FILL = PatternFill("solid", fgColor="1F3A5F")
HEAD_FONT = Font(bold=True, color="FFFFFF")
WRAP = Alignment(wrap_text=True, vertical="top")


def cell(v):
    if isinstance(v, list):
        return ", ".join(str(x) for x in v)
    if isinstance(v, bool):
        return "Yes" if v else "No"
    return v


def sheet(wb: Workbook, title: str, header: list[str], rows: list[list], widths: list[int]):
    ws = wb.create_sheet(title)
    ws.append(header)
    for col, w in enumerate(widths, 1):
        ws.cell(1, col).fill, ws.cell(1, col).font = HEAD_FILL, HEAD_FONT
        ws.column_dimensions[ws.cell(1, col).column_letter].width = w
    for r in rows:
        ws.append([cell(v) for v in r])
    for row in ws.iter_rows(min_row=2):
        for x in row:
            x.alignment = WRAP
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    return ws


def implemented(x: dict) -> str | None:
    """SoA status: Yes at or above target, Partly at maturity 2, No below that."""
    if x.get("shortfall") is None:
        return None
    return "Yes" if x["shortfall"] <= 0 else ("Partly" if x["maturity"] == 2 else "No")


def build_xlsx(data: dict, c: dict, path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Cover"
    p = data["profile"]
    ws.append(["Acme Corp (fictional): ISO/IEC 27001:2022 and DPDP Act gap assessment"])
    ws["A1"].font = Font(bold=True, size=14)
    ws.append([LABEL])
    ws["A2"].font = Font(bold=True, color="B3123A")
    ws.append([f"Built {datetime.date.today().isoformat()} from the data files in this repository. "
               "Scores, severities and counts are computed, not typed."])
    ws.append([])
    ws.append(["Measure", "Count"])
    for k, v in c.items():
        ws.append([core.COUNT_LABELS[k], v])
    ws.column_dimensions["A"].width = 60
    ws.column_dimensions["B"].width = 12

    ctl = data["controls"]
    sheet(wb, "Clauses", ["Clause", "Title", "Current state", "Basis", "Gap", "Evidence expected",
                          "Maturity", "Target", "Severity", "Owner"],
          [[x["id"], x["title"], x.get("current_state"), x.get("basis"), x.get("gap"),
            x.get("evidence_expected"), x.get("maturity"), x["target_eff"], x.get("severity"), x.get("owner")]
           for x in data["clauses"]],
          [8, 32, 50, 16, 40, 40, 9, 8, 10, 18])
    sheet(wb, "Annex A", ["Control", "Theme", "Title", "Applicable", "Current state", "Basis", "Gap",
                          "Evidence expected", "Maturity", "Target", "Legal driver", "Severity", "Owner"],
          [[x["id"], x["theme"], x["title"], x.get("applicable"), x.get("current_state"), x.get("basis"),
            x.get("gap"), x.get("evidence_expected"), x.get("maturity"), x["target_eff"],
            x["legal_driver"], x.get("severity"), x.get("owner")] for x in ctl],
          [8, 14, 32, 10, 50, 16, 40, 40, 9, 8, 10, 10, 18])
    sheet(wb, "SoA", ["Control", "Title", "Applicable", "Justification", "Implemented",
                      "Maturity / target"],
          [[x["id"], x["title"], x.get("applicable"), x.get("justification"), implemented(x),
            None if x.get("maturity") is None else f'{x["maturity"]} / {x["target_eff"]}'] for x in ctl],
          [8, 36, 10, 70, 12, 12])
    sheet(wb, "Risks", ["Risk", "Title", "Assets", "Threat", "Vulnerability", "Source", "Basis", "L", "I",
                        "Impact rationale", "Score", "Level", "Owner", "Treatment", "Retain rationale", "Controls",
                        "Plan", "Residual L", "Residual I", "Residual score", "Residual level",
                        "Residual acceptance needed"],
          [[r.get("id"), r.get("title"), r.get("assets"), r.get("threat"), r.get("vulnerability"),
            r.get("source"), r.get("basis"), r.get("likelihood"), r.get("impact"), r.get("impact_rationale"),
            r.get("score"), r.get("level"), r.get("owner"), r.get("treatment"), r.get("retain_rationale"),
            r.get("controls"), r.get("plan"), r.get("residual_likelihood"), r.get("residual_impact"),
            r.get("residual_score"), r.get("residual_level"), r.get("acceptance")] for r in data["risks"]],
          [7, 28, 12, 30, 30, 9, 14, 5, 5, 30, 7, 9, 16, 10, 24, 14, 40, 6, 6, 8, 9, 22])
    sheet(wb, "DPDP", ["ID", "Obligation", "Citation", "Commencement", "Applies if", "Status", "Verified on",
                       "Source", "Acme gap", "Basis", "Controls", "Note"],
          [[o.get("id"), o.get("obligation"), o.get("citation"), cell(o.get("commencement")),
            o.get("applies_if"), o.get("status"), str(o.get("verified_on") or ""), o.get("source_url"),
            o.get("acme_gap"), o.get("basis"), o.get("controls"), o.get("note")] for o in data["dpdp"]],
          [7, 40, 18, 14, 18, 11, 11, 30, 40, 14, 14, 40])
    sheet(wb, "Roadmap", ["ID", "Window (days)", "Action", "Owner", "Addresses"],
          [[i.get("id"), i.get("window"), i.get("action"), i.get("owner"), i.get("addresses")]
           for i in data["roadmap"]], [8, 12, 60, 18, 24])
    sheet(wb, "TPRM", ["Section", "Title", "Controls", "Question", "Text", "Evidence requested", "Weight", "Tiers",
                       "Applies only to"],
          [[s.get("id"), s.get("title"), s.get("controls"), q.get("id"), q.get("text"), q.get("evidence"),
            q.get("weight"), q.get("tiers"), q.get("applies_to")] for s in data["tprm"] for q in s.get("questions") or []],
          [8, 24, 14, 8, 60, 40, 8, 20, 16])
    meta = data.get("tprm_meta") or {}
    sheet(wb, "TPRM scoring", ["Item", "Rule (proposal)"],
          [[k, v] for k, v in (meta.get("scoring") or {}).items()]
          + [[f"Tier: {t}", ", ".join(vs or [])] for t, vs in (meta.get("vendor_tiers") or {}).items()],
          [22, 110])
    sheet(wb, "Profile facts", ["ID", "Area", "Fact"],
          [[f["id"], f["area"], f["text"]] for f in p.get("facts") or []], [8, 12, 110])
    sheet(wb, "Legal register", ["ID", "Instrument", "Citation", "Applies", "In force", "Verified on", "Source"],
          [[le["id"], le["instrument"], le["citation"], le["applies"], le["in_force"], str(le["verified_on"]),
            le["source_url"]] for le in p.get("legal") or []], [6, 40, 40, 9, 50, 11, 40])
    wb.save(path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(core.ROOT / "out"))
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--skeleton", action="store_true", help="allow unassessed items (see validate.py)")
    a = ap.parse_args()

    data = core.enrich(core.load())
    # Validate before touching the README, so a failed build never writes counts from bad data.
    errors = [e for e in validate.validate(data, a.skeleton) if not e.startswith("README.md")]
    if errors:
        print(f"Validation failed ({len(errors)}):\n  " + "\n  ".join(errors))
        sys.exit(1)
    c = core.counts(data)
    if update_readme(c):
        print("README counts block updated")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    html_path = out / "report.html"
    html_path.write_text(render_html(data, c), encoding="utf-8")
    print(f"HTML  -> {html_path}")
    build_xlsx(data, c, out / "workbook.xlsx")
    print(f"XLSX  -> {out / 'workbook.xlsx'}")
    if not a.no_pdf and html_to_pdf(html_path, out / "report.pdf"):
        print(f"PDF   -> {out / 'report.pdf'}")


if __name__ == "__main__":
    main()
