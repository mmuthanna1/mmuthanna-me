#!/usr/bin/env python3
"""Builds mmuthanna.me: home, CV and portfolio in 16 languages. Python 3 only.  Run: python3 src/build.py

CV texts: src/content/*.json (Muhammed's own words). Interface words and figures: src/ui.py.
"""
import re
import hashlib, html, json, pathlib, sys, urllib.parse
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
from ui import UI
OUT, SITE, UPDATED = R.parent, 'https://mmuthanna.me', '2026-12-28'
LANGS = 'en ar tr ru es fr zh ja de pt it nl id ko hi fa'.split()
C = {l: json.loads((R / f'content/{l}.json').read_text('utf8')) for l in LANGS}
ART = json.loads((R / 'art/charts.json').read_text())
PHONE, MAIL = '905518409861', 'info@mmuthanna.com'
e = lambda s: html.escape(s, quote=True)
ver = lambda f: f'/assets/{f}?v=' + hashlib.sha256((OUT / 'assets' / f).read_bytes()).hexdigest()[:8]
icon = lambda n: f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{ART["icons"][n]}"/></svg>'
PAGES = ('', 'cv/', 'portfolio/')
url = lambda l, p='': ('/' if l == 'en' else f'/{l}/') + p
hl = lambda l: 'zh-Hans' if l == 'zh' else l
# His own videos on youtube.com/@mmuthanna0: id and title key. The first one is shown large.
VIDEOS = [('Zxu7lBqT-nc', 'e5'), ('XCSD-Fz-blc', 'e2'), ('kbcZllsIq4g', 'e3'), ('NWn2UWdgo_8', 'e1'), ('D32S1-5HwQU', 'e4')]
# CV: which texts belong to content creation (c) and which to marketing (m). x shows only when nothing is filtered.
# Which filter shows each part of the CV: c content, m marketing, x only "all". Every text of src/content is shown,
# open, with nothing shortened or left out (his decision, 28 December 2026).
WHAT = ['m', 'c', 'c', 'cm', 'm', 'cm']
JOBS = [(0, 'm', 2025, 2027), (1, 'c', 2017, 2027), (2, 'm', 2021.08, 2025), (3, 'x', 2025, 2027), (4, 'x', 2025, 2026)]
SKILLS = [(0, 'm'), (1, 'm'), (2, 'c'), (3, 'cm'), (4, 'm'), (5, 'cm'), (6, 'cm')]
# Tools he works with, from his own CVs and notes in Drive. First number: the skill group that gives the title.
TOOLS = [(0, 'm', 'Meta Ads,Meta Business Suite,Google Ads,YouTube Ads,TikTok Ads,Snapchat Ads,LinkedIn Ads,X Ads,Pinterest Ads,Amazon Ads,The Trade Desk,Taboola,Teads'),
         (1, 'm', 'Google Analytics 4,Google Tag Manager,Google Search Console,Looker Studio,Meta Pixel,Conversions API,Metricool,vidIQ'),
         (2, 'c', 'Premiere Pro,Illustrator,CapCut,Canva,YouTube Studio,Jitter'),
         (3, 'cm', 'ChatGPT,Claude,Claude Code,Gemini,Perplexity,NotebookLM,Midjourney,Higgsfield,Runway,Google Veo,Kling AI,ElevenLabs,n8n,Make,Zapier,MCP'),
         (4, 'm', 'Salla,Zid,WhatsApp Business API,Microsoft Dynamics,Postman,SQL,Python,Git,GitHub'),
         (5, 'cm', 'Google Workspace,Google Sheets,Notion,Obsidian')]
LOGO = json.loads((R / 'art/tools.json').read_text())  # name: colour, path, fill rule. Simple Icons (CC0) and LobeHub icons (MIT).
BRANDS = ['Lamsat Shifae', 'Dukhoon Al Jood', 'Hiyakah', 'Al Kawthar', 'Beauty & Beyond', 'Cloudics']
BRANDS_AR = ['لمسة شفاء', 'دخون الجود', 'حياكة', 'الكوثر', 'Beauty & Beyond', 'Cloudics']


def wa(l, cls='btn', text=None):
    u = UI[l]
    return f'<a class="{cls}" href="https://wa.me/{PHONE}?text={urllib.parse.quote(u["msg"])}" target="_blank" rel="noopener">{icon("whatsapp")}<span>{e(text or u["wa"])}</span></a>'


