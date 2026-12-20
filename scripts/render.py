import base64
import json
import subprocess
from datetime import date
from pathlib import Path

paper, ink, blue = '#f3f3f1', '#15161a', '#3053ff'


def label(x, y, value, size=15, font='mono', color=ink):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="ff{font}" font-size="{size}">{value}</text>'


def title(value):
    return f'<rect x="32" y="32" width="11" height="11" fill="{blue}"/>' + label(54, 43, value)


gray = '#66666d'
motion = """
@keyframes rise{from{opacity:0;transform:translateY(16px)}}
@keyframes sprout{from{transform:scaleY(0)}}
@keyframes ripple{0%{opacity:0;transform:scale(.12)}68%{opacity:1;transform:scale(1.18)}100%{transform:scale(1)}}
@keyframes enter{from{opacity:0;transform:translateY(20px)}}
@keyframes gloss{0%{transform:translateX(-90px) skewX(-18deg)}32%,100%{transform:translateX(740px) skewX(-18deg)}}
@keyframes sweep{0%{transform:translateX(-130px) skewX(-18deg)}24%,100%{transform:translateX(410px) skewX(-18deg)}}
.cell,.bar,.tile{transform-box:fill-box;transform-origin:center}
.cell{animation:ripple .47s ease-out both}
.bar{transform-origin:center bottom;animation:sprout .84s cubic-bezier(.18,.85,.3,1) both}
.tile{animation:enter .85s ease-out both}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.shine{display:none}}
"""


def reveal(content, delay):
    return f'<g style="animation:rise .55s {delay:.2f}s ease-out both">{content}</g>'


