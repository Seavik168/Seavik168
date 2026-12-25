"""Build self-contained, accessible charts from GitHub's public contributions calendar."""
from datetime import date, datetime, timedelta, timezone
from html import escape
from itertools import groupby
import json
import math
import os
from pathlib import Path
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'studio'
INK, PAPER, PINE, GOLD = '#112732', '#fcf5e4', '#00685f', '#ffcb62'
MONO = "ui-monospace,Menlo,Consolas,'Liberation Mono',monospace"
QUERY = """
query Calendar($start: DateTime!, $end: DateTime!) {
  user(login: "Seavik168") {
    contributionsCollection(from: $start, to: $end) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def last_saturday(today):
    # Always skip today, even when the script runs on Saturday.
    return today - timedelta(days=(today.weekday() + 1) % 7 + 1)


def calendar(end):
    start = end - timedelta(days=363)
    variables = {'start': f'{start}T00:00:00Z', 'end': f'{end}T23:59:59Z'}
    body = json.dumps({'query': QUERY, 'variables': variables}).encode()
    request = Request('https://api.github.com/graphql', data=body, headers={
        'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'],
        'Content-Type': 'application/json', 'User-Agent': 'Seavik168-profile'})
    with urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get('errors'):
        raise RuntimeError('Calendar unavailable. Keeping the previous charts.')
    weeks = data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    days = {d['date']: d['contributionCount'] for w in weeks for d in w['contributionDays']}
    # Fail on incomplete data rather than silently counting missing dates as zero.
    return [days[(start + timedelta(days=i)).isoformat()] for i in range(364)]


def label(x, y, value, size, color, anchor='start', bold=600):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{MONO}" font-size="{size}" '
            f'font-weight="{bold}" text-anchor="{anchor}">{escape(str(value))}</text>')


def panel(width, height, title, parts, animation=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">\n'
            f'<title>{escape(title)}</title>\n'
            f'<style>@media (prefers-reduced-motion:no-preference){{{animation}}}</style>\n'
            + '\n'.join(parts) + '\n</svg>\n')


def stats(days, end, mobile):
    run = max((len(list(g)) for active, g in groupby(days, key=bool) if active), default=0)
    values = [(f'{sum(days):,}', 'contributions'), (sum(x > 0 for x in days), 'active days'),
              (f'{run}d', 'longest streak'), (max(days), 'peak day')]
    w, h = (640, 206) if mobile else (1040, 112)
    parts = [f'<rect width="{w}" height="{h}" fill="{INK}" rx="14"/>']
    for i, (number, title) in enumerate(values):
        col, row = (i % 2, i // 2) if mobile else (i, 0)
        step = 320 if mobile else 260
        x, y = col * step + step // 2, row * 98
        if col:
            parts.append(f'<path d="M{x-step//2} {y+24}v62" stroke="#42606a"/>')
        parts.append(label(x, y+52, number, 36 if mobile else 35, GOLD, 'middle', 700))
        parts.append(label(x, y+82, title, 21 if mobile else 18, '#deeee9', 'middle', 400))
    alt = '52 weeks through ' + end.isoformat() + '. ' + ', '.join(f'{v} {k}' for v, k in values)
    return panel(w, h, alt, parts)


def activity(days, end, mobile):
    w, h = (640, 398) if mobile else (1040, 302)
    start = end - timedelta(days=363)
    dates = [start + timedelta(days=i) for i in range(364)]
    label_start = start.strftime('%d %b %Y')
    label_end = end.strftime('%d %b %Y')
    colors = ['#dfdeca', '#91cbb5', '#47a18c', '#126b65', '#133c47']
    parts = [f'<rect width="{w}" height="{h}" fill="{PAPER}" rx="14"/>']
    parts += [label(30, 40, '52 WEEKS', 21 if mobile else 18, PINE),
              label(w-30, 40, f'{label_start} – {label_end}', 19 if mobile else 17, INK, 'end')]
    scale = max(1, max(days))
    thresholds = [0, 1, max(2, math.ceil(.25*scale)), max(3, math.ceil(.5*scale)), max(4, math.ceil(.75*scale))]
    # The phone layout wraps at 26 columns so a day always remains distinct.
    cols, dx, dy, base = (26, 21.5, 15, 94) if mobile else (52, 18.2, 20, 97)
    for week in range(52):
        x, top = 65 + (week % cols) * dx, base + (week // cols)*143
        d = dates[week*7]
        if d.day <= 7:
            parts.append(label(min(round(x),w-44), top-17, d.strftime('%b'), 17 if mobile else 15, PINE))
        if week % cols == 0:
            for offset, short in ((1, 'M'), (3, 'W'), (5, 'F')):
                parts.append(label(30, top+offset*dy+5, short, 16, PINE))
        for day in range(7):
            i = week*7 + day
            count = days[i]
            level = max(j for j, cutoff in enumerate(thresholds) if count >= cutoff)
            radius = (3.3 if mobile else 3.8) + (0.8 if mobile else 1.03) * level
            parts.append(f'<circle cx="{x:.1f}" cy="{top+day*dy}" r="{radius:.1f}" fill="{colors[level]}"/>')
    y = h - 30
    parts.append(label(30, y+5, 'Daily contributions', 18 if mobile else 16, INK))
    parts.append(label(w-246, y+5, 'Less', 16, PINE))
    for i, fill in enumerate(colors):
        parts.append(f'<circle cx="{w-182+i*22}" cy="{y}" r="{4+i}" fill="{fill}"/>')
    parts.append(label(w-30, y+5, 'More', 16, PINE, 'end'))
    # A small runner follows the baseline and leaves a fading tail.
    parts.append(f'<g transform="translate(18 {h-8})"><g class="runner">' +
                 ''.join(f'<rect x="{-i*9}" y="0" width="6" height="5" rx="2" fill="#df5436" opacity="{1-i*.16:.2f}"/>' for i in range(6)) +
                 '</g></g>')
    animation = ('.runner{animation:crawl 15s linear infinite}'
                 '@keyframes crawl{0%{transform:translateX(-30px)}100%{transform:translateX(' + str(w+35) + 'px)}}')
    return panel(w, h, f'{sum(days):,} GitHub contributions, {label_start} to {label_end}', parts, animation)


def render(days, end):
    if len(days) != 364 or end.weekday() != 5 or any(type(n) is not int or n < 0 for n in days) or not any(days):
        raise ValueError('Invalid activity data. Keeping the previous charts.')
    OUT.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        for draw in (stats, activity):
            name = draw.__name__ + ('-mobile' if mobile else '') + '.svg'
            (OUT / name).write_text(draw(days, end, mobile), encoding='utf-8')


if __name__ == '__main__':
    last = last_saturday(datetime.now(timezone.utc).date())
    render(calendar(last), last)