def pic(n, alt, sizes, lazy=True):
    return (f'<img src="/assets/img/{n}-1280.webp" srcset="/assets/img/{n}-640.webp 640w, /assets/img/{n}-1280.webp 1280w" '
            f'sizes="{sizes}" width="1280" height="720" alt="{e(alt)}"{" loading=lazy decoding=async" if lazy else ""}>')


SHOT = {'googleads': [('google', 878, 288), ('keywords', 726, 388)], 'instagram': [('instagram', 758, 355)], 'facebook': [('facebook', 631, 290)],
        'tiktok': [('tiktok', 776, 334)], 'snapchat': [('snapchat', 758, 333)]}


def shot(ic, name, big, unit):
    """The screenshots from his portfolio at their own size, never enlarged. Only the top strip with account names is cut."""
    return '<div class="shots">' + ''.join(
        f'<a class="shot" href="/assets/img/ads-{f}.webp" target="_blank"><img src="/assets/img/ads-{f}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(name)}: {e(big)} {e(unit)}"></a>'
        for f, w, h in SHOT[ic]) + '</div>'


def more(l, value, unit, small='small'):
    u = UI[l]
    n, s = f'<b>{e(value)}</b>', f'<{small}>{e(u["more_than"])}</{small}>'
    return f'{n} {s} <span>{e(unit)}</span>' if l == 'hi' else f'{s} {n} <span>{e(unit)}</span>'


def campaigns(l, rows_=False):
    """Five ad accounts: one round figure for each, with the screenshots."""
    u, n = UI[l], UI[l]['n']
    rows = [('googleads', 'Google Ads', n['clicks'], u['google_unit']),
            ('instagram', 'Instagram', n['sales'] + ' ' + u['cur'], u['sales_unit']),
            ('facebook', 'Facebook', n['reach'], u['fb_unit']),
            ('tiktok', 'TikTok', n['imp_tt'], u['imp_unit']),
            ('snapchat', 'Snapchat', n['imp_sc'], u['imp_unit'])]
    out = ''
    for ic, name, big, unit in rows:
        out += f'<article class="card{" wide" if ic == "googleads" else ""}"><h3>{icon(ic)}{name}</h3><p class="big">{more(l, big, unit)}</p>{shot(ic, name, big, unit)}</article>'
    return f'<div class="cards{" rows" if rows_ else ""}">{out}</div>'


def videos(l, full=False):
    """His own videos. Every cover opens its own video."""
    u, n = UI[l], UI[l]['n']
    items = ''.join(f'<li>{more(l, n[a], u["views"])}</li>' for a in ('own', 'v1', 'v2', 'v3')[0 if full else 1:])
    big = ''.join(f'<a data-v="{v}" href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener">{pic("v-" + v, u[t], "(min-width:860px) 740px, 100vw" if i == 0 else "(min-width:860px) 370px, 60vw")}<span>{e(u[t])}</span></a>'
                  for i, (v, t) in enumerate(VIDEOS if full else VIDEOS[:3]))
    return (f'<ul class="nums">{items}</ul><h3 class="yt"><a href="https://www.youtube.com/@mmuthanna0" target="_blank" rel="noopener">{icon("youtube")}<span>YouTube</span></a></h3>'
            f'<div class="films{" five" if full else ""}">{big}</div>')


def brands(l):
    """His brands as a moving band of names. The second set only fills the loop."""
    b = ''.join(f'<li>{e(x)}</li>' for x in (BRANDS_AR if l in ('ar', 'fa') else BRANDS))
    return f'<div class="run brands"><div class="belt"><ul>{b}</ul><ul aria-hidden="true">{b}</ul></div></div>'


words = lambda s: ' '.join(f'<span class="up" style="animation-delay:{i * 90}ms">{e(w)}</span>' for i, w in enumerate(s.split(' ')))


def stage(img):
    """The portrait, with the platforms he works on moving around it."""
    chips = ''.join(f'<i class="chip c{k}">{icon(n)}</i>' for k, n in enumerate(('youtube', 'instagram', 'tiktok', 'googleads', 'snapchat', 'facebook'), 1))
    return (f'<div class="stage"><svg class="ring" viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="194"/><circle cx="200" cy="200" r="150"/></svg>'
            f'<div class="me">{img}</div><div aria-hidden="true">{chips}</div></div>')


