#!/usr/bin/env python3
"""
Build Mutual_Fund_Analytics_Presentation.pptx for Capstone Project I.

Generates a 23-slide institutional financial analytics PowerPoint deck using
real project metrics, schema details, validation results, and actual PNG
visualizations from the `reports/` directory.

Output:
    Mutual_Fund_Analytics_Presentation.pptx (saved in the project root)
"""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

# ─────────────────────────────────────────────────────────────────────────────
# Paths & Constants
# ─────────────────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR = REPORTS_DIR / "charts"
OUTPUT_PATH = BASE_DIR / "Mutual_Fund_Analytics_Presentation.pptx"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL_SLIDES = 23
FONT = "Calibri"
MONO = "Menlo"

# Institutional Financial Analytics Palette
NAVY = RGBColor(0x0B, 0x1F, 0x3A)       # Deep navy (primary / hero)
NAVY_MID = RGBColor(0x13, 0x2F, 0x54)   # Slightly lighter navy card on dark
STEEL = RGBColor(0x1B, 0x49, 0x65)      # Royal slate blue
TEAL = RGBColor(0x0E, 0x7C, 0x7B)       # Analytical teal accent
TEAL_LIGHT = RGBColor(0xE6, 0xF4, 0xF3)
GOLD = RGBColor(0xC9, 0x9A, 0x2E)       # Subtle institutional gold
GOLD_LIGHT = RGBColor(0xFD, 0xF6, 0xE7)
BG_LIGHT = RGBColor(0xF4, 0xF7, 0xFA)   # Clean slate off-white canvas
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xD4, 0xDE, 0xE8)
TEXT_DARK = RGBColor(0x1F, 0x29, 0x33)
TEXT_MUTED = RGBColor(0x52, 0x60, 0x6D)
TEXT_SOFT = RGBColor(0xB8, 0xC7, 0xD9)
ROW_ALT = RGBColor(0xF0, 0xF4, 0xF8)
PASS_FG = RGBColor(0x14, 0x6C, 0x43)
PASS_BG = RGBColor(0xE6, 0xF4, 0xEC)
INFO_FG = RGBColor(0x1B, 0x49, 0x65)
INFO_BG = RGBColor(0xE7, 0xF0, 0xF7)
WARN_FG = RGBColor(0x99, 0x5D, 0x00)
WARN_BG = RGBColor(0xFE, 0xF4, 0xE0)
CODE_BG = RGBColor(0x0E, 0x1A, 0x2B)
CODE_FG = RGBColor(0xA6, 0xE3, 0xCE)


