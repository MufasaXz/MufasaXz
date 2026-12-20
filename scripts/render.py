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


def card(name, height, body, width=880, bg=paper):
    fonts = ''
    for font in ['mono', 'sans', 'serif', 'italic']:
        if f'font-family="ff{font}"' in body:
            data = base64.b64encode(Path(f'fonts/{font}.woff2').read_bytes()).decode()
            fonts += f'@font-face{{font-family:ff{font};src:url(data:font/woff2;base64,{data})}}'
    Path(f'cards/{name}.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<style>{fonts}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<clipPath id="edge"><rect width="{width}" height="{height}" rx="18"/></clipPath>
<g clip-path="url(#edge)"><rect width="100%" height="100%" fill="{bg}"/>
{body}</g></svg>''')


card('hero', 418, title('MUFASAXZ  /  DEVELOPER') +
     label(30, 170, 'Hi, I’m', 124, 'serif') +
     label(28, 290, 'Sudeep', 145, 'italic', blue) +
     label(34, 355, 'I build study tools and Android ROMs.', 21, 'sans') +
     label(34, 390, 'focus-forge.in  ↗', 17, 'mono', blue) +
     Path('art/dragon.svg').read_text())

card('freefall', 286, label(31, 40, 'NEXT IDEA   /   ANDROID + WINDOWS', 15, 'mono', '#ccd3ff') +
     Path('art/word.svg').read_text(), bg='#12131c')

for name, number, caption, bg, fg in [
        ('startup', '1', 'STARTUP', blue, 'white'),
        ('views', '10K+', 'VIEWS', '#e73527', 'white'),
        ('users', '1K+', 'USERS', '#ffcb24', ink)]:
    card(name, 172, label(22, 36, caption, 16, 'mono', fg) +
         label(22, 144, number, 108, 'serif', fg), 284, bg)

for i, (name, project, language, lines) in enumerate([
        ('focus', 'FocusForge', 'DART', ['Study timers, subject stats', 'and a distraction blocker.']),
        ('pipa', 'Xiaomi Pad 6', 'JAVA', ['A unified device tree for', 'LineageOS on the Pad 6.']),
        ('monitor', 'Build Monitor', 'SHELL', ['ROM build alerts, ETAs and', 'failure logs in Telegram.'])]):
    card(name, 205, label(19, 33, f'0{i+1}  /  {language}', 15, 'mono', blue) +
         label(19, 99, project, 49, 'serif') +
         ''.join(label(19, 148+j*24, line, 18, 'sans') for j, line in enumerate(lines)) +
         label(242, 36, '↗', 23, 'sans', blue), 284)

query = '''query {user(login:"MufasaXz"){contributionsCollection {
 contributionCalendar {totalContributions weeks {contributionDays {date contributionCount}}}}}}'''
response = json.loads(subprocess.check_output(['gh', 'api', 'graphql', '-f', 'query='+query]))
calendar = response['data']['user']['contributionsCollection']['contributionCalendar']
body = title('GITHUB  /  PAST YEAR') + label(32, 107, f"{calendar['totalContributions']:,} contributions", 57, 'serif')
totals = []
for i, week in enumerate(calendar['weeks']):
    days = week['contributionDays']
    totals.append(sum(d['contributionCount'] for d in days))
    for day in days:
        dt = date.fromisoformat(day['date'])
        x, y = 32+i*15.35, 159+((dt.weekday()+1)%7)*15.35
        if dt.day == 1 and x < 815:
            body += label(x, 146, dt.strftime('%b'), 13)
        count = day['contributionCount']
        color = ['#e0e1e5', '#becaff', '#899fff', '#5172ff', '#203fd0'][sum(count >= n for n in (1, 4, 8, 15))]
        body += f'<rect x="{x:.1f}" y="{y:.1f}" width="12.7" height="12.7" rx="3" fill="{color}"><title>{dt} · {count}</title></rect>\n'
body += label(32, 310, 'WEEKLY ACTIVITY') + label(682, 310, f'Peak week  {max(totals)}', 15, 'mono', blue)
points = ' '.join(f'{36+808*i/(len(totals)-1):.1f},{425-94*t/max(1,max(totals)):.1f}' for i,t in enumerate(totals))
body += f'''<polygon points="36,425 {points} 844,425" fill="#dfe5ff"/>
<polyline points="{points}" fill="none" stroke="{blue}" stroke-linejoin="round" stroke-width="4" pathLength="1" stroke-dasharray="1 1" style="animation:trace 1.8s ease-out"/>
<style>@keyframes trace{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}</style>'''
card('activity', 454, body)