def langmenu(l, p):
    return (f'<details class="langs"><summary aria-label="Language"><span>{C[l]["langname"]}</span></summary><div>' + ''.join(
        f'<a href="{url(x, p)}" hreflang="{hl(x)}" lang="{x}" dir="{C[x]["dir"]}" data-lang="{x}"{" aria-current=true" if x == l else ""}>{C[x]["langname"]}</a>' for x in LANGS) + '</div></details>')


def social(l, qr=False):
    """All his accounts, on every page."""
    c = C[l]
    soc = ''.join(f'<a href="{h}" target="_blank" rel="noopener"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg><span>{e(s[0])}</span>'
                  + (f'<small>{e(s[1])}</small>' if len(s) > 2 else '') + '</a>' for h, _, d, s in c['soc'])
    code = f'''<details class="qr"><summary>{e(c['qr'])}</summary><img src="/assets/qr.svg" width="200" height="200" loading="lazy" alt="{e(c['qr_alt'])}"></details>''' if qr else ''
    return f'''<section class="noprint" id="social"><div class="w"><h2>{e(c['social'])}</h2><div class="soc">{soc}</div><p class="mail"><a href="mailto:{MAIL}">{MAIL}</a><button class="lnk" type="button" data-copy="{MAIL}" data-done="{e(c['copied'])}">{e(c['copy'])}</button></p>
{code}</div></section>'''


