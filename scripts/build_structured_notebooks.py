from __future__ import annotations

from html import escape

import numpy as np


def _scale(value: float, source_min: float, source_max: float, target_min: float, target_max: float) -> float:
    if source_max == source_min:
        return (target_min + target_max) / 2
    return target_min + (value - source_min) * (target_max - target_min) / (source_max - source_min)


def bar_svg(df, label_col: str, value_col: str, title: str, error_col: str | None = None) -> str:
    rows = df[[label_col, value_col] + ([error_col] if error_col else [])].dropna(subset=[label_col, value_col])
    rows = rows.reset_index(drop=True)

    width = 760
    left = 150
    right = 40
    top = 55
    row_h = 46
    height = top + 40 + max(1, len(rows)) * row_h
    plot_w = width - left - right
    values = rows[value_col].astype(float).to_numpy()
    errors = rows[error_col].fillna(0).astype(float).to_numpy() if error_col else np.zeros(len(rows))
    max_value = float(np.nanmax(values + errors)) if len(values) else 1.0
    max_value = max(max_value, 1e-9)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<style>text{font-family:Arial,sans-serif;font-size:13px}.title{font-size:18px;font-weight:700}.axis{fill:#555}.label{font-weight:600}</style>',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text class="title" x="{width / 2}" y="28" text-anchor="middle">{escape(title)}</text>',
        f'<line x1="{left}" y1="{top - 10}" x2="{left}" y2="{height - 35}" stroke="#555"/>',
        f'<line x1="{left}" y1="{height - 35}" x2="{width - right}" y2="{height - 35}" stroke="#555"/>',
    ]

    for i, row in rows.iterrows():
        value = float(row[value_col])
        err = float(row[error_col]) if error_col and not np.isnan(float(row[error_col])) else 0.0
        y = top + i * row_h
        bar_w = _scale(value, 0, max_value, 0, plot_w)
        err_x = left + _scale(value + err, 0, max_value, 0, plot_w)
        value_x = left + bar_w
        parts.extend(
            [
                f'<text class="label" x="{left - 10}" y="{y + 20}" text-anchor="end">{escape(str(row[label_col]))}</text>',
                f'<rect x="{left}" y="{y}" width="{bar_w:.2f}" height="26" fill="#4c78a8"/>',
                f'<text x="{value_x + 6}" y="{y + 18}" fill="#222">{value:.3f}</text>',
            ]
        )
        if error_col:
            parts.extend(
                [
                    f'<line x1="{err_x:.2f}" y1="{y + 2}" x2="{err_x:.2f}" y2="{y + 24}" stroke="#222"/>',
                    f'<line x1="{value_x:.2f}" y1="{y + 13}" x2="{err_x:.2f}" y2="{y + 13}" stroke="#222"/>',
                ]
            )

    parts.append("</svg>")
    return "\n".join(parts)


