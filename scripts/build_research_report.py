#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_research_report.py — Render structured industry and corporate financial research into a .docx report.

Usage:
  # Build a report from a JSON specification
  python build_research_report.py report.json -o research_report.docx

  # Generate a blank report template (all section headings with placeholder prompts)
  python build_research_report.py --blank -o research_template.docx

The JSON specification is described by BLANK_SPEC at the bottom of this file.
Risk levels use High / Medium / Low and are colour-coded red / amber / green.
Latin text uses Calibri; CJK text, if any, falls back to Microsoft YaHei.

Author: QIAN QIAN (Alfred)
"""
import argparse
import json
import sys

# ----------------------------------------------------------------------------
# Dependencies are declared in requirements.txt. The script fails fast with a
# clear message instead of silently modifying the Python environment.
# ----------------------------------------------------------------------------
try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError as _exc:
    raise SystemExit(
        f"[Missing dependency] {_exc}\n"
        "Install the required packages first:\n"
        "  pip install -r requirements.txt\n"
        "This script intentionally does not modify the Python environment by itself."
    )

LATIN_FONT = "Calibri"
CJK_FONT = "Microsoft YaHei"
RISK_COLORS = {"High": "F4CCCC", "Medium": "FCE5CD", "Low": "D9EAD3"}  # light red / amber / green
RISK_TEXT = {"High": RGBColor(0xC0, 0x00, 0x00),
             "Medium": RGBColor(0xB4, 0x5F, 0x06),
             "Low": RGBColor(0x38, 0x76, 0x1D)}

# Risk-level normalisation: accept case variants and common synonyms
_LEVEL_ALIASES = {
    "high": "High", "h": "High", "severe": "High", "critical": "High",
    "medium": "Medium", "mid": "Medium", "m": "Medium", "moderate": "Medium",
    "low": "Low", "l": "Low", "minor": "Low",
}


def normalize_level(raw):
    """Normalise any level spelling to High / Medium / Low; on failure return the
    original value with a warning (rendering continues)."""
    if raw is None:
        return "Medium"
    key = str(raw).strip().lower()
    if key in _LEVEL_ALIASES:
        return _LEVEL_ALIASES[key]
    raw_s = str(raw).strip()
    if raw_s in RISK_COLORS:
        return raw_s
    print(f"[WARN] Unrecognised risk level '{raw}'; rendering without colour "
          f"(expected High / Medium / Low)")
    return raw_s


# Block types supported in section bodies (used by entry validation)
BLOCK_TYPES = {'paragraph', 'heading', 'bullet', 'table', 'risk', 'risk_list',
               'scorecard', 'image', 'spacer'}


# ----------------------------------------------------------------------------
# Font and style helpers
# ----------------------------------------------------------------------------
def set_run_font(run, size=10.5, bold=None, color=None, italic=None):
    run.font.name = LATIN_FONT
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), CJK_FONT)
    rFonts.set(qn('w:ascii'), LATIN_FONT)
    rFonts.set(qn('w:hAnsi'), LATIN_FONT)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color


def shade_cell(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_fill)
    tcPr.append(shd)


def add_inline(paragraph, text, base_size=10.5, base_bold=False, base_italic=False):
    """Lightweight inline renderer supporting **bold** and line breaks."""
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part == '':
            continue
        run = paragraph.add_run(part)
        is_bold = base_bold or (i % 2 == 1)
        set_run_font(run, size=base_size, bold=is_bold, italic=base_italic)


def add_heading(doc, text, level=1):
    h = doc.add_heading(level=level)
    add_inline(h, text)
    for run in h.runs:
        set_run_font(run, size=16 - level * 1.5, bold=True)
    return h


def add_paragraph(doc, text, size=10.5, bold=False, italic=False):
    p = doc.add_paragraph()
    add_inline(p, text, base_size=size, base_bold=bold, base_italic=italic)
    return p


def add_bullet(doc, text, size=10.5):
    p = doc.add_paragraph(style='List Bullet')
    add_inline(p, text, base_size=size)
    return p


def _pad_row(row, ncols):
    """Align a row to ncols: pad short rows, truncate long ones to avoid
    IndexError or silent column drift."""
    row = list(row)
    if len(row) < ncols:
        return row + [''] * (ncols - len(row))
    return row[:ncols]


def add_table(doc, headers, rows, col_widths=None, header_fill='1F4E79'):
    headers = list(headers)
    ncols = len(headers)
    table = doc.add_table(rows=1, cols=ncols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, htext in enumerate(headers):
        hdr[i].text = ''
        run = hdr[i].paragraphs[0].add_run(htext)
        set_run_font(run, size=10, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade_cell(hdr[i], header_fill)
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(_pad_row(row, ncols)):
            cells[i].text = ''
            run = cells[i].paragraphs[0].add_run(str(val))
            set_run_font(run, size=9.5)
    if col_widths:
        # Pin the layout: without autofit=False + a synchronised tblGrid,
        # Word/WPS/LibreOffice ignore col_widths and render equal-width columns.
        col_widths = list(col_widths[:ncols])
        table.autofit = False
        tbl = table._tbl
        grid = tbl.find(qn('w:tblGrid'))
        if grid is not None:
            for i, gc in enumerate(grid.findall(qn('w:gridCol'))[:ncols]):
                gc.set(qn('w:w'), str(int(col_widths[i] * 1440)))
        for i, w in enumerate(col_widths):
            for r in table.rows:
                r.cells[i].width = Inches(w)
    return table


def add_risk_table(doc, risks):
    """risks: list of dict(level, probability, area, observation, impact, mitigation)"""
    headers = ['Level', 'Probability', 'Area', 'Observation', 'Quantified impact', 'Mitigation']
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, htext in enumerate(headers):
        hdr[i].text = ''
        run = hdr[i].paragraphs[0].add_run(htext)
        set_run_font(run, size=10, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade_cell(hdr[i], '1F4E79')
    for r in risks:
        level = normalize_level(r.get('level', 'Medium'))
        cells = table.add_row().cells
        vals = [
            level,
            r.get('probability', ''),
            r.get('area', ''),
            r.get('observation', ''),
            r.get('impact', ''),
            r.get('mitigation', r.get('recommendation', '')),
        ]
        for i, val in enumerate(_pad_row(vals, len(headers))):
            cells[i].text = ''
            run = cells[i].paragraphs[0].add_run(str(val))
            set_run_font(run, size=9.5)
        if level in RISK_COLORS:
            shade_cell(cells[0], RISK_COLORS[level])
            set_run_font(cells[0].paragraphs[0].runs[0], size=9.5, bold=True,
                         color=RISK_TEXT.get(level))
    return table


def add_scorecard(doc, rows, headers=None):
    """Manipulation-risk scorecard: a multi-row table whose severity column is
    colour-coded. rows: list[list]; default headers are Technique / Red flag /
    Evidence / Severity / Overstated profit / Recommended adjustment."""
    if headers is None:
        headers = ['Technique', 'Red flag', 'Evidence', 'Severity',
                   'Overstated profit', 'Recommended adjustment']
    table = add_table(doc, headers, rows)
    sev_idx = 3  # severity column
    for r_idx, row in enumerate(rows, start=1):  # row 0 is the header
        if sev_idx >= len(headers):
            break
        cell = table.rows[r_idx].cells[sev_idx]
        sev = normalize_level(row[sev_idx] if sev_idx < len(row) else '')
        if sev in RISK_COLORS:
            shade_cell(cell, RISK_COLORS[sev])
            for p in cell.paragraphs:
                for run in p.runs:
                    set_run_font(run, size=9.5, bold=True, color=RISK_TEXT.get(sev))
    return table


def add_image(doc, path, width_cm=14.0, caption=None):
    """Embed a PNG/image with width controlled in centimetres and capped at 16 cm."""
    import os
    if not path or not os.path.exists(path):
        add_paragraph(doc, f'[Image missing: {path}]', size=9.5, italic=True)
        print(f"[WARN] Image not found; inserted placeholder: {path}")
        return
    width_cm = min(float(width_cm), 16.0)
    from docx.shared import Cm
    doc.add_picture(path, width=Cm(width_cm))
    if caption:
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_run_font(cap.add_run(caption), size=9, italic=True,
                     color=RGBColor(0x80, 0x80, 0x80))


# ----------------------------------------------------------------------------
# Entry validation
# ----------------------------------------------------------------------------
def validate_spec(spec):
    """Validate the report.json structure: cover/sections, block-type whitelist,
    unique section ids. Returns a list of errors; a non-empty list aborts."""
    errors = []
    if not isinstance(spec, dict):
        return ['Top level must be a JSON object']
    sections = spec.get('sections', [])
    if not isinstance(sections, list):
        errors.append('sections must be an array')
        sections = []
    seen_ids = {}
    for idx, sec in enumerate(sections):
        if not isinstance(sec, dict):
            errors.append(f'sections[{idx}] must be an object')
            continue
        sid = sec.get('id', '')
        if sid in seen_ids:
            errors.append(f'duplicate section id "{sid}" (sections {seen_ids[sid]} and {idx})')
        else:
            seen_ids[sid] = idx
        for bidx, block in enumerate(sec.get('blocks', [])):
            if not isinstance(block, dict):
                errors.append(f'sections[{idx}].blocks[{bidx}] must be an object')
                continue
            btype = block.get('type', 'paragraph')
            if btype not in BLOCK_TYPES:
                errors.append(f'sections[{idx}].blocks[{bidx}] unknown block.type: "{btype}"')
    for aidx, app in enumerate(spec.get('appendix', [])):
        if not isinstance(app, dict):
            errors.append(f'appendix[{aidx}] must be an object')
            continue
        for bidx, block in enumerate(app.get('blocks', [])):
            btype = block.get('type', 'paragraph') if isinstance(block, dict) else ''
            if btype not in BLOCK_TYPES:
                errors.append(f'appendix[{aidx}].blocks[{bidx}] unknown block.type: "{btype}"')
    return errors


# ----------------------------------------------------------------------------
# Section rendering
# ----------------------------------------------------------------------------
def render_block(doc, block):
    btype = block.get('type', 'paragraph')
    if btype == 'paragraph':
        add_paragraph(doc, block.get('text', ''), size=block.get('size', 10.5),
                      bold=block.get('bold', False))
    elif btype == 'heading':
        add_heading(doc, block.get('text', ''), level=block.get('level', 3))
    elif btype == 'bullet':
        add_bullet(doc, block.get('text', ''))
    elif btype == 'table':
        add_table(doc, block.get('headers', []), block.get('rows', []),
                  col_widths=block.get('col_widths'))
    elif btype == 'risk':
        # Legacy single-risk block: kept for backward compatibility. Multiple
        # consecutive risk blocks repeat the header; use `risk_list` instead.
        add_risk_table(doc, [block])
    elif btype == 'risk_list':
        # One table for the whole risk register — one header, colour-coded rows.
        # Accept `risks` as the canonical key and `items` as an alias.
        add_risk_table(doc, block.get('risks', block.get('items', [])))
    elif btype == 'scorecard':
        add_scorecard(doc, block.get('rows', []), headers=block.get('headers'))
    elif btype == 'image':
        add_image(doc, block.get('path', ''), width_cm=block.get('width_cm', 14.0),
                  caption=block.get('caption'))
    elif btype == 'spacer':
        doc.add_paragraph()
    else:
        print(f"[WARN] Skipping unknown block.type: {btype}")


def render_section(doc, sec):
    sid = sec.get('id', '')
    add_heading(doc, f"{sid}. {sec.get('heading','')}".strip(), level=1)
    for block in sec.get('blocks', []):
        render_block(doc, block)


def build_from_spec(spec):
    doc = Document()
    style = doc.styles['Normal']
    style.font.name = LATIN_FONT
    style.element.rPr.rFonts.set(qn('w:eastAsia'), CJK_FONT)

    cover = spec.get('cover', {})
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    trun = title.add_run('Industry & Corporate Financial Research Report')
    set_run_font(trun, size=22, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    srun = sub.add_run('(Corporate and Transaction Perspective)')
    set_run_font(srun, size=13, bold=True)

    doc.add_paragraph()
    cover_rows = [
        ('Target', cover.get('target', '')),
        ('Acquirer / Counterparty', cover.get('buyer', '')),
        ('Transaction type', cover.get('deal_type', '')),
        ('Report date', cover.get('date', '')),
        ('Confidentiality', cover.get('confidentiality', '')),
    ]
    add_table(doc, ['Item', 'Content'], cover_rows, col_widths=[1.6, 4.6])

    doc.add_page_break()

    if spec.get('executive_summary'):
        add_heading(doc, 'Executive Summary', level=1)
        add_paragraph(doc, spec['executive_summary'])
    if spec.get('red_flags'):
        add_paragraph(doc, 'Key Findings and Red Flags', bold=True)
        add_risk_table(doc, spec['red_flags'])

    for sec in spec.get('sections', []):
        render_section(doc, sec)

    for app in spec.get('appendix', []):
        render_section(doc, app)

    return doc


# ----------------------------------------------------------------------------
# Blank template
# ----------------------------------------------------------------------------
BLANK_SECTIONS = [
    ("1", "Executive Summary", ["Deal overview and purpose (private-market perspective)", "Core financial conclusions (revenue / profit / cash flow)", "Key findings and red flags (by risk level, with probability and quantified impact)", "Valuation and pricing implications (preliminary control-premium range)", "Key recommendations (proceed or not, price ceiling, deal structure, SPA protections)"]),
    ("2", "Industry and Market Investigation", ["PESTLE (woven into narrative; positive / negative / uncertain + cash-flow impact)", "SWOT reconciled with financial metrics", "Porter's Five Forces and industry profit-pool conclusion", "Industry cycle stage, value-chain position, entry barriers, policy impact", "Market size / growth / concentration; cross-market (A/H/US) valuation comparison"]),
    ("3", "Business Model, Product and Operating Quality", ["Business rules and differentiated positioning", "Forward chain and unit economics (CAC / LTV / gross margin)", "Reverse chain design and hidden liabilities (warranty / returns / compensation provisions)", "Core competitiveness and sustainability of moat", "Customer / supplier concentration and handover risk", "Management stability, key-person dependence, strategy execution"]),
    ("4", "Financial Performance Overview", ["3–5 year revenue / gross profit / earnings trends", "Revenue-source mix (customer / product / geography)", "Growth assessment"]),
    ("5", "Earnings Quality (QoE)", ["Normalisation schedule", "Adjusted EBITDA and sustainability; recognition compliance, cost matching, earnings-management room, unusual items"]),
    ("6", "Three-Statement Drill-Down", ["Balance sheet: asset quality, debt structure, cash reserves, goodwill share", "Income statement: revenue mix, gross / net margin trends, non-recurring items", "Cash-flow statement: operating / investing / financing health (OCF / net profit, cash runway)"]),
    ("7", "Balance-Sheet Review (Item by Item)", ["Assets: bank deposits / receivables and post-period collections / construction in progress", "Liabilities: aged payables / payroll and social insurance / secured borrowings / paid-in-capital defects", "Asset ownership and pledges"]),
    ("8", "Working Capital Analysis", ["Normalised NWC level and seasonality", "Receivable / payable / inventory turnover (DSO / DPO / DIO)", "Completion-date working-capital target (peg)"]),
    ("9", "Net Debt and Off-Balance-Sheet Liabilities", ["Net debt composition", "Off-balance-sheet liabilities and guarantees (including VAM / earn-out, operating leases)", "Subsequent events"]),
    ("10", "Cost and Expense Structure", ["Cost composition (materials–labour–overhead, fixed / variable)", "Expenses: administrative / selling, labour cost and subsidies, entertainment-expense matching", "Hidden costs (social-insurance top-ups, shareholder-loan interest, assumed subsidies)"]),
    ("11", "Financial Ratios and Benchmarking", ["Liquidity / solvency / efficiency / profitability (ROE / ROA / ROIC) / growth", "Peer cross-section plus own historical trend"]),
    ("12", "Cash-Flow Forecast (3–5 Year FCF)", ["Year-by-year cash-flow table (year / revenue / EBITDA / OCF / capex / FCF) is a mandatory deliverable", "Forecast assumptions and scenarios (base / upside / downside)", "Key-assumption risks and sensitivity starting points"]),
    ("13", "Financial-Manipulation Risk", ["Technique taxonomy (revenue / costs and expenses / balance sheet / cash flow / non-recurring items and related parties)", "Quantitative red-flag tests (threshold table, item by item)", "Verification procedures performed (confirmations / post-period collections / site visits / four-flow reconciliation / IT order-flow drill-down)", "Industry-specific hot spots", "Manipulation-risk scorecard (technique / red flag / evidence / severity / overstated profit / adjustment)"]),
    ("14", "Legal and Compliance Review", ["Material litigation and arbitration (or contingent liabilities, MAE impact)", "IP ownership (owned vs. licensed)", "Environmental and ESG compliance (historical contamination, off-balance-sheet remediation)", "Labour and employment (social insurance, non-compete, retention)", "Antitrust and foreign-investment review (merger filing, FIRR)", "Legacy M&A agreements (drag-along / tag-along, VAM, change of control)", "Data compliance and privacy"]),
    ("15", "Valuation Reasonableness", ["Comparable companies (recent same-sector transaction multiples + control premium)", "DCF (based on §12 forecast, WACC / terminal-growth sensitivity, ≥ 3×3 grid)", "Asset-based approach (net-asset floor)", "Three-method triangulation and control-premium range"]),
    ("16", "Hidden Risk Summary", ["Off-balance-sheet liabilities, related-party transactions, goodwill impairment, integration costs, tax compliance (risk register)"]),
    ("17", "Key Risks and Red Flags", ["Risk register (risk / level / probability / quantified impact / mitigation), including manipulation-risk output"]),
    ("18", "Investment Recommendation and Deal Impact", ["Control-premium range and price ceiling", "Deal structure (equity / asset, cash / share swap, earn-out, financing)", "SPA terms (R&W / indemnity / price adjustment / CP)", "Core risk responses and post-completion integration (PMI)"]),
]


def build_blank():
    doc = Document()
    style = doc.styles['Normal']
    style.font.name = LATIN_FONT
    style.element.rPr.rFonts.set(qn('w:eastAsia'), CJK_FONT)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    trun = title.add_run('Industry & Corporate Financial Research Report (Template)')
    set_run_font(trun, size=22, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run_font(sub.add_run('(Blank Template)'), size=13, bold=True)

    doc.add_paragraph()
    add_table(doc, ['Item', 'Content'], [
        ['Target', ''], ['Acquirer / Counterparty', ''], ['Transaction type', ''],
        ['Report date', ''], ['Confidentiality', ''],
    ], col_widths=[1.6, 4.6])
    doc.add_page_break()

    for sid, heading, subs in BLANK_SECTIONS:
        add_heading(doc, f"{sid}. {heading}", level=1)
        for s in subs:
            p = doc.add_paragraph()
            set_run_font(p.add_run(s), size=10.5, bold=True)
            note = doc.add_paragraph()
            set_run_font(note.add_run('(Enter analysis and supporting evidence here)'), size=9.5,
                         italic=True, color=RGBColor(0x80, 0x80, 0x80))

    doc.add_page_break()
    add_heading(doc, 'Appendix', level=1)
    for a in ['A. Data-Room File List', 'B. Financial-Ratio Benchmark Table',
              'C. Key Assumptions and Limitations']:
        p = doc.add_paragraph()
        set_run_font(p.add_run(a), size=10.5, bold=True)
        note = doc.add_paragraph()
        set_run_font(note.add_run('(Enter here)'), size=9.5, italic=True,
                     color=RGBColor(0x80, 0x80, 0x80))
    return doc


# ----------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description='Generate an industry and financial research report (.docx)')
    ap.add_argument('json', nargs='?', help='Path to the report-specification JSON file')
    ap.add_argument('-o', '--output', default='research_report.docx', help='Output .docx path')
    ap.add_argument('--blank', action='store_true', help='Generate a blank report template')
    args = ap.parse_args()

    if args.blank:
        doc = build_blank()
        doc.save(args.output)
        print(f'Blank template generated: {args.output}')
        return

    if not args.json:
        ap.error('Provide a JSON specification, or use --blank to generate a blank template')
    with open(args.json, 'r', encoding='utf-8') as f:
        spec = json.load(f)
    errors = validate_spec(spec)
    if errors:
        print('[Validation failed] report.json has the following issues:')
        for e in errors:
            print(f'  - {e}')
        sys.exit(1)
    doc = build_from_spec(spec)
    doc.save(args.output)
    print(f'Report generated: {args.output}')


if __name__ == '__main__':
    main()
