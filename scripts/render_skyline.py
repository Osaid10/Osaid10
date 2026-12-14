#!/usr/bin/env python3
"""Render the last year of contributions as an isometric skyline SVG.

Replaces the snake. Same rules as the header and stats cards: one template
for both colour schemes, committed to this repo rather than hotlinked, pure
SVG + CSS so it animates inside an <img> with no JavaScript.

Each day is a block; its height follows that day's contribution count. On
load the blocks drop into place in a diagonal wave, then a pulse of light
runs through the city week by week, forever. Readers who ask their OS for
reduced motion get the finished city, still.
"""

import json
import math
import os
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

USER = "Osaid10"
W, H = 1000, 340

# Projection: one step along the week axis and one along the weekday axis.
WEEK = (12.6, 3.3)
DAY = (-10.4, 6.2)
ORIGIN = (318, 78)          # back corner of the first week's Sunday
INSET = 0.80                # block footprint as a share of its cell
MAX_H = 58                  # tallest tower, px

THEMES = {
    "dark": {
        "bg": "#0D1117", "panel": "#0F1621", "border": "#21262D",
        "text": "#E6EDF3", "muted": "#8B949E", "accent": "#00E5FF",
        "floor": "#161E29", "floor_edge": "#1E2835",
        # contribution levels 1-4: top-face colour
        "levels": ["#0B4F63", "#0A7F99", "#08B4D1", "#00E5FF"],
        "flash": "#B8F7FF", "shade_l": 0.62, "shade_r": 0.42, "glow": 0.13,
    },
    "light": {
        "bg": "#FFFFFF", "panel": "#F6F8FA", "border": "#D0D7DE",
        "text": "#1F2328", "muted": "#59636E", "accent": "#0E7490",
        "floor": "#E9EEF2", "floor_edge": "#DCE3E9",
        "levels": ["#9FDCE8", "#4FBFD6", "#1696B3", "#0E6A84"],
        "flash": "#FFFFFF", "shade_l": 0.78, "shade_r": 0.62, "glow": 0.08,
    },
}

FONT = ("ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',"
        "Roboto,Helvetica,Arial,sans-serif")
MONO = ("ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,"
        "'Liberation Mono',monospace")

LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2,
         "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}