def curve_svg(df, title: str, x_col: str = "start", y_col: str = "consonance") -> str:
    if x_col not in df.columns:
        x_col = "offset" if "offset" in df.columns else df.columns[0]
    rows = df[[x_col, y_col]].dropna().reset_index(drop=True)

    width = 820
    height = 360
    left = 60
    right = 25
    top = 50
    bottom = 45
    plot_w = width - left - right
    plot_h = height - top - bottom

    x = rows[x_col].astype(float).to_numpy()
    y = rows[y_col].astype(float).to_numpy()
    if len(rows) == 0:
        points = ""
        x_min = x_max = y_min = y_max = 0.0
    else:
        x_min, x_max = float(np.min(x)), float(np.max(x))
        y_min, y_max = float(np.min(y)), float(np.max(y))
        pad = (y_max - y_min) * 0.08 or 1.0
        y_min -= pad
        y_max += pad
        points = " ".join(
            f"{_scale(xv, x_min, x_max, left, left + plot_w):.2f},{_scale(yv, y_min, y_max, top + plot_h, top):.2f}"
            for xv, yv in zip(x, y)
        )

    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<style>text{font-family:Arial,sans-serif;font-size:13px}.title{font-size:18px;font-weight:700}.axis{fill:#555}</style>',
            '<rect width="100%" height="100%" fill="white"/>',
            f'<text class="title" x="{width / 2}" y="28" text-anchor="middle">{escape(title)}</text>',
            f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#555"/>',
            f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#555"/>',
            f'<polyline points="{points}" fill="none" stroke="#4c78a8" stroke-width="2"/>',
            f'<text class="axis" x="{left}" y="{height - 12}" text-anchor="middle">{escape(str(round(x_min, 2)))}</text>',
            f'<text class="axis" x="{left + plot_w}" y="{height - 12}" text-anchor="middle">{escape(str(round(x_max, 2)))}</text>',
            f'<text class="axis" x="18" y="{top}" text-anchor="middle">{escape(str(round(y_max, 2)))}</text>',
            f'<text class="axis" x="18" y="{top + plot_h}" text-anchor="middle">{escape(str(round(y_min, 2)))}</text>',
            "</svg>",
        ]
    )


def split_dot_svg(df, label_col: str, value_col: str, title: str) -> str:
    rows = df[[label_col, value_col]].dropna().reset_index(drop=True)
    midpoint = int(np.ceil(len(rows) / 2))
    panels = [rows.iloc[:midpoint].reset_index(drop=True), rows.iloc[midpoint:].reset_index(drop=True)]

    width = 920
    panel_w = width / 2
    left_pad = 130
    right_pad = 35
    top = 55
    row_h = 26
    height = top + 35 + max(1, max(len(panel) for panel in panels)) * row_h
    values = rows[value_col].astype(float).to_numpy()
    v_min = float(np.min(values)) if len(values) else 0.0
    v_max = float(np.max(values)) if len(values) else 1.0

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<style>text{font-family:Arial,sans-serif;font-size:12px}.title{font-size:18px;font-weight:700}.label{font-weight:600}</style>',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text class="title" x="{width / 2}" y="28" text-anchor="middle">{escape(title)}</text>',
    ]

    for panel_index, panel in enumerate(panels):
        x0 = panel_index * panel_w
        axis_x1 = x0 + left_pad
        axis_x2 = x0 + panel_w - right_pad
        parts.append(f'<line x1="{axis_x1}" y1="{height - 28}" x2="{axis_x2}" y2="{height - 28}" stroke="#555"/>')
        for i, row in panel.iterrows():
            y = top + i * row_h
            x = _scale(float(row[value_col]), v_min, v_max, axis_x1, axis_x2)
            parts.extend(
                [
                    f'<text class="label" x="{axis_x1 - 8}" y="{y + 4}" text-anchor="end">{escape(str(row[label_col]))}</text>',
                    f'<circle cx="{x:.2f}" cy="{y}" r="4.5" fill="#f58518"/>',
                    f'<text x="{x + 8:.2f}" y="{y + 4}" fill="#333">{float(row[value_col]):.2f}</text>',
                ]
            )

    parts.append("</svg>")
    return "\n".join(parts)


def permutation_pvalue(first, second, n_permutations: int = 10000, seed: int = 42) -> float:
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    first = first[~np.isnan(first)]
    second = second[~np.isnan(second)]
    if len(first) == 0 or len(second) == 0:
        return float("nan")

    observed = abs(float(np.mean(first) - np.mean(second)))
    pooled = np.concatenate([first, second])
    n_first = len(first)
    rng = np.random.default_rng(seed)
    count = 0

    for _ in range(n_permutations):
        permuted = rng.permutation(pooled)
        diff = abs(float(np.mean(permuted[:n_first]) - np.mean(permuted[n_first:])))
        if diff >= observed:
            count += 1

    return (count + 1) / (n_permutations + 1)