def card(name, height, body, bg=paper, column=None, tile=False):
    fonts = ''
    for font in ['mono', 'sans', 'serif', 'italic']:
        if f'font-family="ff{font}"' in body:
            data = base64.b64encode(Path(f'fonts/{font}.woff2').read_bytes()).decode()
            fonts += f'@font-face{{font-family:ff{font};src:url(data:font/woff2;base64,{data})}}'
    width = 880 if column is None else 880/3
    inner = width if column is None else width-8
    x = (column or 0)*4
    outer = height + 12
    style = f'class="tile" style="animation-delay:{3.1}s"' if tile else ''
    Path(f'cards/{name}.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{outer}" viewBox="0 0 {width} {outer}">
<style>{fonts}
{motion}</style>
<clipPath id="edge"><rect width="{inner}" height="{height}" rx="14"/></clipPath>
<g transform="translate({x} 0)"><g {style} clip-path="url(#edge)"><rect width="{inner}" height="{height}" fill="{bg}"/>
{body}</g></g></svg>''')


# Use the GitHub avatar at native resolution on its original gray background.
avatar = base64.b64encode(Path('art/dragon.jpg').read_bytes()).decode()
dragon = f'<image x="430" y="-20" width="460" height="460" href="data:image/jpeg;base64,{avatar}"/>'
card('profile-dragon', 420, reveal(title('MUFASAXZ  /  DEVELOPER'), 0) +
     reveal(label(30, 170, 'Hi, I’m', 124, 'serif'), .1) +
     reveal(label(28, 290, 'Sudeep', 145, 'italic', blue), .23) +
     reveal(label(34, 355, 'I build study tools and Android ROMs.', 21, 'sans') +
            label(34, 390, 'focus-forge.in  ↗', 17, 'mono', blue), .45) +
     reveal(dragon, .15), '#efefef')

vision = [
    'My idea for FreeFall is one AI assistant for Android phones and Windows PCs.',
    'It would see your live screens, highlight where to tap and carry a task',
    'from one device to another. You could take over anytime by voice or text.',
]
body = Path('art/word.svg').read_text()
credit = label(440, 246, 'Inspired by ChatGPT Skydive', 29, 'italic', 'black')
body += reveal(f'<g text-anchor="middle">{credit}</g>', 4.35)
for i, line in enumerate(vision):
    body += reveal(f'<g text-anchor="middle">{label(440, 293+i*30, line, 20, "sans", "black")}</g>', 4.5+i*.16)
card('freefall-skydive', 395, body, 'white')


def italic(text, color=ink):
    return f'<tspan font-family="ffitalic" fill="{color}">{text}</tspan>'


for i, (name, figures, unit, caption, bg, fg, lines) in enumerate([
        ('forge-startup', ['0', '1'], 'startup', 'BUILD', '#2f55ff', 'white',
         ['FocusForge is a study timer that', 'blocks distractions and tracks', 'time by subject.']),
        ('forge-views', ['0', '250K', '500K', '750K', '1M+'], 'views', 'REACH', '#ef3b2d', 'white',
         ['FocusForge has passed a million', 'views. Meet Pip, the little coach', 'behind each study session.']),
        ('forge-downloads', ['0', '250', '500', '750', '1K+'], 'downloads', 'GROWTH', '#ffc81a', ink,
         ['More than 1,000 students use', 'FocusForge every day to improve', 'their study habits.'])]):
    delay = 3.45 + i*.17
    body = label(23, 40, caption, 13, 'mono', fg) + label(250, 40, '→', 15, 'sans', fg)
    size = 44 if i == 2 else 47
    body += '<clipPath id="slot"><rect y="56" width="285" height="68"/></clipPath><g clip-path="url(#slot)">'
    shift = 70*(len(figures)-1)
    body += f'<style>@keyframes count{{from{{transform:translateY({shift}px)}}}}</style>'
    body += f'<g style="animation:count .78s {delay}s cubic-bezier(.2,.7,.3,1) both">'
    for j, figure in enumerate(figures):
        body += label(22, 110-shift+70*j, figure + (' '+italic(unit, fg) if j == len(figures)-1 else ''), size, 'serif', fg)
    body += '</g></g>'
    body += reveal(''.join(label(24, 145+j*21, line, 14, 'sans', fg)
                           for j, line in enumerate(lines)), delay+.16)
    body += f'''<linearGradient id="light"><stop stop-color="white" stop-opacity="0"/><stop offset=".5" stop-color="white" stop-opacity=".27"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>
<rect class="shine" width="100" height="210" fill="url(#light)" style="animation:sweep 6s {delay+1}s ease-in-out infinite both"/>'''
    card(name, 210, body, bg, i, True)

for mode, color in [('light', ink), ('dark', '#fafafa')]:
    card('next-'+mode, 56, reveal(label(2, 43, 'What I’m '+italic('coding next', color),
                                           35, 'serif', color), 4.25), 'none')

query = '''query {user(login:"MufasaXz"){contributionsCollection {
 contributionCalendar {totalContributions weeks {contributionDays {date contributionCount}}}}}}'''
response = json.loads(subprocess.check_output(['gh', 'api', 'graphql', '-f', 'query='+query]))
calendar = response['data']['user']['contributionsCollection']['contributionCalendar']
palette = ['#e2e2de', '#c8d3ff', '#94a8ff', '#6280ff', '#2f55ff', '#1a3be0']
body = reveal(label(42, 61, 'Every day, '+italic('in blue', blue), 34, 'serif') +
              label(710, 59, 'REFRESHED DAILY', 13, 'mono', gray), .78)
days = {}
weeks = calendar['weeks']
for i, week in enumerate(weeks):
    x = 44+i*780/(len(weeks)-1)
    for day in week['contributionDays']:
        dt = date.fromisoformat(day['date'])
        row = (dt.weekday()+1)%7
        count = days[dt] = day['contributionCount']
        if dt.day == 1 and x < 646:
            body += reveal(label(x, 218, dt.strftime('%b'), 11, 'mono', gray), .9+i*.024)
        color = palette[sum(count >= n for n in (1, 3, 6, 11, 20))]
        delay = 1 + i*.025 + row*.02
        body += f'<rect class="cell" style="animation-delay:{delay:.3f}s" x="{x:.1f}" y="{96+row*15}" width="12" height="12" rx="3" fill="{color}"><title>{dt} · {count}</title></rect>\n'
legend = label(675, 223, 'less', 11, 'mono', gray) + label(804, 223, 'more', 11, 'mono', gray)
for i, color in enumerate(palette):
    legend += f'<rect x="{711+14*i}" y="213" width="11" height="11" rx="2" fill="{color}"/>'
card('daily-grid', 245, body+reveal(legend, 2.3))

last = max(days)
months = [(last.month+i)%12+1 for i in range(12)]
totals = [sum(c for dt,c in days.items() if dt.month==m and
              (dt.year==last.year or m>last.month)) for m in months]
peak = totals.index(max(totals))
body = reveal(label(40, 56, 'THE LAST 12 MONTHS ON GITHUB', 13, 'mono', gray) +
              label(38, 113, f"{sum(totals):,} "+italic('contributions'), 52, 'serif'), 1.9)
bars = []
for i, count in enumerate(totals):
    h = max(3, 140*count/max(1,max(totals)))
    x, delay = 40+i*47.5, 2.2+i*.07
    month = date(2000, months[i], 1).strftime('%b')
    color = blue if i == peak else ('#c9c9c4' if i == 11 else '#111')
    bars.append(f'<rect x="{x}" y="{292-h:.2f}" width="37.5" height="{h:.2f}" rx="4"/>')
    body += f'<rect class="bar" style="animation-delay:{delay:.2f}s" x="{x}" y="{292-h:.2f}" width="37.5" height="{h:.2f}" rx="4" fill="{color}"><title>{month} · {count}</title></rect>'
    body += reveal(label(x+8, 314, month, 11, 'mono', gray), delay)
    if i==peak:
        body += reveal(label(x+2, 143, f'{count:,}', 13, 'mono', blue), delay+.55)

body += f'''<clipPath id="columns">{''.join(bars)}</clipPath>
<linearGradient id="glow">
  <stop stop-color="white" stop-opacity="0"/>
  <stop offset=".5" stop-color="white" stop-opacity=".43"/>
  <stop offset="1" stop-color="white" stop-opacity="0"/>
</linearGradient>
<g clip-path="url(#columns)">
  <rect class="shine" y="150" width="115" height="145" fill="url(#glow)" style="animation:gloss 5.5s 3.85s ease-in-out infinite both"/>
</g>'''

values = [c for dt,c in sorted(days.items()) if dt.year==last.year or dt.month>last.month]
streak = longest = 0
for c in values:
    streak = streak+1 if c else 0
    longest = max(streak, longest)
for i, (number, description) in enumerate([
        (f"{streak} "+italic('day' if streak==1 else 'days'), f'current streak, longest {longest} days'),
        (f'{sum(bool(c) for c in values)} <tspan fill="#8e8e93">/ {len(values)}</tspan>', 'days with contributions'),
        (str(max(values)), 'on the busiest day')]):
    y = 96+i*96
    stat = label(646, y, number, 40, 'serif') + label(646, y+24, description, 13, 'sans', gray)
    if i<2:
        stat += f'<path d="M646 {y+48}h194" stroke="#dadad6"/>'
    body += reveal(stat, 2.35+i*.23)
card('monthly-bars', 340, body)
