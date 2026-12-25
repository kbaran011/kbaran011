"""Draw the last year of GitHub contributions as light and dark SVGs."""
import json
import os
import urllib.request
from datetime import date

USER = os.environ.get("GH_USER", "kbaran011")
QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}"""
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e",
              "cells": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1",
             "cells": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]},
}
STEP, CELL, LEFT, TOP, WIDTH = 15, 12, 34, 92, 840
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def fetch():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def longest_streak(counts):
    best = run = 0
    for count in counts:
        run = run + 1 if count else 0
        best = max(best, run)
    return best


def draw(calendar, theme):
    weeks = calendar["weeks"]
    counts = [d["contributionCount"] for w in weeks for d in w["contributionDays"]]
    stats = [
        (f"{calendar['totalContributions']:,}", "contributions in the last year"),
        (str(sum(c > 0 for c in counts)), "active days"),
        (f"{longest_streak(counts)} days", "longest streak"),
        (str(max(counts)), "most in one day"),
    ]
    label = ", ".join(f"{name}: {value}" for value, name in stats)
    height = TOP + 7 * STEP + 28
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" '
        f'width="{WIDTH}" height="{height}" role="img" aria-label="{label}">',
        f"<style>text{{font-family:{FONT};fill:{theme['muted']};font-size:11px}}"
        f".v{{font-size:22px;font-weight:600;fill:{theme['text']}}}.l{{font-size:12px}}"
        "@media (prefers-reduced-motion:no-preference){.w{animation:in .5s ease-out backwards}"
        "@keyframes in{from{opacity:.3}}}</style>",
    ]
    for x, (value, name) in zip((LEFT, 290, 450, 620), stats):
        out.append(f'<text class="v" x="{x}" y="24">{value}</text>'
                   f'<text class="l" x="{x}" y="43">{name}</text>')
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="4" y="{TOP + row * STEP + 10}">{name}</text>')

    starts = [date.fromisoformat(w["contributionDays"][0]["date"]) for w in weeks]
    for i, week in enumerate(weeks):
        x = LEFT + i * STEP
        # Label a month where it starts, if there is room before the next label.
        new_month = i == 0 or starts[i].month != starts[i - 1].month
        if new_month and i + 2 < len(weeks) and starts[i + 2].month == starts[i].month:
            out.append(f'<text x="{x}" y="{TOP - 9}">{starts[i]:%b}</text>')
        out.append(f'<g class="w" style="animation-delay:{i * 18}ms">')
        for day in week["contributionDays"]:
            fill = theme["cells"][LEVELS.index(day["contributionLevel"])]
            out.append(f'<rect x="{x}" y="{TOP + day["weekday"] * STEP}" width="{CELL}" '
                       f'height="{CELL}" rx="2.5" fill="{fill}"/>')
        out.append("</g>")

    y = TOP + 7 * STEP + 8
    x = LEFT + len(weeks) * STEP - 3
    out.append(f'<text x="{x}" y="{y + 10}" text-anchor="end">More</text>')
    for n, fill in enumerate(reversed(theme["cells"])):
        out.append(f'<rect x="{x - 48 - n * STEP}" y="{y}" width="{CELL}" height="{CELL}" '
                   f'rx="2.5" fill="{fill}"/>')
    out.append(f'<text x="{x - 114}" y="{y + 10}" text-anchor="end">Less</text></svg>')
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    calendar = fetch()
    os.makedirs("assets", exist_ok=True)
    for name, theme in THEMES.items():
        with open(f"assets/activity-{name}.svg", "w") as f:
            f.write(draw(calendar, theme))
    print(calendar["totalContributions"], "contributions drawn")
