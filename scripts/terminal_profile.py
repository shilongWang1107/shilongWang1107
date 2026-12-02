"""Render the desktop and mobile Neofetch-style README cards."""

from __future__ import annotations

from html import escape
from pathlib import Path

PORTRAIT_PATH = Path(__file__).resolve().parent.parent / "assets" / "profile-portrait.txt"
COLUMNS = 50


def portrait(x: int, y: int, size: float, leading: float) -> str:
    lines = PORTRAIT_PATH.read_text(encoding="utf-8").strip("\n").splitlines()
    rows = [
        f'<tspan x="{x}" y="{y + index * leading:.1f}">{escape(line)}</tspan>'
        for index, line in enumerate(lines)
    ]
    return (
        f'<text class="portrait" style="font-size: {size}px" xml:space="preserve">'
        + "".join(rows)
        + "</text>"
    )


def section(x: int, y: int, title: str, glyph_width: float) -> str:
    left = x + (len(title) + 2) * glyph_width
    right = x + COLUMNS * glyph_width
    return (
        f'<text x="{x}" y="{y}" class="heading">{escape(title)}</text>'
        f'<path d="M{left:.1f} {y - 5}H{right:.1f}" class="rule"/>'
    )


def field(x: int, y: int, key: str, value: str) -> str:
    dots = "." * (COLUMNS - len(key) - len(value) - 2)
    return (
        f'<text x="{x}" y="{y}" xml:space="preserve">'
        f'<tspan class="key">{escape(key)}</tspan>'
        f'<tspan class="dots"> {dots} </tspan>'
        f'<tspan class="value">{escape(value)}</tspan></text>'
    )


def terminal_card(repos: int, stars: int, followers: int, *, compact: bool = False) -> str:
    groups = (
        ("shilongWang1107", (
            ("Name", "Shilong Wang"),
            ("Role", "Ph.D. student"),
            ("University", "Yunnan University"),
            ("Tools", "Python, PyTorch, NumPy, LaTeX, Git"),
        )),
        ("Research", (
            ("Focus", "Spatial transcriptomics"),
            ("Focus.ML", "Cross-modal analysis / Few-shot learning"),
            ("Paper", "StyleDecon / AAAI 2027"),
        )),
        ("Contact", (
            ("Website", "shilongwang1107.github.io"),
            ("Email", "wangshilong001107@outlook.com"),
        )),
        ("GitHub Stats", (
            ("Source repos", f"{repos:,}"),
            ("Stars", f"{stars:,}"),
            ("Followers", f"{followers:,}"),
        )),
    )
    if compact:
        width, height = 430, 642
        x, y, size, step, gap = 22, 281, 12.6, 20, 14
        art = portrait(115, 24, 3.85, 3.75)
    else:
        width, height = 985, 488
        x, y, size, step, gap = 460, 39, 15.8, 24, 16
        art = portrait(61, 27, 6.52, 6.85)

    body = [art]
    for title, fields in groups:
        body.append(section(x, y, title, size * .6))
        for key, value in fields:
            y += step
            body.append(field(x, y, key, value))
        y += step + gap

    body_markup = "\n  ".join(body)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">Shilong Wang’s terminal profile</title>
  <desc id="desc">ASCII portrait of Shilong Wang, Ph.D. student at Yunnan University. GitHub activity for public, non-fork repositories: {repos:,} projects, {stars:,} stars, and {followers:,} followers.</desc>
  <style>
    text {{ font-family: SFMono-Regular, Consolas, "Liberation Mono", Menlo, monospace; }}
    text {{ font-size: {size}px; }}
    .portrait {{ fill: #cdd5e0; }}
    .heading {{ fill: #dce3ec; font-weight: 600; }}
    .key {{ fill: #edaa70; }}
    .value {{ fill: #bbd8f2; }}
    .dots {{ fill: #748496; }}
    .rule {{ fill: none; stroke: #738497; stroke-width: 1; }}
  </style>
  <rect width="{width}" height="{height}" rx="13" fill="#191f27"/>
  {body_markup}
</svg>
'''
