#!/usr/bin/env python3
"""Build the GitHub activity card (light and dark) from live GitHub data.

Run by the contribution-graph workflow, which publishes the output to the `output`
branch. Locally:  GITHUB_TOKEN=$(gh auth token) python3 scripts/build_stats.py dist
Standard library only; the look is shared with scripts/build_assets.py.
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_assets import THEMES, base_style, svg  # noqa: E402

USER = os.environ.get("GITHUB_USER", "Alex-Muhscience")
API = "https://api.github.com/graphql"

# Language colours: the brand's hues re-stepped so neighbours stay apart for
# colour-blind readers (checked with the dataviz palette validator), then grey for the rest.
LANG_COLOURS = {
    "dark": ["#3d8fd9", "#c98a1f", "#a07cf2", "#17a894", "#ef4f69"],
    "light": ["#005da6", "#c27400", "#7c3aed", "#0a8f80", "#d7263d"],
}
TOP_LANGS = 5


def query(q, **variables):
    req = urllib.request.Request(
        API,
        data=json.dumps({"query": q, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        out = json.load(resp)
    if out.get("errors"):
        raise SystemExit(f"GitHub API error: {out['errors']}")
    return out["data"]


PROFILE = """query($login:String!){user(login:$login){
  repositories(ownerAffiliations:OWNER,first:100,isFork:false,privacy:PUBLIC){totalCount nodes{
    languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
  contributionsCollection{totalPullRequestContributions contributionYears
    contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""

YEAR = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
  contributionsCollection(from:$from,to:$to){contributionCalendar{totalContributions
    weeks{contributionDays{date contributionCount}}}}}}"""


def days_of(calendar):
    return {d["date"]: d["contributionCount"] for w in calendar["weeks"] for d in w["contributionDays"]}


def collect():
    user = query(PROFILE, login=USER)["user"]
    cc = user["contributionsCollection"]
    recent = cc["contributionCalendar"]
    # Every year since the account opened, for the all-time total and the longest streak.
    every_day, all_time = {}, 0
    for year in cc["contributionYears"]:
        cal = query(YEAR, login=USER, **{"from": f"{year}-01-01T00:00:00Z", "to": f"{year}-12-31T23:59:59Z"})
        cal = cal["user"]["contributionsCollection"]["contributionCalendar"]
        all_time += cal["totalContributions"]
        every_day.update(days_of(cal))
    every_day.update(days_of(recent))

    today = datetime.now(timezone.utc).date()
    ordered = sorted((date.fromisoformat(k), v) for k, v in every_day.items() if date.fromisoformat(k) <= today)
    longest = run = 0
    for _, n in ordered:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # The current streak survives a quiet today: count back from yesterday if today is empty.
    counts = dict(ordered)
    day = today if counts.get(today) else today - timedelta(days=1)
    current = 0
    while counts.get(day):
        current += 1
        day -= timedelta(days=1)

    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in recent["weeks"]]
    week_starts = [w["contributionDays"][0]["date"] for w in recent["weeks"]]
    active = sum(1 for w in recent["weeks"] for d in w["contributionDays"] if d["contributionCount"])

    langs = Counter()
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            langs[edge["node"]["name"]] += edge["size"]
    return dict(
        year=recent["totalContributions"], all_time=all_time, since=min(cc["contributionYears"]),
        current=current, longest=longest, active=active, prs=cc["totalPullRequestContributions"],
        repos=user["repositories"]["totalCount"], weeks=weeks, week_starts=week_starts,
        langs=langs, updated=today.isoformat(),
    )


def card(t, theme, s):
    w, h = 1200, 470
    pad = 24
    body = f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'

    # Headline figures: four tiles across the top.
    tiles = [
        (f"{s['year']:,}", "contributions", "last 12 months"),
        (f"{s['all_time']:,}", "contributions", f"all time, since {s['since']}"),
        (f"{s['current']}", "day streak", "current"),
        (f"{s['longest']}", "day streak", "longest"),
    ]
    tw = (w - pad * 2 - 16 * 3) / 4
    for i, (value, unit, note) in enumerate(tiles):
        x = pad + i * (tw + 16)
        body += (
            f'<rect x="{x:.1f}" y="{pad}" width="{tw:.1f}" height="112" rx="12" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
            f'<rect x="{x + 22:.1f}" y="{pad}" width="36" height="3" rx="1.5" fill="{t["accent"]}"/>'
            f'<text class="s t" x="{x + 22:.1f}" y="{pad + 62}" font-size="40" font-weight="700" letter-spacing="-1">{value}'
            f'<tspan class="mu" dx="8" font-size="16" font-weight="500" letter-spacing="0">{unit}</tspan></text>'
            f'<text class="m mu" x="{x + 22:.1f}" y="{pad + 90}" font-size="13" letter-spacing=".4">{escape(note.upper())}</text>'
        )

    # Weekly contributions over the last year: one series, one hue, bars anchored to the baseline.
    cx, cy, cw, ch = pad, 168, 720, 278
    body += (
        f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
        f'<text class="s t" x="{cx + 22}" y="{cy + 34}" font-size="17" font-weight="600">Contributions per week</text>'
        f'<text class="s mu" x="{cx + cw - 22}" y="{cy + 34}" font-size="14" text-anchor="end">'
        f'{s["active"]} active days · {s["prs"]} pull requests · {s["repos"]} public repos</text>'
    )
    weeks = s["weeks"]
    peak = max(weeks) or 1
    px, py, pw, ph = cx + 56, cy + 62, cw - 78, ch - 106
    base = py + ph
    body += f'<text class="m mu" x="{px - 10}" y="{base + 4}" font-size="11.5" text-anchor="end">0</text>'
    for frac in (0.5, 1):  # recessive grid
        gy = base - ph * frac
        body += (
            f'<line x1="{px}" x2="{px + pw}" y1="{gy:.1f}" y2="{gy:.1f}" stroke="{t["stroke"]}" stroke-dasharray="2 5"/>'
            f'<text class="m mu" x="{px - 10}" y="{gy + 4:.1f}" font-size="11.5" text-anchor="end">{round(peak * frac)}</text>'
        )
    slot = pw / len(weeks)
    bw = max(slot - 3, 2)
    for i, n in enumerate(weeks):
        if not n:
            continue
        bh = max(ph * n / peak, 3)
        x, y = px + i * slot, base - bh
        r = min(2.5, bw / 2)
        # Rounded top, square foot on the baseline.
        body += (
            f'<path d="M{x:.1f},{base} V{y + r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} H{x + bw - r:.1f} '
            f'Q{x + bw:.1f},{y:.1f} {x + bw:.1f},{y + r:.1f} V{base} Z" fill="{t["accent"]}"><title>Week of {s["week_starts"][i]}: {n}</title></path>'
        )
    body += f'<line x1="{px}" x2="{px + pw}" y1="{base}" y2="{base}" stroke="{t["muted"]}" stroke-opacity=".5"/>'
    last_month = None
    for i, start in enumerate(s["week_starts"]):
        d = date.fromisoformat(start)
        if d.month != last_month and d.day <= 7 and i < len(weeks) - 2:
            body += f'<text class="m mu" x="{px + i * slot:.1f}" y="{base + 22}" font-size="11.5">{d.strftime("%b")}</text>'
        last_month = d.month

    # Languages in public repositories: one segmented bar, gaps between segments, a labelled legend.
    lx, lw = cx + cw + 16, w - pad - (cx + cw + 16)
    body += (
        f'<rect x="{lx}" y="{cy}" width="{lw}" height="{ch}" rx="12" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
        f'<text class="s t" x="{lx + 22}" y="{cy + 34}" font-size="17" font-weight="600">Languages</text>'
        f'<text class="s mu" x="{lx + lw - 22}" y="{cy + 34}" font-size="14" text-anchor="end">public repositories</text>'
    )
    total = sum(s["langs"].values()) or 1
    top = s["langs"].most_common(TOP_LANGS)
    rest = total - sum(v for _, v in top)
    rows = [(name, v, LANG_COLOURS[theme][k]) for k, (name, v) in enumerate(top)]
    if rest:
        rows.append(("Other", rest, t["muted"]))
    bx, by, bwid = lx + 22, cy + 56, lw - 44
    clip = f"langclip-{theme}"
    body += f'<clipPath id="{clip}"><rect x="{bx}" y="{by}" width="{bwid}" height="12" rx="6"/></clipPath><g clip-path="url(#{clip})">'
    x = bx
    for k, (name, v, colour) in enumerate(rows):
        seg = bwid * v / total
        gap = 2 if k < len(rows) - 1 else 0
        body += f'<rect x="{x:.1f}" y="{by}" width="{max(seg - gap, 0.5):.1f}" height="12" fill="{colour}"/>'
        x += seg
    body += "</g>"
    for k, (name, v, colour) in enumerate(rows):
        ry = by + 52 + k * 30
        body += (
            f'<rect x="{bx}" y="{ry - 11}" width="12" height="12" rx="3" fill="{colour}"/>'
            f'<text class="s t" x="{bx + 22}" y="{ry}" font-size="15">{escape(name)}</text>'
            f'<text class="m mu" x="{bx + bwid}" y="{ry}" font-size="14" text-anchor="end">{v / total * 100:.1f}%</text>'
        )

    body += (
        f'<text class="m mu" x="{w - pad}" y="{h - 8}" font-size="11" text-anchor="end" opacity=".8">'
        f'updated {s["updated"]} · private work counted where GitHub allows</text>'
    )
    langs = ", ".join(f"{n} {v / total * 100:.0f}%" for n, v, _ in rows)
    label = (
        f"GitHub activity: {s['year']:,} contributions in the last 12 months, {s['all_time']:,} since {s['since']}; "
        f"current streak {s['current']} days, longest {s['longest']} days; {s['active']} active days, "
        f"{s['prs']} pull requests, {s['repos']} public repositories. Languages: {langs}."
    )
    return svg(w, h, label, base_style(t), body)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
    out.mkdir(parents=True, exist_ok=True)
    stats = collect()
    for theme, tokens in THEMES.items():
        path = out / f"github-stats-{theme}.svg"
        path.write_text(card(tokens, theme, stats), encoding="utf-8")
        print(f"wrote {path}")