def shell(l, p, title, desc, body, red=False):
    c, u = C[l], UI[l]
    nav = ''.join(f'<a href="{url(l, q)}"{" aria-current=page" if q == p else ""}>{e(u[k])}</a>' for q, k in zip(PAGES, ('home', 'cv', 'pf')))
    alt = ''.join(f'<link rel="alternate" hreflang="{hl(x)}" href="{SITE}{url(x, p)}">\n' for x in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", p)}">'
    ld = {'@context': 'https://schema.org', '@type': 'ProfilePage', 'inLanguage': hl(l), 'dateModified': UPDATED, 'url': SITE + url(l, p), 'mainEntity': {
        '@type': 'Person', 'name': c['name'], 'alternateName': ['Muhammed Müsenna', 'محمد مثنى'], 'jobTitle': C[l]['role'], 'url': SITE + '/', 'image': SITE + '/assets/img/portrait-1100.webp',
        'email': MAIL, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Istanbul', 'addressCountry': 'TR'}, 'knowsLanguage': ['ar', 'tr', 'en'], 'sameAs': [s[0] for s in c['soc']]}}
    # First visit to the bare address: open the visitor's own language. A choice from the menu is always kept.
    pick = ('<script>try{var s=localStorage.lang,L=%s;if(!s){s=(navigator.languages||[navigator.language]).map(function(x){return x.slice(0,2).toLowerCase()}).find(function(x){return L.indexOf(x)>-1})}'
            'if(s&&s!=="en"&&L.indexOf(s)>-1)location.replace("/"+s+"/"+location.hash)}catch(e){}</script>\n' % json.dumps(LANGS)) if l == 'en' and not p else ''
    fonts = {'ar': ['almarai-800', 'almarai-400'], 'fa': ['plex-sans-arabic-700', 'plex-sans-arabic-400']}.get(l, ['inter-latin'])
    pre = ''.join(f'<link rel="preload" href="/assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>\n' for f in fonts)
    page = f'''<!doctype html>
<html lang="{hl(l)}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.className='js'</script>
{pick}<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{url(l, p)}">
{alt}
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{url(l, p)}">
<meta property="og:image" content="{SITE}/assets/og/{l}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{c['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{'#911418' if red else '#fbf8f3'}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
{pre}<link rel="stylesheet" href="{ver('site.css')}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
</head>
<body class="{'home' if red else 'inner'}" data-close="{e(u['close'])}">
<div class="read" aria-hidden="true"></div>
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="bar"><div class="w"><a class="brand" href="{url(l)}">{e(c['name'])}</a><nav aria-label="{e(c['navlabel'])}">{nav}</nav>{langmenu(l, p)}</div></header>
<main id="main">
{body}
{social(l, p == 'cv/')}
<section class="end" id="contact"><div class="w"><h2>{e(c['nav'][4] if p == 'cv/' else u['cta'])}</h2><p>{MAIL if p == 'cv/' else e(u['end_text'])}</p>{wa(l)}</div></section>
</main>
<footer class="w"><span>{e(c['name'])}</span><a href="mailto:{MAIL}">{MAIL}</a><a dir="ltr" href="tel:+{PHONE}">+90 551 840 98 61</a><a href="{c['soc'][0][0]}" target="_blank" rel="noopener">LinkedIn</a></footer>
{wa(l, 'float')}
<script type="speculationrules">{{"prerender":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
<script src="{ver('site.js')}" defer></script>
</body>
</html>
'''
    f = OUT / url(l, p).strip('/') / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(page, 'utf8')


def tabs(l):
    u = UI[l]
    return '<div class="tabs" role="group" aria-label="%s">' % e(u['two']) + ''.join(
        f'<a href="#{h}" data-track="{t}">{e(u[k])}</a>' for h, t, k in (('all', '', 'all'), ('marketing', 'm', 't2'), ('content', 'c', 't1'))) + '</div>'


def home(l):
    # His decision, 28 December 2026: this landing page is always the front page of the site.
    # He is a senior digital marketing specialist who also produces content, not someone who films for others:
    # campaigns and services come before the videos, and the words are his own (role, prop, what).
    c, u, n = C[l], UI[l], UI[l]['n']
    what = ''.join(f'<article><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in c['what'])
    stats = ''.join(f'<li>{more(l, n[k] + (' ' + u['cur'] if k == 'sales' else ''), u[t])}</li>' for k, t in (('total', 'imp_unit'), ('reach', 'fb_unit'), ('sales', 'sales_unit'), ('own', 'views')))
    body = f'''<section class="hero"><div class="w"><div class="txt"><h1>{words(u['h1'])}</h1><p class="role">{e(c['role'])}</p><p>{e(c['prop'])}</p>
<div class="act">{wa(l, text=u['cta'])}<a class="lnk" href="#campaigns">{e(u['campaigns'])}</a></div></div>
{stage(f'<img src="/assets/img/portrait-1100.webp" srcset="/assets/img/portrait-560.webp 560w, /assets/img/portrait-1100.webp 1100w" sizes="(min-width:860px) 560px, 96vw" width="1100" height="1100" alt="{e(c["photo_alt"])}" fetchpriority="high">')}</div></section>
<section class="stats"><ul class="w">{stats}</ul></section>
<section id="campaigns"><div class="w"><h2>{e(u['campaigns'])}</h2>{campaigns(l)}</div></section>
<section class="white"><div class="w"><h2>{e(c['heads'][0])}</h2><div class="cols">{what}</div></div></section>
<section id="content"><div class="w"><h2>{e(u['t1'])}</h2>{videos(l)}<p class="after"><a class="lnk" href="{url(l, 'portfolio/')}">{e(u['pf'])}</a><a class="lnk" href="{url(l, 'cv/')}">{e(u['cv'])}</a></p></div></section>
<section><div class="w"><h2>{e(u['brands'])}</h2>{brands(l)}</div></section>'''
    shell(l, '', f'{c["name"]} | {u["h1"]}', c['desc'], body, True)


slug = lambda n: re.sub(r'[^a-z0-9]+', '-', n.lower())


def tool(n):
    if n in LOGO:
        return f'<li><svg viewBox="0 0 24 24" aria-hidden="true" style="color:{LOGO[n][0]}"><use href="{ver("tools.svg")}#{slug(n)}"/></svg><bdi>{e(n)}</bdi></li>'
    return f'<li><i aria-hidden="true">{e(n.removeprefix("The ")[0].upper())}</i><bdi>{e(n)}</bdi></li>'


def fold(cls, t, title, items, is_open):
    """One group that opens and closes. The count tells the visitor what is inside."""
    return (f'<details class="fold {cls}" data-t="{t}"{" open" if is_open else ""}><summary><h3>{e(title)}</h3><span>{len(items)}</span></summary>'
            f'<ul>{"".join(items)}</ul></details>')


def cv(l):
    c, u = C[l], UI[l]
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c['facts'])
    assert len(WHAT) == len(c['what']) and len(SKILLS) == len(c['skills']) and len(JOBS) == len(c['jobs'])
    what = ''.join(f'<article data-t="{t}"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for t, (a, b) in zip(WHAT, c['what']))
    jobs = ''
    for i, t, a, b in JOBS:
        j = c['jobs'][i]
        jobs += (f'<article class="job" data-t="{t}"><div class="span"><i style="inset-inline-start:{(a - 2017) * 10:.4g}%;width:{(b - a) * 10:.4g}%"></i></div>'
                 f'<div class="who"><p class="when">{e(j["when"])}</p><h3>{e(j["role"])}</h3><p class="org">{e(j["org"])}</p></div><ul>{"".join(f"<li>{e(x)}</li>" for x in j["items"])}</ul></article>')
    years = ''.join(f'<span style="inset-inline-start:{(y - 2017) * 10}%">{y}</span>' for y in (2017, 2020, 2023, 2026))
    skills = ''.join(fold('skill', t, c['skills'][i][0], [f'<li>{e(x)}</li>' for x in re.split(r'\s*·\s*', c['skills'][i][1])], not k) for k, (i, t) in enumerate(SKILLS))
    tools = ''.join(fold('kit', t, c['skills'][i][0], [tool(n) for n in x.split(',')], not k) for k, (i, t, x) in enumerate(TOOLS))
    certs = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in c['certs'])
    d = c['degree']
    body = f'''<section class="hero top"><div class="w"><div class="txt"><h1>{e(c['h1'])}</h1><p class="role">{e(c['role'])}</p><p class="tag">{e(c['tag'])}</p><p>{e(c['prop'])}</p><p class="disc">{e(' · '.join(c['disc']))}</p><dl class="facts">{facts}</dl>
<div class="act">{wa(l)}<button class="lnk" type="button" data-print>{e(u['pdf'])}</button></div></div>
{stage(f'<img src="/assets/img/portrait-560.webp" srcset="/assets/img/portrait-560.webp 560w, /assets/img/portrait-1100.webp 1100w" sizes="(min-width:860px) 460px, 70vw" width="1100" height="1100" alt="{e(c["photo_alt"])}">')}</div></section>
<div class="track"><div class="w">{tabs(l)}</div></div>
<section><div class="w"><h2>{e(c['heads'][1])}</h2><div class="jobs"><div class="years" aria-hidden="true">{years}</div>{jobs}</div></div></section>
<section class="white"><div class="w"><h2>{e(c['heads'][0])}</h2><div class="cols">{what}</div></div></section>
<section><div class="w"><h2>{e(c['heads'][2])}</h2><div class="skills">{skills}</div><h2 class="more">{e(u['tools'])}</h2><div class="tools">{tools}</div></div></section>
<section class="white"><div class="w"><h2>{e(c['heads'][3])}</h2><div class="degree"><h3>{e(d[0])}</h3><p>{e(d[1])}</p><p>{e(d[2])} · {e(d[3])}</p></div><ul class="certs">{certs}</ul></div></section>'''
    shell(l, 'cv/', f'{u["cv"]} | {c["name"]}', c['desc'], body, True)


def portfolio(l):
    c, u = C[l], UI[l]
    body = f'''<section class="hero top plain"><div class="w"><div class="txt"><h1>{e(u['pf'])}</h1></div></div></section>
<div class="track"><div class="w">{tabs(l)}</div></div>
<div data-t="m"><section class="white"><div class="w"><h2>{e(u['campaigns'])}</h2>{campaigns(l, True)}</div></section></div>
<div data-t="c"><section><div class="w"><h2>{e(u['t1'])}</h2>{videos(l, True)}</div></section></div>
<div data-t="cm"><section><div class="w"><h2>{e(u['brands'])}</h2>{brands(l)}</div></section></div>'''
    shell(l, 'portfolio/', f'{u["pf"]} | {c["name"]}', c['desc'], body, True)


def extras():
    locs = ''.join(f'  <url>\n    <loc>{SITE}{url(l, p)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n' + ''.join(
        f'    <xhtml:link rel="alternate" hreflang="{hl(x)}" href="{SITE}{url(x, p)}"/>\n' for x in LANGS) +
        f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{url("en", p)}"/>\n  </url>\n' for p in PAGES for l in LANGS)
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + locs + '</urlset>\n', 'utf8')
    links = ''.join(f'<a href="{url(l)}" lang="{l}">{C[l]["langname"]}</a>' for l in LANGS)
    (OUT / '404.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>404 | mmuthanna.me</title><link rel="stylesheet" href="{ver("site.css")}"><body class="inner"><main class="w lost"><h1>404</h1><div class="soc">{links}</div></main></body></html>\n', 'utf8')


if __name__ == '__main__':
    (OUT / 'assets/tools.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg">' + ''.join(
        f'<symbol id="{slug(n)}" viewBox="0 0 24 24"><path{" fill-rule=" + chr(34) + r + chr(34) if r else ""} d="{p}"/></symbol>' for n, (_, p, r) in LOGO.items()) + '</svg>\n')
    for l in LANGS:
        home(l); cv(l); portfolio(l)
    extras()
    print(len(LANGS) * 3, 'pages')
