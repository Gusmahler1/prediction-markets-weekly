#!/usr/bin/env python3
"""
beehiiv_prep.py — Convert newsletter HTML file(s) to Beehiiv-ready versions.

Usage:
    python3 beehiiv_prep.py                        # process most recent digest
    python3 beehiiv_prep.py --all                  # process ALL digest files
    python3 beehiiv_prep.py digest_2026-03-30.html # process a specific file

What it does:
    1. Strips <script> tags (which broke the previous premailer output)
    2. Removes the edit-mode toolbar
    3. Removes the "Week" direction column from the Regulatory Scorecard
    4. Replaces the JS-drawn SVG pie chart with a pre-rendered static SVG
    5. Inlines all CSS so styles survive pasting into Beehiiv's editor
    6. Writes a _beehiiv.html file and opens it in your browser

Then in Beehiiv:
    - Cmd+A to select all, Cmd+C to copy
    - Open a new post in Beehiiv, paste into the editor
    - Set your subject line + preview text, then send
"""

import sys
import os
import re
import math
import glob
import logging
import webbrowser
from bs4 import BeautifulSoup
from premailer import transform

import cssutils
cssutils.log.setLevel(logging.CRITICAL)

# ─────────────────────────────────────────────────────────────
# Color scheme (standardized across all editions)
# ─────────────────────────────────────────────────────────────
SEGMENT_COLORS = {
    'Sports':           '#4a7cdc',   # blue
    'Politics':         '#d4820a',   # amber
    'Crypto/Financial': '#2ab09a',   # teal
    'Financial':        '#2ab09a',
    'Other/Niche':      '#8a6fbe',   # purple
    'Other':            '#8a6fbe',
}
THREATENED_FALLBACK = '#4a7cdc'
SECURE_FALLBACK     = '#2ab09a'
RESTRICTED_COLOR    = '#cccccc'

STATUS_STYLE = {
    'threatened': 'display:inline-block;background:#fde8e8;color:#c0392b;font-size:11px;font-weight:bold;padding:2px 7px;border-radius:3px;white-space:nowrap;font-family:-apple-system,sans-serif;',
    'secure':     'display:inline-block;background:#e8f8ec;color:#1a7a3a;font-size:11px;font-weight:bold;padding:2px 7px;border-radius:3px;white-space:nowrap;font-family:-apple-system,sans-serif;',
    'restricted': 'display:inline-block;background:#f0f0f0;color:#888;font-size:11px;font-weight:bold;padding:2px 7px;border-radius:3px;white-space:nowrap;font-family:-apple-system,sans-serif;',
}
STATUS_LABEL = {
    'threatened': 'Under Threat',
    'secure': 'Secure',
    'restricted': 'Restricted',
}


def segment_color(name, status):
    if status == 'restricted':
        return RESTRICTED_COLOR
    if name in SEGMENT_COLORS:
        return SEGMENT_COLORS[name]
    return THREATENED_FALLBACK if status == 'threatened' else SECURE_FALLBACK


# ─────────────────────────────────────────────────────────────
# Extract pie segment data from the JS in the source HTML
# ─────────────────────────────────────────────────────────────
def extract_pie_segments(soup):
    for script in soup.find_all('script'):
        text = script.string or ''
        match = re.search(r'var segments\s*=\s*\[(.*?)\];', text, re.DOTALL)
        if match:
            entries = re.findall(r"\['([^']+)',\s*(\d+(?:\.\d+)?),\s*'([^']+)'\]", match.group(1))
            if entries:
                return [(name, float(share), status) for name, share, status in entries]
    return None


# ─────────────────────────────────────────────────────────────
# Build a static SVG pie chart (no JavaScript required)
# ─────────────────────────────────────────────────────────────
def build_static_svg(segments):
    cx, cy, r = 100, 100, 86
    total = sum(s for _, s, _ in segments)
    angle = -math.pi / 2  # start at 12 o'clock

    paths = []
    for name, share, status in segments:
        da  = (share / total) * 2 * math.pi
        ea  = angle + da
        x1  = cx + r * math.cos(angle)
        y1  = cy + r * math.sin(angle)
        x2  = cx + r * math.cos(ea)
        y2  = cy + r * math.sin(ea)
        laf = 1 if da > math.pi else 0
        fill = segment_color(name, status)
        d = (f"M{cx},{cy} L{x1:.3f},{y1:.3f} "
             f"A{r},{r} 0 {laf},1 {x2:.3f},{y2:.3f} Z")
        paths.append(f'  <path d="{d}" fill="{fill}" stroke="#fff" stroke-width="2"/>')
        angle = ea

    path_block = '\n'.join(paths)
    return (
        f'<svg viewBox="0 0 200 200" width="150" height="150" '
        f'style="flex-shrink:0;display:block;">\n'
        f'{path_block}\n'
        f'</svg>'
    )


# ─────────────────────────────────────────────────────────────
# Build the legend rows from segment data
# ─────────────────────────────────────────────────────────────
def build_legend(segments):
    rows = []
    for name, share, status in segments:
        color = segment_color(name, status)
        s_style = STATUS_STYLE.get(status, STATUS_STYLE['secure'])
        s_label = STATUS_LABEL.get(status, status.title())
        rows.append(
            f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">'
            f'<span style="display:inline-block;width:12px;height:12px;border-radius:2px;'
            f'background:{color};flex-shrink:0;"></span>'
            f'<span style="font-size:13px;color:#333;flex:1;">{name}</span>'
            f'<span style="{s_style}">{s_label}</span>'
            f'</div>'
        )
    note = ('<p style="font-size:12px;color:#999;font-style:italic;'
            'margin-top:10px;line-height:1.5;">'
            'Estimated trading volume share per segment, based on Kalshi and Polymarket data.'
            '</p>')
    return '\n'.join(rows) + '\n' + note