# ─────────────────────────────────────────────────────────────────────────────
# Low-level XML / Drawing Helpers
# ─────────────────────────────────────────────────────────────────────────────
def set_slide_bg(slide, color: RGBColor):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_cell_border(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag, spec in [("lnL", left), ("lnR", right), ("lnT", top), ("lnB", bottom)]:
        existing = tcPr.find(qn(f"a:{tag}"))
        if existing is not None:
            tcPr.remove(existing)
        ln = OxmlElement(f"a:{tag}")
        if spec is None:
            noFill = OxmlElement("a:noFill")
            ln.append(noFill)
        else:
            width_emu, hex_color = spec
            ln.set("w", str(width_emu))
            ln.set("cap", "flat")
            ln.set("cmpd", "sng")
            ln.set("algn", "ctr")
            solidFill = OxmlElement("a:solidFill")
            srgbClr = OxmlElement("a:srgbClr")
            srgbClr.set("val", hex_color)
            solidFill.append(srgbClr)
            ln.append(solidFill)
        tcPr.append(ln)


def set_cell_margins(cell, left=0.08, right=0.08, top=0.04, bottom=0.04):
    cell.margin_left = Inches(left)
    cell.margin_right = Inches(right)
    cell.margin_top = Inches(top)
    cell.margin_bottom = Inches(bottom)


def disable_shadow(shape):
    shape.shadow.inherit = False
    spPr = shape._element.spPr
    existing = spPr.find(qn("a:effectLst"))
    if existing is not None:
        spPr.remove(existing)
    spPr.append(OxmlElement("a:effectLst"))
    style = shape._element.find(qn("p:style"))
    if style is not None:
        eff_ref = style.find(qn("a:effectRef"))
        if eff_ref is not None:
            eff_ref.set("idx", "0")


def add_rect(slide, x, y, w, h, fill=None, line=None, line_pt=0.75, rounded=False, radius=0.04):
    stype = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(stype, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        shape.adjustments[0] = radius
    if fill is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line is not None:
        shape.line.color.rgb = line
        shape.line.width = Pt(line_pt)
    else:
        shape.line.fill.background()
    disable_shadow(shape)
    return shape


def add_text(
    slide,
    text,
    x,
    y,
    w,
    h,
    size=12,
    bold=False,
    italic=False,
    color=TEXT_DARK,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    font_name=FONT,
    line_spacing=1.18,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_bullets(
    slide,
    items,
    x,
    y,
    w,
    h,
    size=10.5,
    color=TEXT_DARK,
    accent_color=TEAL,
    space_after=6.5,
    line_spacing=1.18,
):
    """items can be strings or (lead_bold, body_text) tuples."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        dot = p.add_run()
        dot.text = "▪  "
        dot.font.name = FONT
        dot.font.size = Pt(size)
        dot.font.bold = True
        dot.font.color.rgb = accent_color
        if isinstance(item, tuple):
            lead, body = item
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = FONT
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = color
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT
            r2.font.size = Pt(size)
            r2.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = item
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.color.rgb = color
    return tb


def add_chrome(slide, slide_num, section, title, subtitle=None):
    """Standard header & footer chrome for light content slides."""
    set_slide_bg(slide, BG_LIGHT)
    # Top slim accent bar
    add_rect(slide, 0, 0, 13.333, 0.08, fill=NAVY)
    add_rect(slide, 0, 0, 3.2, 0.08, fill=TEAL)
    add_rect(slide, 3.2, 0, 0.85, 0.08, fill=GOLD)

    # Eyebrow label
    add_text(slide, section.upper(), 0.55, 0.24, 9.5, 0.26, size=9.5, bold=True, color=TEAL)
    # Title
    add_text(slide, title, 0.55, 0.48, 12.2, 0.48, size=24, bold=True, color=NAVY)
    # Subtitle
    if subtitle:
        add_text(slide, subtitle, 0.55, 0.96, 12.2, 0.30, size=11.5, color=TEXT_MUTED)
        rule_y = 1.30
    else:
        rule_y = 1.02

    # Divider line
    add_rect(slide, 0.55, rule_y, 12.23, 0.015, fill=BORDER)

    # Footer
    add_rect(slide, 0.55, 7.04, 12.23, 0.012, fill=BORDER)
    add_text(
        slide,
        "Mutual Fund Analytics  |  Capstone Project I  •  Source: Project Dataset & Reports",
        0.55,
        7.10,
        9.0,
        0.26,
        size=8.5,
        color=TEXT_MUTED,
    )
    add_text(
        slide,
        f"Slide {slide_num} of {TOTAL_SLIDES}",
        10.78,
        7.10,
        2.0,
        0.26,
        size=8.5,
        bold=True,
        color=NAVY,
        align=PP_ALIGN.RIGHT,
    )


def add_kpi_card(slide, x, y, w, h, label, value, sub=None, accent=TEAL, dark=False):
    bg = NAVY_MID if dark else WHITE
    bdr = RGBColor(0x28, 0x45, 0x6A) if dark else BORDER
    add_rect(slide, x, y, w, h, fill=bg, line=bdr, line_pt=0.75, rounded=True, radius=0.06)
    add_rect(slide, x, y + 0.14, 0.065, h - 0.28, fill=accent)
    add_text(slide, label.upper(), x + 0.20, y + 0.13, w - 0.28, 0.24, size=8.5, bold=True, color=TEXT_SOFT if dark else TEXT_MUTED)
    add_text(slide, value, x + 0.20, y + 0.36, w - 0.28, 0.44, size=22, bold=True, color=WHITE if dark else NAVY)
    if sub:
        add_text(slide, sub, x + 0.20, y + h - 0.31, w - 0.28, 0.24, size=8.5, color=TEXT_SOFT if dark else TEXT_MUTED)


def add_styled_table(
    slide,
    headers,
    rows,
    x,
    y,
    w,
    h,
    col_widths=None,
    font_size=9.5,
    header_size=9.5,
    alignments=None,
    status_col=None,
    row_height=None,
):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    shape = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h))
    table = shape.table
    # Turn off default PowerPoint styling overrides
    table.first_row = False
    table.horz_banding = False

    if col_widths:
        for i, cw in enumerate(col_widths):
            table.columns[i].width = Inches(cw)

    # Header row
    if row_height:
        table.rows[0].height = Inches(row_height)
    for c, text in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        set_cell_margins(cell, 0.08, 0.08, 0.04, 0.04)
        set_cell_border(cell, top=(12700, "0B1F3A"), bottom=(19050, "0E7C7B"))
        p = cell.text_frame.paragraphs[0]
        p.alignment = alignments[c] if alignments else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = text
        r.font.name = FONT
        r.font.size = Pt(header_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    # Data rows
    for r_idx, row_data in enumerate(rows):
        if row_height:
            table.rows[r_idx + 1].height = Inches(row_height)
        is_alt = r_idx % 2 == 1
        for c, val in enumerate(row_data):
            cell = table.cell(r_idx + 1, c)
            val_str = str(val)
            bg_color = ROW_ALT if is_alt else WHITE
            fg_color = TEXT_DARK
            is_bold = c == 0

            if status_col is not None and c == status_col:
                up = val_str.upper()
                if "PASS" in up or "CLEAN" in up or "OK" in up:
                    bg_color, fg_color, is_bold = PASS_BG, PASS_FG, True
                elif "INFO" in up:
                    bg_color, fg_color, is_bold = INFO_BG, INFO_FG, True
                elif "NOTE" in up or "WARN" in up or "DERIVED" in up:
                    bg_color, fg_color, is_bold = WARN_BG, WARN_FG, True

            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_color
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            set_cell_margins(cell, 0.08, 0.08, 0.03, 0.03)
            set_cell_border(cell, bottom=(6350, "D4DEE8"))
            p = cell.text_frame.paragraphs[0]
            p.alignment = alignments[c] if alignments else PP_ALIGN.LEFT
            run = p.add_run()
            run.text = val_str
            run.font.name = FONT
            run.font.size = Pt(font_size)
            run.font.bold = is_bold
            run.font.color.rgb = fg_color
    return shape


def add_image_fit(slide, image_path: Path, x, y, box_w, box_h):
    """Place an image centered inside (x, y, box_w, box_h) preserving aspect ratio."""
    with Image.open(image_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = box_w / box_h
    if ratio > box_ratio:
        draw_w = box_w
        draw_h = box_w / ratio
    else:
        draw_h = box_h
        draw_w = box_h * ratio
    px = x + (box_w - draw_w) / 2
    py = y + (box_h - draw_h) / 2
    return slide.shapes.add_picture(str(image_path), Inches(px), Inches(py), Inches(draw_w), Inches(draw_h))


def build_chart_slide(
    prs,
    slide_num,
    category_label,
    title,
    subtitle,
    image_path: Path,
    stat_pairs,
    takeaways,
    source_note,
    accent=TEAL,
):
    """Consistent institutional layout for Slides 11–20 using real PNG charts."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, slide_num, category_label, title, subtitle)

    # Left chart frame (white card)
    cx, cy, cw, ch = 0.55, 1.48, 8.35, 5.28
    add_rect(slide, cx, cy, cw, ch, fill=WHITE, line=BORDER, line_pt=0.9, rounded=True, radius=0.025)
    add_image_fit(slide, image_path, cx + 0.16, cy + 0.16, cw - 0.32, ch - 0.44)
    add_text(
        slide,
        source_note,
        cx + 0.18,
        cy + ch - 0.27,
        cw - 0.36,
        0.22,
        size=7.8,
        italic=True,
        color=TEXT_MUTED,
    )

    # Right insights rail
    rx, ry, rw = 9.15, 1.48, 3.63
    # Mini metric grid (2×2 or stacked)
    card_h = 0.86
    card_gap = 0.12
    for i, (lbl, val) in enumerate(stat_pairs[:2]):
        sx = rx + i * ((rw - 0.12) / 2 + 0.12)
        sw = (rw - 0.12) / 2
        add_rect(slide, sx, ry, sw, card_h, fill=WHITE, line=BORDER, line_pt=0.75, rounded=True, radius=0.06)
        add_rect(slide, sx, ry, sw, 0.05, fill=accent if i == 0 else GOLD)
        add_text(slide, lbl.upper(), sx + 0.12, ry + 0.14, sw - 0.22, 0.22, size=7.8, bold=True, color=TEXT_MUTED)
        add_text(slide, val, sx + 0.12, ry + 0.37, sw - 0.22, 0.36, size=16.5, bold=True, color=NAVY)

    iy = ry + card_h + card_gap + 0.04
    ih = 5.28 - (iy - ry)
    add_rect(slide, rx, iy, rw, ih, fill=WHITE, line=BORDER, line_pt=0.75, rounded=True, radius=0.04)
    add_rect(slide, rx, iy, rw, 0.40, fill=NAVY, rounded=False)
    add_text(slide, "KEY ANALYTICAL TAKEAWAYS", rx + 0.16, iy + 0.09, rw - 0.30, 0.24, size=9, bold=True, color=WHITE)
    add_bullets(slide, takeaways, rx + 0.16, iy + 0.54, rw - 0.30, ih - 0.72, size=10.0, accent_color=accent, space_after=8.0, line_spacing=1.22)

    return slide


# ─────────────────────────────────────────────────────────────────────────────
# Build Deck
# ─────────────────────────────────────────────────────────────────────────────
def build_presentation() -> Path:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — Title Slide (Dark Navy Hero)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, NAVY)

    # Geometric accent bars (subtle institutional financial motif on right)
    add_rect(s1, 0, 0, 0.18, 7.5, fill=GOLD)
    add_rect(s1, 9.75, 0, 3.583, 7.5, fill=RGBColor(0x0F, 0x28, 0x47))
    # Stylized rising bars (purely decorative architectural motif, NOT a data chart)
    bar_specs = [
        (10.25, 4.95, 0.36, 1.55, RGBColor(0x18, 0x3D, 0x63)),
        (10.77, 4.30, 0.36, 2.20, RGBColor(0x1B, 0x49, 0x65)),
        (11.29, 3.55, 0.36, 2.95, TEAL),
        (11.81, 2.75, 0.36, 3.75, RGBColor(0x16, 0x9C, 0x9A)),
        (12.33, 1.95, 0.36, 4.55, GOLD),
    ]
    for bx, by, bw, bh, bc in bar_specs:
        add_rect(s1, bx, by, bw, bh, fill=bc)
    add_rect(s1, 10.10, 6.50, 2.75, 0.03, fill=TEXT_SOFT)
    add_text(s1, "PORTFOLIO  •  NAV  •  SIP  •  RISK", 10.05, 6.62, 2.9, 0.30, size=8.5, bold=True, color=TEXT_SOFT, align=PP_ALIGN.CENTER)

    # Pill eyebrow
    add_rect(s1, 0.85, 1.35, 3.15, 0.38, fill=TEAL, rounded=True, radius=0.45)
    add_text(s1, "CAPSTONE PROJECT I  •  DAY 1 ETL & EDA", 0.85, 1.40, 3.15, 0.28, size=9.2, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Main Title
    add_text(s1, "Mutual Fund\nAnalytics", 0.85, 2.00, 8.6, 1.95, size=50, bold=True, color=WHITE, line_spacing=1.06)
    add_rect(s1, 0.85, 4.02, 1.80, 0.07, fill=GOLD)

    add_text(
        s1,
        "End-to-End Financial Data Engineering, PostgreSQL Database Design,\nLive MFAPI Integration & Exploratory Performance Analytics",
        0.85,
        4.30,
        8.4,
        0.92,
        size=15.5,
        color=TEXT_SOFT,
        line_spacing=1.35,
    )

    # Bottom KPI strip on cover
    strip_items = [
        ("87,533", "Total Records"),
        ("10", "Relational Tables"),
        ("40", "MF Schemes"),
        ("20,619", "Live NAV Rows"),
    ]
    for i, (num, lbl) in enumerate(strip_items):
        kx = 0.85 + i * 2.10
        add_text(s1, num, kx, 5.75, 1.9, 0.42, size=22, bold=True, color=GOLD)
        add_text(s1, lbl, kx, 6.18, 1.9, 0.26, size=9.5, color=TEXT_SOFT)
        if i < 3:
            add_rect(s1, kx + 1.88, 5.82, 0.015, 0.54, fill=RGBColor(0x2E, 0x4C, 0x73))

    add_text(
        s1,
        "Author: Anup Kumar   |   Repository: github.com/anupkumar1911/Mutual_Fund_Analytics   |   Python • PostgreSQL • SQL",
        0.85,
        6.82,
        8.7,
        0.30,
        size=9.5,
        color=TEXT_SOFT,
    )

    # =========================================================================
    # SLIDE 2 — Project Overview
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_chrome(
        s2,
        2,
        "01  •  Executive Summary",
        "Project Overview",
        "Exploring mutual fund performance, NAV trends, AUM distribution, investor behavior, and industry flows",
    )

    # 4 Top KPI cards
    kpis_s2 = [
        ("Total Records", "87,533", "Across 10 structured datasets", TEAL),
        ("Database Tables", "10", "Normalized PostgreSQL schema", STEEL),
        ("Mutual Fund Schemes", "40", "34 Equity  •  6 Debt schemes", GOLD),
        ("Fund Houses", "10", "₹62.74L Cr combined AUM", NAVY),
    ]
    for i, (lbl, val, sub, acc) in enumerate(kpis_s2):
        add_kpi_card(s2, 0.55 + i * 3.12, 1.52, 2.90, 1.24, lbl, val, sub, accent=acc)

    # Left panel — Scope & Narrative
    add_rect(s2, 0.55, 3.00, 6.00, 3.74, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s2, 0.55, 3.00, 6.00, 0.42, fill=NAVY)
    add_text(s2, "PROJECT MISSION & APPROACH", 0.75, 3.09, 5.6, 0.24, size=10, bold=True, color=WHITE)
    add_bullets(
        s2,
        [
            ("Financial Analytics Pipeline:", "Transforms 10 raw mutual fund CSV datasets into a clean, queryable PostgreSQL analytics warehouse using Python and SQL."),
            ("Live Market Integration:", "Supplements static historical datasets with live NAV feeds pulled from api.mfapi.in covering 6 flagship large-cap schemes (20,619 rows)."),
            ("Strict Data Integrity:", "Every primary key, foreign key, AMFI scheme code, duplicate record, and NULL value is programmatically audited before analysis."),
            ("Decision-Ready Insights:", "Produces reproducible statistical CSV summaries and high-resolution visualizations across return, risk, AUM, SIP, and demographic dimensions."),
        ],
        0.75,
        3.58,
        5.58,
        2.32,
        size=10.6,
        space_after=8.5,
    )
    add_rect(s2, 0.75, 6.02, 5.58, 0.54, fill=GOLD_LIGHT, line=GOLD, line_pt=0.75, rounded=True, radius=0.08)
    add_text(
        s2,
        "Scope Note: Datasets cover distinct reporting windows (e.g., NAV 2022–2026, Txns 2024–2025). Results are descriptive findings, not investment advice.",
        0.90,
        6.08,
        5.28,
        0.42,
        size=8.7,
        italic=True,
        color=WARN_FG,
        valign=MSO_ANCHOR.MIDDLE,
    )

    # Right panel — 6 Analytical Pillars
    add_rect(s2, 6.80, 3.00, 5.98, 3.74, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s2, 6.80, 3.00, 5.98, 0.42, fill=STEEL)
    add_text(s2, "SIX CORE ANALYTICAL DOMAINS", 7.00, 3.09, 5.6, 0.24, size=10, bold=True, color=WHITE)
    domains = [
        ("01", "Fund Performance", "Category returns, Direct vs Regular expense ratios, Sharpe & top schemes"),
        ("02", "NAV Time Series", "Historical NAV trajectories, period returns & CAGR (46,000 rows)"),
        ("03", "Fund-House AUM", "AMC asset distribution, market share & top-10 ranking"),
        ("04", "Investor Transactions", "32,778 txns across SIP, Lumpsum, Redemption, age & city tiers"),
        ("05", "Portfolio Holdings", "322 stock positions across 30 equities & 14 sectors"),
        ("06", "Industry Macro Trends", "Monthly SIP inflows, category flows, benchmarks & folio growth"),
    ]
    for i, (num, head, desc) in enumerate(domains):
        col = i % 2
        row = i // 2
        dx = 7.00 + col * 2.84
        dy = 3.60 + row * 1.00
        add_rect(s2, dx, dy, 2.70, 0.84, fill=BG_LIGHT, line=BORDER, line_pt=0.6, rounded=True, radius=0.06)
        add_rect(s2, dx + 0.10, dy + 0.12, 0.36, 0.26, fill=TEAL, rounded=True, radius=0.2)
        add_text(s2, num, dx + 0.10, dy + 0.13, 0.36, 0.24, size=8.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s2, head, dx + 0.54, dy + 0.11, 2.08, 0.26, size=10.2, bold=True, color=NAVY)
        add_text(s2, desc, dx + 0.12, dy + 0.42, 2.48, 0.36, size=8.6, color=TEXT_MUTED, line_spacing=1.15)

    # =========================================================================
    # SLIDE 3 — Project Objectives
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_chrome(
        s3,
        3,
        "02  •  Goals & Scope",
        "Project Objectives",
        "Nine structured objectives spanning data preparation, relational modeling, validation, analytics, and reporting",
    )

    objectives = [
        ("01", "DATA ENGINEERING", "Clean & Prepare Raw Data", "Standardize headers, trim whitespace, drop empty/duplicate rows across all 10 raw mutual fund CSV datasets.", TEAL),
        ("02", "DATABASE DESIGN", "Relational PostgreSQL Schema", "Design and create 10 relational tables with explicit data types, CHECK constraints, PKs, and FKs.", STEEL),
        ("03", "DATA QUALITY", "Validate Keys & Integrity", "Audit duplicate primary-key combinations, NULL values, AMFI code matching, and referential integrity.", PASS_FG),
        ("04", "TIME SERIES", "Analyze NAV & Performance", "Track historical NAV curves, period returns, CAGR, volatility, alpha, beta, and Sharpe ratios.", TEAL),
        ("05", "COMPARATIVE ANALYSIS", "Categories & Plan Types", "Compare 12 subcategories and Direct vs Regular plans across returns and expense ratios.", GOLD),
        ("06", "MARKET SHARE", "Examine Fund-House AUM", "Measure AUM concentration, top-10 AMC rankings, and scheme counts across the industry sample.", STEEL),
        ("07", "BEHAVIORAL EDA", "Investor Transaction Patterns", "Analyze SIP, Lumpsum, and Redemption mixes, ticket sizes, age cohorts, KYC, and T30/B30 tiers.", NAVY),
        ("08", "PORTFOLIO & MACRO", "Holdings, SIP & Benchmarks", "Study stock/sector exposure, monthly SIP inflows, category net flows, 7 benchmarks, and folio growth.", GOLD),
        ("09", "REPORTING", "Statistical Reports & Charts", "Export reproducible CSV statistical summaries and high-DPI analytical visualizations.", PASS_FG),
    ]

    for i, (num, tag, head, desc, acc) in enumerate(objectives):
        c = i % 3
        r = i // 3
        ox = 0.55 + c * 4.16
        oy = 1.54 + r * 1.76
        add_rect(s3, ox, oy, 3.92, 1.56, fill=WHITE, line=BORDER, line_pt=0.75, rounded=True, radius=0.05)
        add_rect(s3, ox, oy, 3.92, 0.06, fill=acc)
        # Number badge
        add_rect(s3, ox + 0.18, oy + 0.20, 0.48, 0.42, fill=acc, rounded=True, radius=0.18)
        add_text(s3, num, ox + 0.18, oy + 0.22, 0.48, 0.38, size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s3, tag, ox + 0.78, oy + 0.20, 2.95, 0.22, size=8.0, bold=True, color=acc)
        add_text(s3, head, ox + 0.78, oy + 0.40, 2.98, 0.30, size=12.2, bold=True, color=NAVY)
        add_text(s3, desc, ox + 0.18, oy + 0.80, 3.56, 0.66, size=9.8, color=TEXT_MUTED, line_spacing=1.24)

    # =========================================================================
    # SLIDE 4 — Database Overview & Database Design
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_chrome(
        s4,
        4,
        "03  •  Relational Architecture",
        "Database Overview & Database Design",
        "PostgreSQL schema with 10 normalized tables, 87,533 records, composite primary keys, and enforced FK integrity",
    )

    # Left: 10-table schema summary
    db_headers = ["Table Name", "Rows", "Cols", "Primary Key", "FK / Constraint"]
    db_rows = [
        ["fund_master", "40", "15", "amfi_code", "Hub dimension table"],
        ["nav_history", "46,000", "3", "(amfi_code, date)", "FK → fund_master; nav > 0"],
        ["investor_transactions", "32,778", "13", "transaction_id*", "FK → fund_master"],
        ["scheme_performance", "40", "19", "amfi_code", "FK → fund_master"],
        ["portfolio_holdings", "322", "8", "(amfi_code, symbol, date)", "FK → fund_master"],
        ["benchmark_indices", "8,050", "3", "(date, index_name)", "Standalone market series"],
        ["category_inflows", "144", "3", "(month, category)", "Standalone industry flow"],
        ["aum_by_fund_house", "90", "5", "(date, fund_house)", "Standalone AMC series"],
        ["monthly_sip_inflows", "48", "6", "month", "Standalone SIP trend"],
        ["industry_folio_count", "21", "6", "month", "Standalone folio series"],
    ]
    add_styled_table(
        s4,
        db_headers,
        db_rows,
        x=0.55,
        y=1.52,
        w=7.55,
        h=4.62,
        col_widths=[1.88, 0.72, 0.48, 2.22, 2.25],
        font_size=8.8,
        header_size=9.2,
        alignments=[PP_ALIGN.LEFT, PP_ALIGN.RIGHT, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_height=0.42,
    )
    add_text(
        s4,
        "*transaction_id uses BIGINT GENERATED ALWAYS AS IDENTITY in PostgreSQL (sql/01_create_tables.sql). Total records: 87,533.",
        0.55,
        6.22,
        7.55,
        0.26,
        size=8.2,
        italic=True,
        color=TEXT_MUTED,
    )

    # Bottom validation pills strip
    val_pills = [
        ("PK Checks", "0 Duplicate Keys"),
        ("NULL Checks", "0 Key NULLs"),
        ("Referential Integrity", "4/4 FK Tables Valid"),
        ("SQL Script", "sql/01_create_tables.sql"),
    ]
    for i, (k, v) in enumerate(val_pills):
        px = 0.55 + i * 1.92
        add_rect(s4, px, 6.50, 1.80, 0.44, fill=TEAL_LIGHT, line=TEAL, line_pt=0.6, rounded=True, radius=0.12)
        add_text(s4, f"{k}: {v}", px + 0.06, 6.54, 1.68, 0.36, size=7.8, bold=True, color=TEAL, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Right: Visual ER-style relationship diagram
    ex, ey, ew, eh = 8.35, 1.52, 4.43, 5.42
    add_rect(s4, ex, ey, ew, eh, fill=WHITE, line=BORDER, line_pt=0.85, rounded=True, radius=0.04)
    add_rect(s4, ex, ey, ew, 0.40, fill=NAVY)
    add_text(s4, "ENTITY-RELATIONSHIP MODEL (SIMPLIFIED)", ex + 0.16, ey + 0.09, ew - 0.3, 0.24, size=9.2, bold=True, color=WHITE)

    # Hub node: fund_master
    hx, hy, hw, hh = ex + 1.02, ey + 0.62, 2.40, 0.72
    add_rect(s4, hx, hy, hw, hh, fill=NAVY, line=GOLD, line_pt=1.5, rounded=True, radius=0.12)
    add_text(s4, "fund_master", hx, hy + 0.10, hw, 0.28, size=11.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s4, "PK: amfi_code  (40 rows)", hx, hy + 0.38, hw, 0.24, size=8.3, color=GOLD, align=PP_ALIGN.CENTER)

    # Connector trunk from hub
    add_rect(s4, hx + hw / 2 - 0.015, hy + hh, 0.03, 0.34, fill=TEAL)
    add_rect(s4, ex + 1.14, hy + hh + 0.34, 2.15, 0.03, fill=TEAL)

    # 4 FK child tables (2×2 grid)
    children = [
        ("nav_history", "46,000 rows", "PK: (amfi_code, date)\nCHECK (nav > 0)"),
        ("investor_transactions", "32,778 rows", "PK: transaction_id\nFK: amfi_code"),
        ("scheme_performance", "40 rows", "PK: amfi_code\n1:1 risk & return"),
        ("portfolio_holdings", "322 rows", "PK: (amfi_code, sym, dt)\nFK: amfi_code"),
    ]
    for i, (tname, cnt, meta) in enumerate(children):
        col = i % 2
        row = i // 2
        bx = ex + 0.22 + col * 2.08
        by = ey + 1.84 + row * 1.12
        if row == 0:
            add_rect(s4, bx + 0.92, by - 0.16, 0.03, 0.16, fill=TEAL)
        else:
            add_rect(s4, bx + 0.92, by - 0.22, 0.03, 0.22, fill=RGBColor(0x9A, 0xB8, 0xC8))
        add_rect(s4, bx, by, 1.90, 0.90, fill=INFO_BG, line=STEEL, line_pt=0.9, rounded=True, radius=0.08)
        add_text(s4, tname, bx + 0.08, by + 0.09, 1.74, 0.24, size=8.6, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
        add_text(s4, cnt, bx + 0.08, by + 0.30, 1.74, 0.20, size=7.8, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
        add_text(s4, meta, bx + 0.08, by + 0.50, 1.74, 0.36, size=7.4, color=TEXT_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.12)

    add_text(s4, "STANDALONE INDUSTRY / BENCHMARK TABLES", ex + 0.20, ey + 4.02, ew - 0.40, 0.22, size=8.0, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)
    standalones = [
        ("benchmark_indices", "8,050 rows"),
        ("category_inflows", "144 rows"),
        ("aum_by_fund_house", "90 rows"),
        ("monthly_sip_inflows", "48 rows"),
        ("industry_folio_count", "21 rows"),
    ]
    for i, (tname, cnt) in enumerate(standalones):
        col = i % 2 if i < 4 else 0
        row = i // 2 if i < 4 else 2
        bx = ex + 0.22 + col * 2.08
        bw = 1.90 if i < 4 else 3.98
        by = ey + 4.26 + row * 0.36
        add_rect(s4, bx, by, bw, 0.30, fill=BG_LIGHT, line=BORDER, line_pt=0.65, rounded=True, radius=0.14)
        add_text(s4, f"{tname}  ({cnt})", bx + 0.06, by + 0.04, bw - 0.12, 0.22, size=7.6, bold=True, color=STEEL, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 5 — Project Folder Structure
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_chrome(
        s5,
        5,
        "04  •  Codebase Organization",
        "Project Folder Structure",
        "Modular directory architecture separating raw data, cleaned outputs, SQL DDL, analytics scripts, and reports",
    )

    # Left dark code terminal card
    add_rect(s5, 0.55, 1.52, 5.75, 5.26, fill=CODE_BG, line=RGBColor(0x21, 0x35, 0x50), line_pt=1.0, rounded=True, radius=0.04)
    # macOS style window dots
    for i, col_hex in enumerate([RGBColor(0xEF, 0x53, 0x50), RGBColor(0xFF, 0xCA, 0x28), RGBColor(0x66, 0xBB, 0x6A)]):
        dot = s5.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.80 + i * 0.22), Inches(1.70), Inches(0.13), Inches(0.13))
        dot.fill.solid()
        dot.fill.fore_color.rgb = col_hex
        dot.line.fill.background()
    add_text(s5, "Mutual_Fund_Analytics/  (project root)", 1.55, 1.65, 4.4, 0.24, size=9.2, bold=True, color=TEXT_SOFT, font_name=MONO)
    add_rect(s5, 0.55, 1.98, 5.75, 0.015, fill=RGBColor(0x25, 0x3B, 0x57))

    tree_text = (
        "Mutual_Fund_Analytics/\n"
        "├── data/\n"
        "│   ├── raw/                     # 10 CSVs + live_nav_data.csv\n"
        "│   └── processed/               # Cleaned & fixed CSV datasets\n"
        "├── reports/\n"
        "│   ├── *.png                    # 9 publication-ready charts\n"
        "│   ├── *.csv                    # Stats & quality audit reports\n"
        "│   └── charts/                  # 7 EDA & trend charts\n"
        "├── sql/\n"
        "│   └── 01_create_tables.sql     # PostgreSQL DDL & audits\n"
        "├── dashboard/                   # Reserved for BI dashboards\n"
        "├── notebooks/                   # Reserved for Jupyter EDA\n"
        "├── data_ingestion.py            # Raw CSV loader & inspector\n"
        "├── live_nav_fetch.py            # MFAPI.in live NAV extractor\n"
        "├── explore_fund_master.py       # Scheme metadata profiling\n"
        "├── data_cleaning.py             # Standardization & deduping\n"
        "├── inspect_database_schema.py   # Dtype & key inspection\n"
        "├── verify_primary_keys.py       # PK & FK integrity checks\n"
        "├── validate.py                  # AMFI & quality summary CSV\n"
        "├── eda.py                       # Core EDA & CSV/chart gen\n"
        "├── visualize_*.py (8 files)     # Targeted chart generators\n"
        "├── requirements.txt             # 9 pinned Python libraries\n"
        "└── README.md                    # Documentation & Day 1 log"
    )
    add_text(s5, tree_text, 0.76, 2.14, 5.40, 4.48, size=8.6, color=CODE_FG, font_name=MONO, line_spacing=1.36)

    # Right modular responsibility cards
    modules = [
        ("data/  (Raw & Processed Layers)", "Immutably separates 10 original CSVs + live_nav_data.csv inside raw/ from cleaned, standardized, and *_fixed.csv outputs inside processed/.", TEAL),
        ("sql/  (PostgreSQL Warehouse)", "01_create_tables.sql defines all 10 tables with primary keys, foreign keys, CHECK constraints, and verification SELECT queries.", STEEL),
        ("ETL & Validation Scripts", "data_ingestion.py, live_nav_fetch.py, explore_fund_master.py, data_cleaning.py, inspect_database_schema.py, verify_primary_keys.py, and validate.py.", NAVY),
        ("EDA & Visualization Suite", "eda.py plus 8 dedicated visualize_*.py scripts generate statistical CSV summaries, 9 main PNG charts in reports/, and 7 trend charts in reports/charts/.", GOLD),
        ("Environment & Version Control", "Isolated .venv environment, verified requirements.txt (9 packages, pip check passed), .gitignore, and GitHub-synced README.md.", PASS_FG),
    ]
    for i, (head, desc, acc) in enumerate(modules):
        my = 1.52 + i * 1.07
        add_rect(s5, 6.58, my, 6.20, 0.94, fill=WHITE, line=BORDER, line_pt=0.75, rounded=True, radius=0.05)
        add_rect(s5, 6.58, my + 0.14, 0.08, 0.66, fill=acc)
        add_text(s5, head, 6.84, my + 0.13, 5.74, 0.28, size=11.5, bold=True, color=NAVY)
        add_text(s5, desc, 6.84, my + 0.42, 5.74, 0.44, size=9.3, color=TEXT_MUTED, line_spacing=1.20)

    # =========================================================================
    # SLIDE 6 — Data Ingestion & ETL Workflow
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_chrome(
        s6,
        6,
        "05  •  Pipeline Architecture",
        "Data Ingestion & ETL Workflow",
        "Reproducible five-stage pipeline from raw CSVs and live MFAPI feeds to validated PostgreSQL analytics",
    )

    stages = [
        ("STAGE 1", "Extract & Ingest", "data_ingestion.py\nlive_nav_fetch.py", ["Load 10 raw CSVs via Pandas", "Fetch 6 schemes from mfapi.in", "Inspect shape, dtypes & nulls"], NAVY),
        ("STAGE 2", "Clean & Transform", "data_cleaning.py\n*_fixed.csv", ["Normalize snake_case headers", "Trim text & drop empty rows", "Deduplicate & preserve raw"], STEEL),
        ("STAGE 3", "Schema & Load", "sql/01_create_tables.sql\ninspect_database_schema.py", ["Map dtypes to SQL columns", "Create 10 relational tables", "Add PK, FK & CHECK rules"], TEAL),
        ("STAGE 4", "Validate Quality", "verify_primary_keys.py\nvalidate.py", ["Verify PK uniqueness & NULLs", "Match 40/40 AMFI codes", "Save data_quality_summary.csv"], PASS_FG),
        ("STAGE 5", "Analyze & Visualize", "eda.py\nvisualize_*.py (×8)", ["Compute stats & rankings", "Export summary CSV reports", "Render high-DPI PNG charts"], GOLD),
    ]
    for i, (st, head, script, bullets, acc) in enumerate(stages):
        sx = 0.55 + i * 2.50
        sw = 2.24
        # Stage card
        add_rect(s6, sx, 1.66, sw, 3.36, fill=WHITE, line=BORDER, line_pt=0.85, rounded=True, radius=0.05)
        add_rect(s6, sx, 1.66, sw, 0.44, fill=acc)
        add_text(s6, st, sx, 1.74, sw, 0.28, size=9.2, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s6, head, sx + 0.12, 2.22, sw - 0.24, 0.34, size=12.5, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

        # Script pill
        add_rect(s6, sx + 0.09, 2.60, sw - 0.18, 0.54, fill=BG_LIGHT, line=BORDER, line_pt=0.6, rounded=True, radius=0.08)
        add_text(s6, script, sx + 0.11, 2.64, sw - 0.22, 0.46, size=7.2, bold=True, color=STEEL, font_name=MONO, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

        add_bullets(s6, bullets, sx + 0.14, 3.30, sw - 0.26, 1.56, size=9.3, accent_color=acc, space_after=9.0, line_spacing=1.18)

        # Arrow connector to next stage
        if i < 4:
            arr = s6.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(sx + sw + 0.04), Inches(3.16), Inches(0.18), Inches(0.28))
            arr.fill.solid()
            arr.fill.fore_color.rgb = GOLD
            arr.line.fill.background()

    # Bottom summary band
    add_rect(s6, 0.55, 5.26, 12.23, 1.50, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s6, 0.55, 5.26, 0.09, 1.50, fill=TEAL)
    add_text(s6, "PIPELINE INPUTS, OUTPUTS & DATA GOVERNANCE", 0.80, 5.40, 6.0, 0.26, size=10, bold=True, color=TEAL)

    flow_cols = [
        ("Raw Data Sources", "• 10 curated mutual fund CSV files (87,533 rows)\n• Live REST API: https://api.mfapi.in/mf/{code}\n• Stored read-only inside data/raw/"),
        ("Transformation Safeguards", "• dtype={'amfi_code': 'string'} avoids float truncation\n• Low-memory safe reads + exception handling\n• 0 duplicate rows dropped across processed tables"),
        ("Generated Artifacts", "• 10 cleaned CSVs + live_nav_data.csv (20,619 rows)\n• Audit reports: data_quality_summary.csv, column_quality_report.csv\n• 16 PNG charts (9 main + 7 exploratory trends)"),
    ]
    for i, (h_txt, b_txt) in enumerate(flow_cols):
        fx = 0.80 + i * 3.98
        add_text(s6, h_txt, fx, 5.72, 3.72, 0.26, size=10.5, bold=True, color=NAVY)
        add_text(s6, b_txt, fx, 6.00, 3.72, 0.66, size=9.0, color=TEXT_MUTED, line_spacing=1.28)
        if i < 2:
            add_rect(s6, fx + 3.84, 5.74, 0.015, 0.84, fill=BORDER)

    # =========================================================================
    # SLIDE 7 — Live NAV Extraction using mfapi.in
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_chrome(
        s7,
        7,
        "06  •  External API Integration",
        "Live NAV Extraction using mfapi.in",
        "Automated REST extraction via live_nav_fetch.py retrieving 20,619 historical NAV records across 6 schemes",
    )

    # Top KPI strip
    add_kpi_card(s7, 0.55, 1.50, 2.90, 1.06, "Schemes Fetched", "6 / 6", "100% API request success", TEAL)
    add_kpi_card(s7, 3.66, 1.50, 2.90, 1.06, "Total Live Records", "20,619", "Saved to data/raw/live_nav_data.csv", NAVY)
    add_kpi_card(s7, 6.77, 1.50, 2.90, 1.06, "Latest NAV Date", "2026-12-17", "History spans from Dec 2012", STEEL)
    add_kpi_card(s7, 9.88, 1.50, 2.90, 1.06, "API Endpoint", "mfapi.in", "HTTP GET • 30s timeout • JSON", GOLD)

    # Left table of all 6 schemes
    nav_headers = ["AMFI Code", "Scheme Name (Script Label)", "Records", "Date Range", "Latest NAV (₹)"]
    nav_rows = [
        ["125497", "HDFC Top 100 Direct", "3,229", "2013-11-18 → 2026-12-17", "212.49"],
        ["119551", "SBI Bluechip", "3,372", "2013-01-02 → 2026-12-17", "107.55"],
        ["120503", "ICICI Bluechip", "3,444", "2013-01-02 → 2026-12-17", "119.84"],
        ["118632", "Nippon Large Cap", "3,435", "2013-01-02 → 2026-12-17", "107.71"],
        ["119092", "Axis Bluechip*", "3,701", "2012-12-31 → 2026-12-17", "6,401.18*"],
        ["120841", "Kotak Bluechip", "3,438", "2013-01-07 → 2026-12-17", "244.46"],
    ]
    add_styled_table(
        s7,
        nav_headers,
        nav_rows,
        x=0.55,
        y=2.80,
        w=7.78,
        h=3.16,
        col_widths=[1.05, 2.38, 0.90, 2.15, 1.30],
        font_size=9.5,
        header_size=9.5,
        alignments=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.RIGHT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT],
        row_height=0.45,
    )

    # Data quality transparency note under table
    add_rect(s7, 0.55, 6.08, 7.78, 0.72, fill=WARN_BG, line=GOLD, line_pt=0.8, rounded=True, radius=0.08)
    add_text(
        s7,
        "*Transparency Note (AMFI Code Check): live_nav_data.csv records a latest NAV of ₹6,401.18 for code 119092 (vs ₹107–₹244 for peers). "
        "Verifying API response meta.scheme_name is recommended to confirm whether code 119092 maps to a different plan/scheme on mfapi.in.",
        0.74,
        6.16,
        7.40,
        0.56,
        size=8.8,
        color=WARN_FG,
        line_spacing=1.22,
        valign=MSO_ANCHOR.MIDDLE,
    )

    # Right: API code & workflow card
    add_rect(s7, 8.58, 2.80, 4.20, 4.00, fill=CODE_BG, line=RGBColor(0x21, 0x35, 0x50), line_pt=0.9, rounded=True, radius=0.04)
    add_rect(s7, 8.58, 2.80, 4.20, 0.40, fill=TEAL)
    add_text(s7, "LIVE_NAV_FETCH.PY WORKFLOW", 8.76, 2.89, 3.85, 0.24, size=9.2, bold=True, color=WHITE)
    code_snip = (
        "url = f\"https://api.mfapi.in/mf/{code}\"\n"
        "response = requests.get(url, timeout=30)\n"
        "response.raise_for_status()\n\n"
        "result = response.json()\n"
        "nav_records = result.get(\"data\", [])\n\n"
        "for record in nav_records:\n"
        "    all_nav_data.append({\n"
        "        \"scheme_code\": scheme_code,\n"
        "        \"scheme_name\": scheme_name,\n"
        "        \"date\": record.get(\"date\"),\n"
        "        \"nav\": record.get(\"nav\")\n"
        "    })\n\n"
        "nav_df.to_csv(RAW_DIR / \"live_nav_data.csv\",\n"
        "              index=False)"
    )
    add_text(s7, code_snip, 8.78, 3.36, 3.84, 2.60, size=8.4, color=CODE_FG, font_name=MONO, line_spacing=1.26)
    add_rect(s7, 8.78, 6.04, 3.80, 0.56, fill=NAVY_MID, rounded=True, radius=0.08)
    add_text(
        s7,
        "Robust error handling catches RequestException,\nValueError, and KeyError per scheme without halting.",
        8.90,
        6.10,
        3.56,
        0.44,
        size=8.4,
        color=TEXT_SOFT,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
    )

    # =========================================================================
    # SLIDE 8 — Fund Master Exploration
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_chrome(
        s8,
        8,
        "07  •  Reference Data Profiling",
        "Fund Master Exploration",
        "Structural profiling of the 40 mutual fund schemes in fund_master.csv using explore_fund_master.py",
    )

    add_kpi_card(s8, 0.55, 1.50, 2.90, 1.06, "Fund Houses", "10", "3 to 5 schemes per AMC", NAVY)
    add_kpi_card(s8, 3.66, 1.50, 2.90, 1.06, "Main Categories", "2", "Equity (34)  •  Debt (6)", TEAL)
    add_kpi_card(s8, 6.77, 1.50, 2.90, 1.06, "Subcategories", "12", "Large Cap leads with 14", STEEL)
    add_kpi_card(s8, 9.88, 1.50, 2.90, 1.06, "Risk Grades", "5", "Low through Very High", GOLD)

    # Left panel: Fund Houses table (10 AMCs)
    add_rect(s8, 0.55, 2.78, 5.10, 4.02, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s8, 0.55, 2.78, 5.10, 0.38, fill=NAVY)
    add_text(s8, "10 FUND HOUSES & SCHEME COUNTS", 0.74, 2.86, 4.7, 0.22, size=9.2, bold=True, color=WHITE)
    fh_rows = [
        ["SBI Mutual Fund", "5"],
        ["HDFC Mutual Fund", "5"],
        ["ICICI Prudential MF", "5"],
        ["Nippon India MF", "5"],
        ["Kotak Mahindra MF", "4"],
        ["Axis Mutual Fund", "4"],
        ["Aditya Birla Sun Life MF", "3"],
        ["UTI Mutual Fund", "3"],
        ["Mirae Asset MF", "3"],
        ["DSP Mutual Fund", "3"],
    ]
    add_styled_table(
        s8,
        ["Fund House (AMC)", "Schemes"],
        fh_rows,
        x=0.70,
        y=3.28,
        w=4.80,
        h=3.34,
        col_widths=[3.70, 1.10],
        font_size=9.1,
        header_size=9.0,
        alignments=[PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_height=0.30,
    )

    # Middle panel: Subcategories & Risk Grades
    add_rect(s8, 5.90, 2.78, 3.65, 4.02, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s8, 5.90, 2.78, 3.65, 0.38, fill=STEEL)
    add_text(s8, "SUBCATEGORIES (12) & RISK GRADES (5)", 6.08, 2.86, 3.3, 0.22, size=9.0, bold=True, color=WHITE)
    add_text(s8, "Equity & Index Subcategories (9):", 6.08, 3.28, 3.30, 0.24, size=9.2, bold=True, color=NAVY)
    eq_left = "• Large Cap (14)\n• Small Cap (6)\n• Large & Mid Cap (1)\n• ELSS (1)\n• Index/ETF (1)"
    eq_right = "• Mid Cap (7)\n• Flexi Cap (2)\n• Value (1)\n• Index (1)"
    add_text(s8, eq_left, 6.08, 3.54, 1.72, 1.10, size=8.9, color=TEXT_DARK, line_spacing=1.28)
    add_text(s8, eq_right, 7.82, 3.54, 1.56, 1.10, size=8.9, color=TEXT_DARK, line_spacing=1.28)

    add_text(s8, "Debt Subcategories (3):", 6.08, 4.68, 3.30, 0.24, size=9.2, bold=True, color=NAVY)
    add_text(s8, "• Liquid (3)\n• Short Duration (1)", 6.08, 4.92, 1.72, 0.44, size=8.9, color=TEXT_DARK, line_spacing=1.24)
    add_text(s8, "• Gilt (2)", 7.82, 4.92, 1.56, 0.44, size=8.9, color=TEXT_DARK, line_spacing=1.24)
    add_rect(s8, 6.08, 5.36, 3.29, 0.015, fill=BORDER)
    add_text(s8, "Risk Grade Distribution", 6.08, 5.46, 3.30, 0.24, size=9.5, bold=True, color=NAVY)
    risks = [
        ("Low", "6", PASS_BG, PASS_FG),
        ("Moderate", "16", INFO_BG, INFO_FG),
        ("Mod. High", "4", TEAL_LIGHT, TEAL),
        ("High", "8", WARN_BG, WARN_FG),
        ("Very High", "6", RGBColor(0xFC, 0xE8, 0xE6), RGBColor(0xB3, 0x26, 0x1E)),
    ]
    for i, (rlbl, rcnt, rbg, rfg) in enumerate(risks):
        col = i % 3
        row = i // 3
        rx = 6.08 + col * 1.12
        ry = 5.76 + row * 0.46
        rw = 1.04 if i < 4 else 1.04
        add_rect(s8, rx, ry, rw, 0.36, fill=rbg, rounded=True, radius=0.14)
        add_text(s8, f"{rlbl}: {rcnt}", rx, ry + 0.05, rw, 0.26, size=7.8, bold=True, color=rfg, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Right panel: Plan Split & AMFI Structure
    add_rect(s8, 9.80, 2.78, 2.98, 4.02, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s8, 9.80, 2.78, 2.98, 0.38, fill=TEAL)
    add_text(s8, "PLANS & AMFI CODE NOTES", 9.98, 2.86, 2.65, 0.22, size=9.0, bold=True, color=WHITE)

    # Direct vs Regular comparison boxes
    add_rect(s8, 9.98, 3.34, 2.62, 0.78, fill=TEAL_LIGHT, line=TEAL, line_pt=0.7, rounded=True, radius=0.08)
    add_text(s8, "DIRECT PLANS  •  8 Schemes", 10.12, 3.44, 2.34, 0.24, size=9.0, bold=True, color=TEAL)
    add_text(s8, "Avg Expense Ratio: 0.780%", 10.12, 3.72, 2.34, 0.26, size=10.5, bold=True, color=NAVY)

    add_rect(s8, 9.98, 4.24, 2.62, 0.78, fill=BG_LIGHT, line=BORDER, line_pt=0.7, rounded=True, radius=0.08)
    add_text(s8, "REGULAR PLANS  •  32 Schemes", 10.12, 4.34, 2.34, 0.24, size=9.0, bold=True, color=STEEL)
    add_text(s8, "Avg Expense Ratio: 1.351%", 10.12, 4.62, 2.34, 0.26, size=10.5, bold=True, color=NAVY)

    add_bullets(
        s8,
        [
            ("6-Digit Numeric ID:", "Codes range from 100016 to 149324."),
            ("Plan Separation:", "Direct and Regular plans of the same fund receive distinct AMFI codes."),
            ("Launch Span:", "Scheme inception dates span 1996-09-11 to 2015-12-28."),
        ],
        9.98,
        5.16,
        2.62,
        1.52,
        size=8.8,
        accent_color=GOLD,
        space_after=6.5,
        line_spacing=1.20,
    )

    # =========================================================================
    # SLIDE 9 — AMFI Scheme-Code Validation
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_chrome(
        s9,
        9,
        "08  •  Referential Integrity Audit",
        "AMFI Scheme-Code Validation",
        "Exact reconciliation between fund_master (40 schemes) and nav_history (46,000 rows) via validate.py",
    )

    # 4 prominent PASS KPI cards
    pass_kpis = [
        ("Matched AMFI Codes", "40 / 40", "100% coverage  •  PASS", PASS_FG),
        ("Missing AMFI Codes", "0", "No orphan funds  •  PASS", PASS_FG),
        ("Null Codes (Master)", "0", "Clean primary keys  •  PASS", PASS_FG),
        ("Null Codes (NAV)", "0", "Clean foreign keys  •  PASS", PASS_FG),
    ]
    for i, (lbl, val, sub, acc) in enumerate(pass_kpis):
        add_kpi_card(s9, 0.55 + i * 3.12, 1.50, 2.90, 1.12, lbl, val, sub, accent=acc)

    # Left: Exact data_quality_summary.csv table
    val_headers = ["Validation Check (data_quality_summary.csv)", "Result", "Status"]
    val_rows = [
        ["Fund master records", "40", "INFO"],
        ["Unique fund master AMFI codes", "40", "INFO"],
        ["NAV history records", "46,000", "INFO"],
        ["Unique NAV history AMFI codes", "40", "INFO"],
        ["Matched AMFI codes", "40", "PASS"],
        ["Missing AMFI codes", "0", "PASS"],
        ["Null codes in fund master", "0", "PASS"],
        ["Null codes in NAV history", "0", "PASS"],
    ]
    add_styled_table(
        s9,
        val_headers,
        val_rows,
        x=0.55,
        y=2.90,
        w=7.45,
        h=3.62,
        col_widths=[4.65, 1.50, 1.30],
        font_size=10.2,
        header_size=10.0,
        alignments=[PP_ALIGN.LEFT, PP_ALIGN.RIGHT, PP_ALIGN.CENTER],
        status_col=2,
        row_height=0.40,
    )
    add_text(
        s9,
        "Artifact saved to: reports/data_quality_summary.csv   |   Executed with dtype={'amfi_code': 'string'} and whitespace stripping.",
        0.55,
        6.60,
        7.45,
        0.24,
        size=8.4,
        italic=True,
        color=TEXT_MUTED,
    )

    # Right: Validation logic + Cross-table FK confirmation
    add_rect(s9, 8.28, 2.90, 4.50, 3.88, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s9, 8.28, 2.90, 4.50, 0.40, fill=PASS_FG)
    add_text(s9, "✓  ALL INTEGRITY CHECKS PASSED", 8.46, 2.99, 4.14, 0.24, size=9.5, bold=True, color=WHITE)

    add_text(s9, "Set-Based Reconciliation Logic", 8.50, 3.46, 4.06, 0.26, size=10.8, bold=True, color=NAVY)
    add_rect(s9, 8.50, 3.76, 4.06, 1.06, fill=CODE_BG, rounded=True, radius=0.08)
    add_text(
        s9,
        "fund_codes = set(fund['amfi_code'].dropna())\n"
        "nav_codes  = set(nav['amfi_code'].dropna())\n"
        "matched    = fund_codes & nav_codes   # 40\n"
        "missing    = fund_codes - nav_codes   #  0",
        8.66,
        3.90,
        3.78,
        0.82,
        size=8.5,
        color=CODE_FG,
        font_name=MONO,
        line_spacing=1.28,
    )

    add_text(s9, "Extended Foreign-Key Audit", 8.50, 4.98, 4.06, 0.26, size=10.8, bold=True, color=NAVY)
    add_bullets(
        s9,
        [
            ("verify_primary_keys.py", "confirmed 0 unmatched AMFI codes across all 4 child tables:"),
            ("nav_history", "46,000 rows • 0 unmatched"),
            ("investor_transactions", "32,778 rows • 0 unmatched"),
            ("portfolio_holdings", "322 rows • 0 unmatched"),
            ("scheme_performance", "40 rows • 0 unmatched"),
        ],
        8.50,
        5.26,
        4.06,
        1.42,
        size=9.2,
        accent_color=PASS_FG,
        space_after=4.5,
        line_spacing=1.16,
    )

    # =========================================================================
    # SLIDE 10 — Data Quality Summary
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_chrome(
        s10,
        10,
        "09  •  Completeness & Cleanliness",
        "Data Quality Summary",
        "Full audit of all 10 datasets across 81 columns, 87,533 rows, missing values, and duplicates",
    )

    dq_headers = ["Dataset", "Rows", "Cols", "Memory (MB)", "Missing", "Duplicates", "Audit Status"]
    dq_rows = [
        ["nav_history", "46,000", "3", "3.29", "0", "0", "CLEAN"],
        ["investor_transactions", "32,778", "13", "18.19", "0", "0", "CLEAN"],
        ["benchmark_indices", "8,050", "3", "0.97", "0", "0", "CLEAN"],
        ["portfolio_holdings", "322", "8", "0.08", "0", "0", "CLEAN"],
        ["category_inflows", "144", "3", "0.02", "0", "0", "CLEAN"],
        ["aum_by_fund_house", "90", "5", "0.01", "0", "0", "CLEAN"],
        ["monthly_sip_inflows", "48", "6", "<0.01", "12*", "0", "NOTE (YoY)"],
        ["fund_master", "40", "15", "0.03", "0", "0", "CLEAN"],
        ["scheme_performance", "40", "19", "0.02", "0", "0", "CLEAN"],
        ["industry_folio_count", "21", "6", "<0.01", "0", "0", "CLEAN"],
    ]
    add_styled_table(
        s10,
        dq_headers,
        dq_rows,
        x=0.55,
        y=1.52,
        w=12.23,
        h=3.86,
        col_widths=[2.90, 1.30, 0.90, 1.55, 1.25, 1.45, 2.88],
        font_size=9.5,
        header_size=9.5,
        alignments=[PP_ALIGN.LEFT, PP_ALIGN.RIGHT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT, PP_ALIGN.RIGHT, PP_ALIGN.RIGHT, PP_ALIGN.CENTER],
        status_col=6,
        row_height=0.35,
    )

    # Bottom 3 summary insight cards
    b_cards = [
        ("99.998% Cell Completeness", "80 of 81 columns have 0.0% missing values across 87,533 rows (593,496 cells). Total duplicate rows across all datasets: 0.", PASS_FG, PASS_BG),
        ("*Explaining the 12 Missing Values", "All 12 NULLs reside in monthly_sip_inflows.yoy_growth_pct for Jan–Dec 2022 (the first year), where no prior-year baseline exists for YoY calculation.", WARN_FG, WARN_BG),
        ("Key Quality Artifacts Saved", "• reports/data_quality_report.csv\n• reports/column_quality_report.csv (81 cols)\n• reports/dataset_summary.csv (row/mem audit)", INFO_FG, INFO_BG),
    ]
    for i, (head, body, fg, bg) in enumerate(b_cards):
        bx = 0.55 + i * 4.16
        add_rect(s10, bx, 5.56, 3.91, 1.28, fill=bg, line=fg, line_pt=0.75, rounded=True, radius=0.06)
        add_text(s10, head, bx + 0.18, 5.70, 3.55, 0.28, size=10.5, bold=True, color=fg)
        add_text(s10, body, bx + 0.18, 6.00, 3.55, 0.72, size=9.0, color=TEXT_DARK, line_spacing=1.24)

    # =========================================================================
    # SLIDES 11–20 — Ten Separate Visualization Slides (ACTUAL PNG FILES)
    # =========================================================================
    build_chart_slide(
        prs,
        11,
        "10  •  Visualization 1 of 10  •  Performance",
        "Top 10 Mutual Fund Schemes by 3-Year Returns",
        "Small Cap and Mid Cap equity schemes dominate the top three-year annualized return leaderboard",
        REPORTS_DIR / "top_10_schemes_3yr_returns.png",
        [("Top Return", "23.39%"), ("Top 10 Spread", "16.58–23.39%")],
        [
            ("Category Concentration:", "6 of the top 10 schemes belong to Small Cap; the remaining 4 are Mid Cap equity funds."),
            ("Leader:", "SBI Small Cap Fund (Regular Growth) leads at 23.39%, closely followed by its Direct plan at 23.14%."),
            ("Risk Context:", "All 6 Small Cap leaders carry 25.0% annualized std. dev. and 'Very High' risk grades."),
            ("Mid Cap Contenders:", "Kotak Emerging Equity (18.23%) and ICICI Pru Midcap (18.08%) lead the Mid Cap tier."),
        ],
        "Source: reports/top_10_schemes_3yr_returns.png  •  Underlying data: scheme_performance.csv (40 schemes)",
        accent=TEAL,
    )

    build_chart_slide(
        prs,
        12,
        "10  •  Visualization 2 of 10  •  Performance",
        "Category-wise Average 3-Year Returns",
        "Clear risk-return hierarchy from Small Cap equities (21.69%) down to Gilt debt funds (5.69%)",
        REPORTS_DIR / "category_wise_performance.png",
        [("Highest Avg", "21.69%"), ("Lowest Avg", "5.69%")],
        [
            ("Equity Outperformance:", "Small Cap (21.69%), Mid Cap (16.59%), and Flexi Cap (15.50%) deliver the highest 3-year averages."),
            ("Core Large Cap:", "Large Cap funds average 12.99%, ahead of passive Index (12.10%) and Index/ETF (11.77%)."),
            ("Defensive Debt Tier:", "Short Duration (7.37%), Liquid (6.33%), and Gilt (5.69%) offer stability and lower returns."),
            ("Return Spread:", "16.00 percentage-point gap separates Small Cap equities from Gilt debt funds."),
        ],
        "Source: reports/category_wise_performance.png  •  Underlying data: scheme_performance.csv (12 subcategories)",
        accent=STEEL,
    )

    build_chart_slide(
        prs,
        13,
        "10  •  Visualization 3 of 10  •  Risk-Adjusted",
        "Top 10 Mutual Fund Schemes by Sharpe Ratio",
        "Ultra-low volatility debt schemes dominate risk-adjusted return ratios above high-growth equity funds",
        REPORTS_DIR / "top_10_schemes_sharpe_ratio.png",
        [("Top Sharpe", "7.68"), ("Top Equity", "1.06")],
        [
            ("Liquid Dominance:", "ICICI Pru Liquid (7.68), Kotak Liquid (6.18), and ABSL Liquid (5.14) lead due to 0.5% annualized volatility."),
            ("Other Debt Leaders:", "HDFC Short Term Debt (1.84), SBI Magnum Gilt (1.52), and Nippon Gilt (1.33) occupy ranks 4–6."),
            ("Top Equity Ratios:", "Mirae Asset Large Cap & HDFC Top 100 tie at 1.06, followed by ICICI Bluechip Direct (1.03)."),
            ("Analytical Caveat:", "Near-zero std. dev. inflates debt Sharpe ratios; always evaluate alongside absolute returns & horizon."),
        ],
        "Source: reports/top_10_schemes_sharpe_ratio.png  •  Underlying data: top_10_schemes_sharpe_ratio.csv",
        accent=GOLD,
    )

    build_chart_slide(
        prs,
        14,
        "10  •  Visualization 4 of 10  •  Risk-Return Frontier",
        "Mutual Fund Risk vs Return Analysis",
        "Three-year annualized returns scale monotonically with annualized standard deviation across categories",
        REPORTS_DIR / "risk_vs_return_analysis.png",
        [("Volatility Span", "0.5%–25.0%"), ("Schemes Plotted", "40")],
        [
            ("Three Distinct Clusters:", "Low-risk Debt (0.5–4% std dev), Core/Mid Equity (13–19%), and Small Cap (25%)."),
            ("Positive Slope:", "Higher return potential reliably comes with wider drawdown swings across the 40-fund sample."),
            ("Within-Category Spread:", "Large Cap funds share ~14% volatility yet range from ~11.3% to 14.8% return—highlighting manager alpha."),
            ("Allocation Insight:", "Blending low-beta Debt with higher-growth Equity anchors efficient portfolio construction."),
        ],
        "Source: reports/risk_vs_return_analysis.png  •  Underlying data: scheme_performance.csv (40 schemes)",
        accent=TEAL,
    )

    build_chart_slide(
        prs,
        15,
        "10  •  Visualization 5 of 10  •  Market Share",
        "Top 10 Mutual Fund Houses by AUM",
        "Industry assets are heavily concentrated among India's top three asset management companies",
        REPORTS_DIR / "fund_house_aum_comparison.png",
        [("Combined AUM", "₹62.74L Cr"), ("Top 3 Share", "51.86%")],
        [
            ("Market Leader:", "SBI Mutual Fund holds the largest AUM at ₹12.50 Lakh Cr (19.9% of sample total, 186 schemes)."),
            ("Top 3 Concentration:", "SBI (₹12.50L Cr), ICICI Pru (₹10.74L Cr), and HDFC MF (₹9.30L Cr) total ₹32.54L Cr (51.86%)."),
            ("Broad Scheme Count:", "ICICI Prudential manages the most schemes (216), followed by ABSL (199) and HDFC (195)."),
            ("Mid-Tier & Tail:", "Mirae Asset (₹2.90L Cr) and DSP MF (₹2.30L Cr) represent the smaller AMCs in the snapshot."),
        ],
        "Source: reports/fund_house_aum_comparison.png  •  Snapshot date: 2025-12-31 (latest_fund_house_aum.csv)",
        accent=NAVY,
    )

    build_chart_slide(
        prs,
        16,
        "10  •  Visualization 6 of 10  •  Industry Flows",
        "Monthly SIP Inflows Trend",
        "Sustained retail compounding drove monthly SIP inflows nearly 2.7× higher between Jan 2022 and Dec 2025",
        REPORTS_DIR / "monthly_sip_inflows.png",
        [("Dec 2025 Inflow", "₹31,002 Cr"), ("48-Mo Growth", "+169.2%")],
        [
            ("Consistent Expansion:", "Monthly inflows climbed from ₹11,517 Cr (Jan 2022) to an all-time peak of ₹31,002 Cr (Dec 2025)."),
            ("Average Run Rate:", "Mean monthly SIP inflow stands at ₹19,578 Cr with mean YoY growth of 31.46%."),
            ("Account Growth:", "Active SIP accounts reached 9.35 Cr, supporting ₹15.90 Lakh Cr in SIP AUM."),
            ("Minor Consolidations:", "Brief flat/dip months (early 2025) quickly resumed upward trajectory—showing retail stickiness."),
        ],
        "Source: reports/monthly_sip_inflows.png  •  Period: Jan 2022 – Dec 2025 (48 monthly observations)",
        accent=TEAL,
    )

    build_chart_slide(
        prs,
        17,
        "10  •  Visualization 7 of 10  •  Investor Behavior",
        "Investor Transaction Type Distribution",
        "Systematic Investment Plans (SIPs) anchor over three-fifths of all recorded investor activity",
        REPORTS_DIR / "transaction_type_distribution.png",
        [("SIP Share", "60.15%"), ("Total Txns", "32,778")],
        [
            ("SIP Dominance:", "19,716 SIP transactions (60.15%) confirm disciplined, recurring investment behavior."),
            ("Lumpsum Activity:", "8,095 Lumpsum purchases (24.70%) reflect tactical or surplus capital deployment."),
            ("Redemption Rate:", "Only 4,967 Redemptions (15.15%) indicate relatively low short-term exit pressure."),
            ("Net Purchase Bias:", "84.85% of transactions are inflows (SIP + Lumpsum) across 5,000 unique investors."),
        ],
        "Source: reports/transaction_type_distribution.png  •  Period: Jan 2024 – May 2025 (transaction_type_distribution.csv)",
        accent=GOLD,
    )

    build_chart_slide(
        prs,
        18,
        "10  •  Visualization 8 of 10  •  Ticket Sizes",
        "Investor Transaction Amount Distribution",
        "Heavily right-skewed distribution combining high-frequency small SIPs with large Lumpsum tickets",
        REPORTS_DIR / "transaction_amount_distribution.png",
        [("Median Amount", "₹17,783"), ("Mean Amount", "₹1,07,437")],
        [
            ("Right-Skewed Shape:", "Mean (₹1.07L) is 6× higher than Median (₹17.8K), pulled upward by high-value Lumpsum orders."),
            ("Retail Concentration:", "25% of transactions are ≤ ₹3,153, and half lie below ₹17,783—typical retail SIP sizes."),
            ("High-Value Tail:", "Top 10% exceed ₹3.70L; top 1% exceed ₹5.24L, reaching a maximum recorded ₹5.97L."),
            ("Modeling Note:", "Median and IQR describe typical investor tickets far more accurately than arithmetic mean."),
        ],
        "Source: reports/transaction_amount_distribution.png  •  32,778 investor transactions (max ₹5,97,498)",
        accent=STEEL,
    )

    build_chart_slide(
        prs,
        19,
        "10  •  Visualization 9 of 10  •  Demographics",
        "Investor Age Distribution",
        "Millennial investors (aged 26–35) represent the single largest demographic cohort by transaction count",
        REPORTS_DIR / "investor_age_distribution.png",
        [("Top Cohort", "26–35 yrs"), ("26–35 Share", "41.07%")],
        [
            ("Core Segment (26–35):", "13,463 transactions (41.07%) lead all brackets—digital-native working professionals."),
            ("Second Tier (36–45):", "8,146 transactions (24.85%); combined 26–45 bracket drives 65.92% of all volume."),
            ("Emerging Youth (18–25):", "4,916 transactions (15.00%) signal strong early-career adoption of mutual funds."),
            ("Mature Investors:", "46–55 (3,779; 11.53%) and 56+ (2,474; 7.55%) form a steadier wealth-preservation base."),
        ],
        "Source: reports/investor_age_distribution.png  •  Underlying data: investor_age_distribution.csv (32,778 txns)",
        accent=NAVY,
    )

    build_chart_slide(
        prs,
        20,
        "10  •  Visualization 10 of 10  •  Time Series",
        "Historical NAV Trend — AMFI Code 100016",
        "Four-and-a-half-year daily NAV trajectory for HDFC Top 100 Fund (Regular Plan - Growth)",
        CHARTS_DIR / "sample_scheme_nav_trend.png",
        [("Peak NAV", "₹669.72"), ("Trough NAV", "₹411.18")],
        [
            ("Starting & Ending NAV:", "Opened at ₹520.46 (2022-01-03) and closed at ₹583.61 (2026-05-29) across 1,150 trading days."),
            ("2022 Drawdown:", "Dipped to ₹411.18 on 2022-09-15 (-21.0% vs Jan 2022), illustrating equity cycle risk."),
            ("2023–2024 Rally:", "Rebounded strongly by +62.9% from trough to peak at ₹669.72 on 2024-06-14."),
            ("Sideways Volatility:", "2025–2026 traded primarily in a ₹540–₹655 range, reinforcing long-term SIP discipline."),
        ],
        "Source: reports/charts/sample_scheme_nav_trend.png  •  1,150 daily records from nav_history.csv",
        accent=TEAL,
    )

    # =========================================================================
    # SLIDE 21 — Technology Stack
    # =========================================================================
    s21 = prs.slides.add_slide(blank)
    add_chrome(
        s21,
        21,
        "11  •  Tools & Architecture",
        "Technology Stack",
        "Open-source Python, PostgreSQL, and visualization stack verified via requirements.txt and pip check",
    )

    layers = [
        (
            "DATA PROCESSING & SCIENTIFIC COMPUTING",
            NAVY,
            [
                ("Python 3.13", "Core scripting, ETL automation & API ingestion"),
                ("Pandas", "DataFrames, cleaning, joins & CSV audits"),
                ("NumPy", "Vectorized numeric operations & arrays"),
                ("SciPy", "Statistical analysis & distribution tests"),
            ],
        ),
        (
            "DATABASE & RELATIONAL QUERYING",
            STEEL,
            [
                ("PostgreSQL", "Primary relational database (10 tables)"),
                ("SQL", "DDL schema, PK/FK constraints & analytics"),
                ("SQLAlchemy", "Database toolkit & Python ORM/connector"),
                ("AMFI Standards", "6-digit scheme code relational key design"),
            ],
        ),
        (
            "VISUALIZATION & EXPLORATION",
            TEAL,
            [
                ("Matplotlib", "Publication-grade static bar/line charts"),
                ("Seaborn", "Statistical plots, KDE & scatter themes"),
                ("Plotly", "Interactive charts (ready for Phase 2 BI)"),
                ("Jupyter", "Interactive notebooks & exploratory runs"),
            ],
        ),
        (
            "INTEGRATION & ENGINEERING",
            GOLD,
            [
                ("requests", "REST API client for api.mfapi.in NAV feeds"),
                ("Git & GitHub", "Version control, commits & remote hosting"),
                ("venv & pip", "Isolated .venv • pip check: 0 conflicts"),
                ("python-pptx", "Automated executive deck generation"),
            ],
        ),
    ]

    for i, (layer_title, acc, tools) in enumerate(layers):
        col = i % 2
        row = i // 2
        lx = 0.55 + col * 6.24
        ly = 1.54 + row * 2.66
        add_rect(s21, lx, ly, 5.99, 2.42, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
        add_rect(s21, lx, ly, 5.99, 0.42, fill=acc)
        add_text(s21, layer_title, lx + 0.18, ly + 0.09, 5.65, 0.24, size=9.2, bold=True, color=WHITE)

        for j, (t_name, t_desc) in enumerate(tools):
            tc = j % 2
            tr = j // 2
            tx = lx + 0.18 + tc * 2.86
            ty = ly + 0.60 + tr * 0.84
            add_rect(s21, tx, ty, 2.74, 0.69, fill=BG_LIGHT, line=BORDER, line_pt=0.6, rounded=True, radius=0.08)
            add_rect(s21, tx, ty + 0.12, 0.06, 0.45, fill=acc)
            add_text(s21, t_name, tx + 0.16, ty + 0.09, 2.46, 0.24, size=10.5, bold=True, color=NAVY)
            add_text(s21, t_desc, tx + 0.16, ty + 0.34, 2.46, 0.28, size=8.3, color=TEXT_MUTED, line_spacing=1.12)

    # Bottom verification pill bar
    add_rect(s21, 0.55, 6.72, 12.23, 0.001, fill=BG_LIGHT)  # spacer
    add_text(
        s21,
        "requirements.txt (9 core packages): pandas • numpy • matplotlib • seaborn • plotly • sqlalchemy • requests • scipy • jupyter   |   pip check: No broken requirements",
        0.55,
        6.68,
        12.23,
        0.26,
        size=8.7,
        bold=True,
        color=TEAL,
        align=PP_ALIGN.CENTER,
    )

    # =========================================================================
    # SLIDE 22 — Day 1 Deliverables
    # =========================================================================
    s22 = prs.slides.add_slide(blank)
    add_chrome(
        s22,
        22,
        "12  •  Milestone Checklist",
        "Day 1 Deliverables",
        "Completed project setup, dataset ingestion, live API extraction, exploration, and validation outputs",
    )

    # Left: Deliverables table
    d_headers = ["Deliverable / Script", "Purpose & Key Output", "Status"]
    d_rows = [
        ["Project & GitHub Setup", "Folder hierarchy, .venv, Git init & GitHub remote", "PASS"],
        ["data_ingestion.py", "Loaded & inspected 10 raw CSV datasets (87,533 rows)", "PASS"],
        ["live_nav_fetch.py", "Fetched 20,619 live NAV rows → data/raw/live_nav_data.csv", "PASS"],
        ["explore_fund_master.py", "Profiled 10 AMCs, 2 categories, 12 subcategories, 5 risks", "PASS"],
        ["validate.py", "40/40 AMFI match → reports/data_quality_summary.csv", "PASS"],
        ["requirements.txt", "9 dependencies documented; pip check passed (0 issues)", "PASS"],
        ["sql/01_create_tables.sql", "10 PostgreSQL tables with PK/FK & CHECK constraints", "PASS"],
        ["EDA & Visualization Suite", "eda.py + 8 visualize_*.py → 16 PNG charts & CSV stats", "PASS"],
        ["README.md", "Comprehensive docs, findings & Day 1 execution log", "PASS"],
    ]
    add_styled_table(
        s22,
        d_headers,
        d_rows,
        x=0.55,
        y=1.52,
        w=8.10,
        h=4.68,
        col_widths=[2.45, 4.55, 1.10],
        font_size=9.3,
        header_size=9.5,
        alignments=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        status_col=2,
        row_height=0.45,
    )

    # Right: Execution commands + Commit snapshot
    add_rect(s22, 8.90, 1.52, 3.88, 2.52, fill=CODE_BG, line=RGBColor(0x21, 0x35, 0x50), line_pt=0.9, rounded=True, radius=0.04)
    add_rect(s22, 8.90, 1.52, 3.88, 0.38, fill=TEAL)
    add_text(s22, "DAY 1 EXECUTION COMMANDS", 9.08, 1.60, 3.55, 0.22, size=9.0, bold=True, color=WHITE)
    cmds = (
        "# Activate virtual environment\n"
        "source .venv/bin/activate\n\n"
        "# Run Day 1 ETL pipeline\n"
        "python data_ingestion.py\n"
        "python live_nav_fetch.py\n"
        "python explore_fund_master.py\n"
        "python validate.py\n\n"
        "# Verify dependency health\n"
        "pip check"
    )
    add_text(s22, cmds, 9.10, 2.02, 3.50, 1.88, size=8.6, color=CODE_FG, font_name=MONO, line_spacing=1.28)

    # Commit & Readiness card
    add_rect(s22, 8.90, 4.24, 3.88, 1.96, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True, radius=0.04)
    add_rect(s22, 8.90, 4.24, 3.88, 0.38, fill=NAVY)
    add_text(s22, "VERIFICATION SNAPSHOT", 9.08, 4.32, 3.55, 0.22, size=9.0, bold=True, color=WHITE)
    add_bullets(
        s22,
        [
            ("Latest Commit:", "beb9c4f (main)\n\"Day 1: Data ingestion complete\""),
            ("Live NAV Output:", "6/6 schemes • 20,619 rows"),
            ("AMFI Integrity:", "40/40 matched • 0 missing"),
            ("Dependencies:", "pip check → 0 conflicts"),
        ],
        9.08,
        4.76,
        3.52,
        1.32,
        size=9.2,
        accent_color=PASS_FG,
        space_after=6.5,
        line_spacing=1.18,
    )

    # Bottom banner
    add_rect(s22, 0.55, 6.36, 12.23, 0.50, fill=PASS_BG, line=PASS_FG, line_pt=0.8, rounded=True, radius=0.10)
    add_text(
        s22,
        "✓  DAY 1 STATUS: COMPLETE — All ingestion, live API extraction, schema design, AMFI validation, and visualization deliverables verified and pushed to GitHub.",
        0.75,
        6.42,
        11.83,
        0.38,
        size=10.0,
        bold=True,
        color=PASS_FG,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
    )

    # =========================================================================
    # SLIDE 23 — GitHub Repository & Conclusion (Dark Navy Hero Bookend)
    # =========================================================================
    s23 = prs.slides.add_slide(blank)
    set_slide_bg(s23, NAVY)
    add_rect(s23, 0, 0, 0.18, 7.5, fill=GOLD)
    add_rect(s23, 0.18, 0, 13.153, 0.08, fill=TEAL)

    add_text(s23, "13  •  REPOSITORY & WRAP-UP", 0.72, 0.42, 8.0, 0.28, size=10, bold=True, color=GOLD)
    add_text(s23, "GitHub Repository & Conclusion", 0.72, 0.70, 11.8, 0.56, size=30, bold=True, color=WHITE)
    add_rect(s23, 0.72, 1.34, 11.88, 0.02, fill=RGBColor(0x28, 0x45, 0x6A))

    # Left card: GitHub Repository & Setup
    add_rect(s23, 0.72, 1.66, 5.75, 4.92, fill=NAVY_MID, line=RGBColor(0x2B, 0x4B, 0x73), line_pt=1.0, rounded=True, radius=0.04)
    add_rect(s23, 0.72, 1.66, 5.75, 0.44, fill=TEAL)
    add_text(s23, "PROJECT REPOSITORY & QUICK START", 0.94, 1.76, 5.3, 0.24, size=9.8, bold=True, color=WHITE)

    add_text(s23, "GitHub URL", 0.98, 2.28, 5.2, 0.24, size=9.0, bold=True, color=GOLD)
    add_rect(s23, 0.98, 2.54, 5.22, 0.48, fill=CODE_BG, line=TEAL, line_pt=0.75, rounded=True, radius=0.10)
    add_text(s23, "https://github.com/anupkumar1911/Mutual_Fund_Analytics", 1.12, 2.63, 4.94, 0.30, size=9.8, bold=True, color=WHITE, font_name=MONO, valign=MSO_ANCHOR.MIDDLE)

    add_text(s23, "Branch: main   •   Latest Commit: beb9c4f (Day 1: Data ingestion complete)", 0.98, 3.12, 5.22, 0.24, size=8.8, color=TEXT_SOFT)

    add_text(s23, "Reproduce Locally", 0.98, 3.52, 5.2, 0.24, size=9.5, bold=True, color=GOLD)
    add_rect(s23, 0.98, 3.80, 5.22, 2.04, fill=CODE_BG, rounded=True, radius=0.06)
    setup_cmd = (
        "git clone https://github.com/anupkumar1911/Mutual_Fund_Analytics.git\n"
        "cd Mutual_Fund_Analytics\n"
        "python3 -m venv .venv && source .venv/bin/activate\n"
        "pip install -r requirements.txt\n"
        "psql -d mutual_fund_analytics -f sql/01_create_tables.sql\n"
        "python validate.py"
    )
    add_text(s23, setup_cmd, 1.14, 4.00, 4.92, 1.66, size=7.8, color=CODE_FG, font_name=MONO, line_spacing=1.42)

    add_text(
        s23,
        "Deck Generator: build_presentation.py  •  All charts embedded from reports/",
        0.98,
        6.06,
        5.22,
        0.28,
        size=8.6,
        italic=True,
        color=TEXT_SOFT,
    )

    # Right card: Key Conclusions & Next Steps
    add_rect(s23, 6.76, 1.66, 5.84, 3.24, fill=NAVY_MID, line=RGBColor(0x2B, 0x4B, 0x73), line_pt=1.0, rounded=True, radius=0.04)
    add_rect(s23, 6.76, 1.66, 5.84, 0.44, fill=GOLD)
    add_text(s23, "CORE CONCLUSIONS & KEY TAKEAWAYS", 6.98, 1.76, 5.4, 0.24, size=9.8, bold=True, color=NAVY)
    add_bullets(
        s23,
        [
            ("Verified Data Foundation:", "87,533 records across 10 PostgreSQL tables with 40/40 AMFI code matches, 0 duplicates, and 99.998% completeness."),
            ("Return vs. Risk Clarity:", "Small Cap led 3-year returns (21.69% avg) while Liquid funds topped Sharpe ratios (5.14–7.68) on ultra-low volatility."),
            ("Cost Advantage:", "Direct plans averaged lower expense ratios (0.780%) than Regular plans (1.351%) across the 40-scheme sample."),
            ("Retail SIP Momentum:", "SIPs drove 60.15% of transactions; monthly inflows climbed +169% to ₹31,002 Cr; top 3 AMCs held 51.86% of AUM."),
            ("Young Investor Base:", "Investors aged 26–35 generated 41.07% of all transactions—led by disciplined, long-horizon recurring allocations."),
        ],
        7.00,
        2.26,
        5.36,
        2.50,
        size=9.7,
        color=WHITE,
        accent_color=GOLD,
        space_after=7.5,
        line_spacing=1.20,
    )

    # Next Phase Roadmap Card
    add_rect(s23, 6.76, 5.10, 5.84, 1.48, fill=NAVY_MID, line=TEAL, line_pt=0.9, rounded=True, radius=0.04)
    add_text(s23, "NEXT STEPS (PHASE 2 ROADMAP)", 7.00, 5.24, 5.36, 0.24, size=9.2, bold=True, color=TEAL)
    next_steps = [
        ("01", "Interactive BI\nDashboard"),
        ("02", "Verify AMFI\nCode 119092"),
        ("03", "Portfolio Sector\n& Alpha Analysis"),
        ("04", "Automated Daily\nNAV Pipeline"),
    ]
    for i, (n, lbl) in enumerate(next_steps):
        nx = 7.00 + i * 1.36
        add_rect(s23, nx, 5.56, 1.26, 0.80, fill=RGBColor(0x0D, 0x24, 0x40), line=RGBColor(0x28, 0x4B, 0x70), line_pt=0.7, rounded=True, radius=0.10)
        add_text(s23, n, nx, 5.62, 1.26, 0.22, size=8.5, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
        add_text(s23, lbl, nx, 5.84, 1.26, 0.44, size=8.0, color=TEXT_SOFT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15)

    add_text(
        s23,
        "Thank You!   •   Disclaimer: Analytical findings are descriptive results from available datasets and do not constitute investment advice.   |   Slide 23 of 23",
        0.72,
        6.92,
        11.88,
        0.28,
        size=8.8,
        color=TEXT_SOFT,
        align=PP_ALIGN.CENTER,
    )

    prs.save(str(OUTPUT_PATH))
    return OUTPUT_PATH


if __name__ == "__main__":
    out = build_presentation()
    print(f"Presentation saved successfully to: {out}")
