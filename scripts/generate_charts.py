#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_charts.py — Generate key industry and financial research charts (PNG) from a JSON specification.

Chart types:
  - revenue_profit   Revenue-cost bars + net-margin line (dual axis)
  - expense_ratios   Multi-line expense-ratio trends
  - balance_sheet    Total assets / liabilities bars + gearing line (dual axis)
  - waterfall        P&L waterfall bridge (revenue -> cost -> expense -> net profit)
  - dcf_sensitivity  DCF enterprise-value sensitivity heatmap (WACC x terminal growth g, base case boxed)

Usage:
  python generate_charts.py charts.json -o charts
  (charts.json structure is described below)

Dependencies: matplotlib and numpy. Install with `pip install -r requirements.txt`.
The script does not install anything by itself; a missing dependency raises a clear error.
Labels default to Chinese when a CJK font is available (Microsoft YaHei / SimHei / PingFang SC);
set `"lang": "en"` in the chart config to force English.  Use `"unit"` and `"precision"` in the
chart config to control axis labels and value formatting.  Bars display value labels on top.

Author: QIAN QIAN (Alfred)
"""
import argparse
import json
import os
import platform
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    import numpy as np
    _IMPORT_ERROR = None
except ImportError as _exc:
    _IMPORT_ERROR = _exc
    plt = None
    font_manager = None
    np = None

# Prefer a CJK-capable font when available; otherwise fall back to the default.
if _IMPORT_ERROR is None:
    for cand in ['Microsoft YaHei', 'SimHei', 'PingFang SC', 'Arial Unicode MS']:
        try:
            if any(cand.lower() in f.name.lower() for f in font_manager.fontManager.ttflist):
                plt.rcParams['font.sans-serif'] = [cand]
                break
        except Exception:
            continue
    plt.rcParams['axes.unicode_minus'] = False

C_BLUE = '#1F4E79'
C_ORANGE = '#E08A1E'
C_GREEN = '#38761D'
C_RED = '#C00000'
C_GREY = '#9AA0A6'

# Chinese (default) and English label sets.  The chart config field `lang` selects the set;
# `lang: "en"` forces English; any other value or absent defaults to Chinese when a CJK font is
# available, otherwise falls back to English.
_LABELS = {
    "revenue":   {"zh": "营收",          "en": "Revenue"},
    "cost":      {"zh": "营业成本",      "en": "Cost"},
    "net_margin":{"zh": "净利率 (%)",    "en": "Net margin (%)"},
    "amount":    {"zh": "金额",          "en": "Amount"},
    "assets":    {"zh": "资产总计",      "en": "Total assets"},
    "liabilities":{"zh": "负债总计",     "en": "Total liabilities"},
    "gearing":   {"zh": "资产负债率 (%)","en": "Gearing (%)"},
    "exp_ratio": {"zh": "费用率 (%)",    "en": "Expense ratio (%)"},
    "wacc":      {"zh": "加权平均资本成本","en": "WACC"},
    "tgr":       {"zh": "永续增长率 g",  "en": "Terminal growth g"},
    "dcf_title": {"zh": "DCF 企业价值敏感性", "en": "DCF enterprise-value sensitivity"},
}

def _label(key, cfg):
    """Return the localised label for *key*, respecting cfg['lang'] and font availability."""
    want_en = cfg.get('lang', '') == 'en'
    # If no CJK font is installed, force English regardless of lang setting.
    has_cjk = any(c in str(plt.rcParams.get('font.sans-serif', '')) for c in
                  ['Microsoft YaHei', 'SimHei', 'PingFang SC', 'Arial Unicode MS'])
    lang = 'en' if (want_en or not has_cjk) else 'zh'
    pair = _LABELS.get(key, {})
    return pair.get(lang, key)

def _unit_label(cfg, fallback_key='amount'):
    """Build axis label: base label + optional unit suffix in parentheses."""
    base = _label(fallback_key, cfg)
    unit = cfg.get('unit', '')
    return f"{base} ({unit})" if unit else base

def _style_ax(ax):
    """Remove top and right spines for a cleaner look."""
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

def _bar_labels(ax, bars, precision=0):
    """Add value labels on top of each bar, formatted to *precision* decimal places."""
    fmt = f"{{:,.{precision}f}}"
    for bar in bars:
        h = bar.get_height()
        if h != 0:
            ax.text(bar.get_x() + bar.get_width() / 2., h,
                    fmt.format(h), ha='center', va='bottom', fontsize=8)

def _slug(title, idx):
    s = ''.join(ch for ch in title if ch.isalnum() or ch in '-_')
    return f"{idx:02d}_{s}" if s else f"{idx:02d}_chart"


def _field(cfg, *names, default=None):
    """Return the first present key among aliases (supports both the documented
    field names and the native ones, so either spelling works)."""
    for name in names:
        if name in cfg:
            return cfg[name]
    if default is not None:
        return default
    raise KeyError(f"none of {names} found in chart config; keys present: {sorted(cfg.keys())}")


def chart_revenue_profit(cfg, ax):
    periods = _field(cfg, 'periods', 'years')
    rev = _field(cfg, 'revenue')
    cost = _field(cfg, 'cost')
    nm = cfg.get('net_margin', cfg.get('margin'))
    prec = cfg.get('precision', 0)
    x = range(len(periods))
    w = 0.38
    b1 = ax.bar([i - w/2 for i in x], rev, width=w, label=_label('revenue', cfg), color=C_BLUE)
    b2 = ax.bar([i + w/2 for i in x], cost, width=w, label=_label('cost', cfg), color=C_ORANGE)
    _bar_labels(ax, b1, prec)
    _bar_labels(ax, b2, prec)
    ax.set_xticks(list(x))
    ax.set_xticklabels(periods)
    ax.set_ylabel(_unit_label(cfg, 'amount'))
    _style_ax(ax)
    if nm:
        ax2 = ax.twinx()
        ax2.plot(list(x), nm, color=C_GREEN, marker='o', label=_label('net_margin', cfg))
        ax2.set_ylabel(_label('net_margin', cfg))
        ax2.grid(False)
        ax2.spines['top'].set_visible(False)
    handles, labels = ax.get_legend_handles_labels()
    if nm:
        h2, l2 = ax2.get_legend_handles_labels()
        handles += h2
        labels += l2
    ax.legend(handles, labels, loc='upper left')


def chart_expense_ratios(cfg, ax):
    periods = _field(cfg, 'periods', 'years')
    series = _field(cfg, 'series')
    x = range(len(periods))
    colors = [C_BLUE, C_ORANGE, C_GREEN, C_RED, '#7B3F00', '#674EA7']
    for i, (name, vals) in enumerate(series.items()):
        ax.plot(list(x), vals, marker='o', label=name, color=colors[i % len(colors)])
    ax.set_xticks(list(x))
    ax.set_xticklabels(periods)
    ax.set_ylabel(_label('exp_ratio', cfg))
    _style_ax(ax)
    ax.legend()


def chart_balance_sheet(cfg, ax):
    periods = _field(cfg, 'periods', 'years')
    assets = _field(cfg, 'assets')
    liab = _field(cfg, 'liabilities')
    lev = cfg.get('leverage', cfg.get('ratio'))
    prec = cfg.get('precision', 0)
    x = range(len(periods))
    w = 0.38
    b1 = ax.bar([i - w/2 for i in x], assets, width=w, label=_label('assets', cfg), color=C_BLUE)
    b2 = ax.bar([i + w/2 for i in x], liab, width=w, label=_label('liabilities', cfg), color=C_ORANGE)
    _bar_labels(ax, b1, prec)
    _bar_labels(ax, b2, prec)
    ax.set_xticks(list(x))
    ax.set_xticklabels(periods)
    ax.set_ylabel(_unit_label(cfg, 'amount'))
    _style_ax(ax)
    if lev:
        ax2 = ax.twinx()
        ax2.plot(list(x), lev, color=C_RED, marker='s', label=_label('gearing', cfg))
        ax2.set_ylabel(_label('gearing', cfg))
        ax2.grid(False)
        ax2.spines['top'].set_visible(False)
    handles, labels = ax.get_legend_handles_labels()
    if lev:
        h2, l2 = ax2.get_legend_handles_labels()
        handles += h2
        labels += l2
    ax.legend(handles, labels, loc='upper left')


def chart_waterfall(cfg, ax):
    steps = cfg.get('steps')
    if steps is None:
        # Documented alternative form: parallel labels and values arrays.
        labels = _field(cfg, 'labels')
        values = _field(cfg, 'values')
        steps = [{'label': label, 'value': value}
                 for label, value in zip(labels, values)]
    running = 0.0
    xs = range(len(steps))
    all_nonpos = all(float(s['value']) <= 0 for s in steps)
    for i, s in enumerate(steps):
        val = float(s['value'])
        total = s.get('total', False)
        if total:
            bottom, top = 0.0, val
            color = C_BLUE
            running = val
        else:
            start = running
            running = running + val
            bottom, top = min(start, running), max(start, running)
            color = C_GREEN if val >= 0 else C_RED
        ax.bar(i, top - bottom, bottom=bottom, color=color, width=0.6)
        # Connector line
        if i < len(steps) - 1:
            ax.plot([i + 0.3, i + 1 - 0.3], [running, running],
                    color=C_GREY, linestyle='--', linewidth=0.8)
        # Value label (still shown when all values are zero/negative)
        prec = cfg.get('precision', 0)
        fmt = f"{{:,.{prec}f}}"
        ax.text(i, top + (top - bottom) * 0.02 + 0.5, fmt.format(val),
                ha='center', va='bottom', fontsize=8)
    ax.set_xticks(list(xs))
    ax.set_xticklabels([s['label'] for s in steps], rotation=20, ha='right')
    ax.set_ylabel(_unit_label(cfg, 'amount'))
    _style_ax(ax)
    if all_nonpos:
        ax.text(0.5, 0.5, 'Note: all steps are non-positive; the waterfall may not be visible',
                transform=ax.transAxes, ha='center', va='center',
                fontsize=10, color=C_RED, alpha=0.6)


def chart_dcf_sensitivity(cfg, ax):
    """DCF enterprise-value sensitivity heatmap (WACC x terminal growth g).
    cfg: {wacc:[...], g:[...], ev:[[rows=wacc, cols=g]], unit:'B', base:[row,col]}
    wacc and g are FRACTIONS: 0.09 means 9%, not 9.0. Values above 1 produce a
    warning because a 900% axis almost always means a percentage was passed.
    Cell text is centred inside each cell; the base case is boxed in blue.
    """
    wacc = cfg['wacc']
    g = cfg['g']
    for name, vals in (('wacc', wacc), ('g', g)):
        bad = [v for v in vals if float(v) > 1]
        if bad:
            print(f"[WARN] dcf_sensitivity: {name} contains {bad}. Expected fractions "
                  f"(0.09 = 9%), not percentages; axis labels will show x100 values.")
    ev = np.array(cfg['ev'], dtype=float)
    # Dimension check: ev must be len(wacc) x len(g)
    if ev.ndim != 2 or ev.shape[0] != len(wacc) or ev.shape[1] != len(g):
        raise ValueError(
            f"dcf_sensitivity: ev shape {ev.shape} does not match wacc({len(wacc)}) x g({len(g)})")
    unit = cfg.get('unit', 'B')
    base = cfg.get('base')
    im = ax.imshow(ev, cmap='YlOrRd', aspect='auto')
    ax.set_xticks(range(len(g)))
    ax.set_xticklabels([f"{v*100:.1f}%" for v in g])
    ax.set_yticks(range(len(wacc)))
    ax.set_yticklabels([f"{v*100:.1f}%" for v in wacc])
    ax.set_xlabel(_label('tgr', cfg))
    ax.set_ylabel(_label('wacc', cfg))
    for i in range(len(wacc)):
        for j in range(len(g)):
            txt = f"{ev[i, j]:.1f}"
            if base and base[0] == i and base[1] == j:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                                           fill=False, edgecolor=C_BLUE, lw=2.5))
                txt = f"{txt}*"
            # Contrast-aware label colour: dark cells get white text,
            # otherwise the figure is unreadable on the YlOrRd high end.
            shade = im.norm(ev[i, j])
            ax.text(j, i, txt, ha='center', va='center', fontsize=11,
                    color=('#FFFFFF' if shade > 0.60 else '#222222'),
                    fontweight='bold')
    dft = _label('dcf_title', cfg)
    ax.set_title(f"{cfg.get('title', dft)} (EV, {unit})")


DISPATCH = {
    'revenue_profit': chart_revenue_profit,
    'expense_ratios': chart_expense_ratios,
    'balance_sheet': chart_balance_sheet,
    'waterfall': chart_waterfall,
    'dcf_sensitivity': chart_dcf_sensitivity,
}


def resolve_input_path(raw):
    """Resolve a spec path from the current directory or the skill root."""
    path = Path(raw).expanduser()
    if path.is_absolute() or path.exists():
        return path
    fallback = SKILL_ROOT / path
    if fallback.exists():
        return fallback
    raise FileNotFoundError(
        f"Chart specification not found. Tried: {path} and {fallback}. "
        "Use an absolute path or run from the repository root."
    )


def doctor():
    """Print environment facts so an agent can diagnose cross-client failures."""
    print(f"Python: {sys.version.split()[0]}")
    print(f"Executable: {sys.executable}")
    print(f"Platform: {platform.platform()}")
    print(f"Skill root: {SKILL_ROOT}")
    if _IMPORT_ERROR:
        print(f"Dependency status: FAILED ({_IMPORT_ERROR})")
        print("Fix: python -m pip install -r requirements.txt")
        return 1
    print(f"matplotlib: {matplotlib.__version__}")
    print(f"numpy: {np.__version__}")
    fonts = [c for c in ['Microsoft YaHei', 'SimHei', 'PingFang SC', 'Arial Unicode MS']
             if any(c.lower() in f.name.lower() for f in font_manager.fontManager.ttflist)]
    print("CJK fonts: " + (", ".join(fonts) if fonts else "none; Latin labels only"))
    print("Usage: python scripts/generate_charts.py charts.json -o charts")
    print("Charts are local PNG artifacts. Attach or upload them if the chat client does not display local files.")
    return 0


def main():
    ap = argparse.ArgumentParser(description='Generate industry and financial research charts (PNG)')
    ap.add_argument('json', nargs='?', help='Path to the chart-specification JSON file')
    ap.add_argument('-o', '--output', default='charts', help='Output directory')
    ap.add_argument('--doctor', action='store_true',
                    help='Print Python/dependency/path diagnostics and exit')
    args = ap.parse_args()

    if args.doctor:
        return doctor()

    if _IMPORT_ERROR:
        raise SystemExit(
            f"[Missing dependency] {_IMPORT_ERROR}\n"
            "Install the required packages first:\n"
            "  python -m pip install -r requirements.txt\n"
            "This script intentionally does not modify the Python environment by itself."
        )
    if not args.json:
        ap.error("a chart specification JSON path is required unless --doctor is used")

    spec_path = resolve_input_path(args.json)
    with spec_path.open('r', encoding='utf-8') as f:
        spec = json.load(f)

    out_dir = args.output
    os.makedirs(out_dir, exist_ok=True)

    charts = spec.get('charts', [])
    written = []
    failed = []
    for idx, chart in enumerate(charts, 1):
        ctype = chart.get('type')
        if ctype not in DISPATCH:
            print(f'[SKIP] Unknown chart type: {ctype}')
            failed.append((idx, ctype, 'unknown type'))
            continue
        # Accept both the documented nested form {"type":..., "cfg": {...}}
        # and a flat form where configuration keys sit alongside "type".
        cfg = chart.get('cfg', chart)
        title = chart.get('title', cfg.get('title', ctype))
        try:
            fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=200)
            DISPATCH[ctype](cfg, ax)
            existing = ax.get_title()
            ax.set_title(existing if existing else title,
                         fontsize=12, fontweight='bold', color=C_BLUE)
            ax.grid(axis='y', linestyle=':', alpha=0.5)
            fig.tight_layout()
            path = os.path.join(out_dir, f"{_slug(title, idx)}.png")
            fig.savefig(path, bbox_inches='tight')
            plt.close(fig)
            written.append(path)
            print(f'[OK] {path}')
        except Exception as e:
            failed.append((idx, ctype, str(e)))
            print(f'[FAIL] chart #{idx} ({ctype}): {e}')
            try:
                plt.close('all')
            except Exception:
                pass

    print(f'\nGenerated {len(written)} charts in: {os.path.abspath(out_dir)}')
    if failed:
        print(f'Failed {len(failed)}: ' + '; '.join(f'#{i}({t}):{m}' for i, t, m in failed))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