# ─────────────────────────────────────────────────────────────
# Replace the JS-drawn market landscape with static HTML
# ─────────────────────────────────────────────────────────────
def replace_market_landscape(soup, segments):
    market_layout = soup.find('div', class_='market-layout')
    if not market_layout:
        return

    svg_html  = build_static_svg(segments)
    leg_html  = build_legend(segments)

    static_html = (
        f'<div style="display:flex;align-items:center;gap:24px;flex-wrap:wrap;">'
        f'{svg_html}'
        f'<div style="flex:1;min-width:160px;">{leg_html}</div>'
        f'</div>'
    )
    market_layout.replace_with(BeautifulSoup(static_html, 'html.parser'))


# ─────────────────────────────────────────────────────────────
# Remove the "Week" direction column from the Regulatory Scorecard
# ─────────────────────────────────────────────────────────────
def remove_week_column(soup):
    for table in soup.find_all('table', class_='scorecard-table'):
        headers = table.find_all('th')
        week_idx = next(
            (i for i, th in enumerate(headers) if th.get_text(strip=True).lower() == 'week'),
            None
        )
        if week_idx is None:
            continue
        for row in table.find_all('tr'):
            cells = row.find_all(['td', 'th'])
            if week_idx < len(cells):
                cells[week_idx].decompose()


# ─────────────────────────────────────────────────────────────
# Main conversion
# ─────────────────────────────────────────────────────────────
def prep_for_beehiiv(input_path):
    print(f"  Processing: {os.path.basename(input_path)}")

    with open(input_path, 'r', encoding='utf-8') as f:
        html = f.read()

    soup = BeautifulSoup(html, 'html.parser')

    # 1. Extract pie chart data before stripping scripts
    segments = extract_pie_segments(soup)

    # 2. Strip all <script> tags (breaks premailer + not needed in email)
    for tag in soup.find_all('script'):
        tag.decompose()

    # 3. Remove edit-mode toolbar
    toolbar = soup.find(id='pmw-toolbar')
    if toolbar:
        toolbar.decompose()

    # 4. Remove "Week" direction column
    remove_week_column(soup)

    # 5. Replace JS pie chart with static SVG
    if segments:
        replace_market_landscape(soup, segments)

    # 6. Inline CSS via premailer
    try:
        inlined = transform(
            str(soup),
            remove_classes=False,
            keep_style_tags=False,
            cssutils_logging_level=logging.CRITICAL,
        )
    except Exception as e:
        print(f"    Warning: premailer issue ({e})")
        inlined = str(soup)

    base = os.path.splitext(input_path)[0].replace('_baseline', '')
    output_path = base + '_beehiiv.html'

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(inlined)

    print(f"  ✓ Written: {os.path.basename(output_path)}")
    return output_path


def find_all_digests(folder):
    pattern = os.path.join(folder, "digest_*.html")
    return sorted(
        f for f in glob.glob(pattern)
        if '_beehiiv' not in f and '_baseline' not in f
    )

def find_latest_digest(folder):
    files = find_all_digests(folder)
    return max(files, key=os.path.getmtime) if files else None


# ─────────────────────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────────────────────
if __name__ == '__main__':
    folder = os.path.dirname(os.path.abspath(__file__))
    args = sys.argv[1:]

    if '--all' in args:
        files = find_all_digests(folder)
        if not files:
            print("No digest files found.")
            sys.exit(1)
        print(f"Processing {len(files)} digest(s)...\n")
        outputs = [prep_for_beehiiv(f) for f in files]
        print(f"\nDone. Opening most recent: {os.path.basename(outputs[-1])}")
        webbrowser.open(f"file://{os.path.abspath(outputs[-1])}")

    elif args and not args[0].startswith('--'):
        input_path = args[0]
        if not os.path.isabs(input_path):
            input_path = os.path.join(folder, input_path)
        if not os.path.exists(input_path):
            print(f"Error: file not found: {input_path}")
            sys.exit(1)
        print()
        out = prep_for_beehiiv(input_path)
        print(f"\nOpening in browser...")
        print("  1. Cmd+A (select all)  →  Cmd+C (copy)")
        print("  2. Paste into a new Beehiiv post")
        print("  3. Set subject line + preview text, then send\n")
        webbrowser.open(f"file://{os.path.abspath(out)}")

    else:
        input_path = find_latest_digest(folder)
        if not input_path:
            print("No digest files found. Pass a filename as an argument.")
            sys.exit(1)
        print(f"\nAuto-selected: {os.path.basename(input_path)}\n")
        out = prep_for_beehiiv(input_path)
        print(f"\nOpening in browser...")
        print("  1. Cmd+A (select all)  →  Cmd+C (copy)")
        print("  2. Paste into a new Beehiiv post")
        print("  3. Set subject line + preview text, then send\n")
        webbrowser.open(f"file://{os.path.abspath(out)}")
