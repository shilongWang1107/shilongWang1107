"""Render the README's terminal profile using a checked-in ASCII portrait."""

from __future__ import annotations

from html import escape
from pathlib import Path

PORTRAIT_PATH = Path(__file__).resolve().parent.parent / "assets" / "profile-portrait.txt"


def text(x: int, y: int, content: str, css_class: str) -> str:
    return f'<text x="{x}" y="{y}" class="{css_class}">{escape(content)}</text>'


def portrait(x: int, y: int, size: float, leading: float) -> str:
    lines = PORTRAIT_PATH.read_text(encoding="utf-8").splitlines()
    rows = [
        f'<tspan x="{x}" y="{y + index * leading:.1f}">{escape(line)}</tspan>'
        for index, line in enumerate(lines)
    ]
    return (
        f'<text class="portrait" font-size="{size}" xml:space="preserve">'
        + "".join(rows)
        + "</text>"
    )


def terminal_card(repos: int, stars: int, followers: int, *, compact: bool = False) -> str:
    width, height = (400, 366) if compact else (800, 322)
    activity = f"{repos:,} projects  ·  {stars:,} stars  ·  {followers:,} followers"
    if compact:
        body = [
            portrait(24, 60, 6.9, 5.0),
            text(186, 84, "Shilong Wang", "name"),
            text(186, 108, "Ph.D. student", "value"),
            text(186, 129, "Yunnan University", "value"),
            text(186, 161, "Research", "label"),
            text(186, 183, "Spatial transcriptomics", "value"),
            text(186, 204, "Cross-modal analysis", "value"),
            '<path d="M24 234H376" class="rule"/>',
            text(24, 260, "Toolchain", "label"),
            text(24, 281, "Python / PyTorch / NumPy / LaTeX / Git", "value"),
            text(24, 316, "GitHub", "label"),
            text(24, 338, activity, "value"),
        ]
    else:
        body = [
            portrait(29, 61, 10.6, 7.05),
            '<path d="M256 62V293 M284 125H770 M284 257H770" class="rule"/>',
            text(284, 85, "Shilong Wang", "name"),
            text(284, 109, "Ph.D. student · Yunnan University", "value"),
            text(284, 152, "Research", "label"),
            text(389, 152, "Spatial transcriptomics / Cross-modal analysis", "value"),
            text(389, 174, "Few-shot class-incremental learning", "value"),
            text(284, 203, "Toolchain", "label"),
            text(389, 203, "Python / PyTorch / NumPy / LaTeX / Git", "value"),
            text(284, 232, "Paper", "label"),
            text(389, 232, "StyleDecon · AAAI 2027", "value"),
            text(284, 284, "GitHub", "label"),
            text(389, 284, activity, "value"),
        ]
    name_size = 22 if compact else 29
    text_size = 13 if compact else 14
    body_markup = "\n  ".join(body)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">Shilong Wang’s terminal profile</title>
  <desc id="desc">ASCII portrait of Shilong Wang, Ph.D. student at Yunnan University. Research includes spatial transcriptomics and cross-modal analysis. GitHub activity for public, non-fork repositories: {repos:,} projects, {stars:,} stars, and {followers:,} followers.</desc>
  <style>
    text {{ font-family: ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace; }}
    .name {{ font-size: {name_size}px; font-weight: 600; fill: #f0f6fc; }}
    .value {{ font-size: {text_size}px; fill: #ccd9e5; white-space: pre; }}
    .label {{ font-size: {text_size}px; fill: #edbc8d; }}
    .prompt {{ font-size: 13px; fill: #96ddc6; }}
    .portrait {{ fill: #87bdba; }}
    .rule {{ fill: none; stroke: #2b3d49; }}
  </style>
  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="11" fill="#101820" stroke="#344451"/>
  <path d="M12 1H{width - 12}Q{width - 1} 1 {width - 1} 12V39H1V12Q1 1 12 1Z" fill="#18232d"/>
  <path d="M1 39.5H{width - 1}" class="rule"/>
  {text(23, 25, "shilong@research:~$ profile", "prompt")}
  {body_markup}
</svg>
'''