"""


# --------------------------------------------------------------------- data

def fetch(token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}",
                 "Content-Type": "application/json",
                 "User-Agent": f"{USER}-profile-skyline"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise RuntimeError(body["errors"])
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def streaks(days: list[dict]) -> tuple[int, int]:
    """Longest and current run of days with at least one contribution."""
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    # Today may simply not have happened yet; don't let it break the streak.
    tail = days[:-1] if days and not days[-1]["contributionCount"] else days
    current = 0
    for d in reversed(tail):
        if not d["contributionCount"]:
            break
        current += 1
    return longest, current


def summarize(cal: dict) -> dict:
    weeks = [w["contributionDays"] for w in cal["weeks"]]
    days = [d for w in weeks for d in w]
    best = max(days, key=lambda d: d["contributionCount"])
    longest, current = streaks(days)
    return {
        "weeks": weeks,
        "total": cal["totalContributions"],
        "active": sum(1 for d in days if d["contributionCount"]),
        "longest": longest,
        "current": current,
        "best": best,
        "peak": best["contributionCount"] or 1,
    }


# ------------------------------------------------------------------ drawing

def shade(hex_color: str, k: float) -> str:
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return f"#{int(r * k):02X}{int(g * k):02X}{int(b * k):02X}"


def pt(w: float, d: float, lift: float = 0.0) -> tuple[float, float]:
    return (ORIGIN[0] + w * WEEK[0] + d * DAY[0],
            ORIGIN[1] + w * WEEK[1] + d * DAY[1] - lift)


def poly(points, cls: str = "", fill: str = "") -> str:
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    attrs = f' class="{cls}"' if cls else ""
    attrs += f' fill="{fill}"' if fill else ""
    return f"<polygon{attrs} points=\"{p}\"/>"


def block(w: int, d: int, h: float) -> dict[str, list]:
    """The visible faces of one block, inset inside its grid cell."""
    lo, hi = (1 - INSET) / 2, (1 + INSET) / 2
    back, right = pt(w + lo, d + lo), pt(w + hi, d + lo)
    front, left = pt(w + hi, d + hi), pt(w + lo, d + hi)
    up = lambda p: (p[0], p[1] - h)  # noqa: E731
    return {
        "top": [up(back), up(right), up(front), up(left)],
        "left": [left, front, up(front), up(left)],
        "right": [front, right, up(right), up(front)],
    }


def height(count: int, peak: int) -> float:
    # sqrt keeps one huge day from flattening everything else
    return 5 + math.sqrt(count / peak) * (MAX_H - 5)


def render(data: dict, theme: str) -> str:
    c = THEMES[theme]
    weeks = data["weeks"]

    cells = []
    for w, week in enumerate(weeks):
        for day in week:
            cells.append((w, day["weekday"], day))
    cells.sort(key=lambda t: (t[0] + t[1], t[0]))  # painter's order, back first

    floor, towers = [], []
    for w, d, day in cells:
        lvl = LEVEL.get(day["contributionLevel"], 0)
        if lvl == 0 or not day["contributionCount"]:
            floor.append(poly(block(w, d, 0)["top"]))
            continue
        top = c["levels"][lvl - 1]
        f = block(w, d, height(day["contributionCount"], data["peak"]))
        drop = (w + d * 1.6) * 0.028
        pulse = w * 0.085
        towers.append(
            f'<g class="b" style="animation-delay:{drop:.2f}s">'
            f'<title>{day["date"]}: {day["contributionCount"]}</title>'
            + poly(f["left"], fill=shade(top, c["shade_l"]))
            + poly(f["right"], fill=shade(top, c["shade_r"]))
            + f'<polygon class="t l{lvl}" style="animation-delay:{pulse:.2f}s" points="'
            + " ".join(f"{x:.1f},{y:.1f}" for x, y in f["top"]) + '"/>'
            + "</g>")

    # Month ticks along the front (Saturday) edge of the grid.
    months, seen = [], None
    for w, week in enumerate(weeks):
        first = date.fromisoformat(week[0]["date"])
        if first.month != seen and week[0]["weekday"] == 0 and first.day <= 7 and w > 0:
            x, y = pt(w + 0.5, 7.6)
            months.append(
                f'<text x="{x:.1f}" y="{y + 9:.1f}" class="mo">'
                f'{first.strftime("%b").upper()}</text>')
        seen = first.month

    best = data["best"]
    bd = date.fromisoformat(best["date"])
    best_day = f"{bd:%b} {bd.day}"

    stats = [
        (f'{data["total"]:,}', "CONTRIBUTIONS"),
        (f'{data["active"]}', "ACTIVE DAYS"),
        (f'{data["longest"]}d', "LONGEST STREAK"),
        (f'{data["current"]}d', "CURRENT STREAK"),
    ]
    stat_svg = []
    for i, (value, label) in enumerate(stats):
        x = 44
        y = 96 + i * 52
        stat_svg.append(
            f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="26" font-weight="700" '
            f'fill="{c["text"]}">{value}</text>'
            f'<text x="{x}" y="{y + 18}" font-family="{FONT}" font-size="9.5" font-weight="600" '
            f'letter-spacing="1" fill="{c["muted"]}">{label}</text>')

    lvl_css = "\n    ".join(
        f".l{i + 1} {{ fill: {col}; animation: f{i + 1} 7s ease-in-out infinite; }}\n"
        f"    @keyframes f{i + 1} {{ 0%, 9%, 100% {{ fill: {col}; }} "
        f"4% {{ fill: {c['flash']}; }} }}"
        for i, col in enumerate(c["levels"]))

    legend = "".join(
        f'<rect x="{82 + i * 15}" y="{H - 24}" width="11" height="11" rx="2.5" fill="{col}"/>'
        for i, col in enumerate([c["floor"]] + c["levels"]))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"
     viewBox="0 0 {W} {H}" role="img"
     aria-label="{data['total']:,} contributions in the last year, drawn as an isometric skyline">
  <defs>
    <linearGradient id="p" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c['panel']}"/>
      <stop offset="1" stop-color="{c['bg']}"/>
    </linearGradient>
    <radialGradient id="g" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{c['accent']}" stop-opacity="{c['glow']}"/>
      <stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <style>
    .b {{ animation: drop .7s cubic-bezier(.2,.9,.25,1.15) both; }}
    @keyframes drop {{
      from {{ opacity: 0; transform: translateY(-46px); }}
      to   {{ opacity: 1; transform: none; }}
    }}
    {lvl_css}
    .floor polygon {{ fill: {c['floor']}; stroke: {c['floor_edge']}; stroke-width: .6; }}
    .mo {{ font-family: {MONO}; font-size: 9px; letter-spacing: 1.2px;
           fill: {c['muted']}; text-anchor: middle; }}
    @media (prefers-reduced-motion: reduce) {{
      .b, .t {{ animation: none !important; }}
    }}
  </style>

  <rect width="{W}" height="{H}" rx="14" fill="url(#p)"/>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="13.5"
        fill="none" stroke="{c['border']}"/>
  <ellipse cx="640" cy="200" rx="400" ry="130" fill="url(#g)"/>

  <rect x="44" y="34" width="3" height="20" rx="1.5" fill="{c['accent']}"/>
  <text x="58" y="49" font-family="{MONO}" font-size="12" font-weight="600"
        letter-spacing="2.6" fill="{c['accent']}">LAST 12 MONTHS</text>
  {''.join(stat_svg)}
  <text x="44" y="292" font-family="{FONT}" font-size="10.5" fill="{c['muted']}">busiest day · {best_day} · {best['contributionCount']}</text>

  <g class="floor">{''.join(floor)}</g>
  <g>{''.join(towers)}</g>
  {''.join(months)}

  <text x="44" y="{H - 15}" font-family="{FONT}" font-size="10" fill="{c['muted']}">less</text>
  {legend}
  <text x="{82 + 5 * 15 + 4}" y="{H - 15}" font-family="{FONT}" font-size="10" fill="{c['muted']}">more</text>
</svg>
"""


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("set GITHUB_TOKEN (locally: GITHUB_TOKEN=$(gh auth token))", file=sys.stderr)
        return 1
    try:
        data = summarize(fetch(token))
    except (urllib.error.URLError, RuntimeError) as exc:
        print(f"calendar fetch failed, keeping existing skyline: {exc}", file=sys.stderr)
        return 1

    root = Path(__file__).resolve().parent.parent
    (root / "docs").mkdir(exist_ok=True)
    # Same data for the interactive 3D page in docs/ (served by GitHub Pages).
    (root / "docs" / "contributions.json").write_text(json.dumps({
        "total": data["total"], "active": data["active"],
        "longest": data["longest"], "current": data["current"],
        "best": {"date": data["best"]["date"], "count": data["best"]["contributionCount"]},
        "weeks": [[[d["date"], d["weekday"], d["contributionCount"],
                    LEVEL.get(d["contributionLevel"], 0)] for d in w]
                  for w in data["weeks"]],
    }, separators=(",", ":")), encoding="utf-8")
    print("wrote docs/contributions.json")

    print(f"total={data['total']} active={data['active']} "
          f"longest={data['longest']} current={data['current']} peak={data['peak']}")
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        path = out / f"skyline-{theme}.svg"
        path.write_text(render(data, theme), encoding="utf-8")
        print(f"wrote assets/skyline-{theme}.svg ({path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
