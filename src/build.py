#!/usr/bin/env python3
"""Builds mmuthanna.me: home, CV and portfolio in 16 languages. Python 3 only.  Run: python3 src/build.py

CV texts: src/content/*.json (Muhammed's own words). Interface words and figures: src/ui.py.
"""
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
# Which line of work each CV entry belongs to: m marketing and content, s systems and automation
WHAT, JOBS, SKILLS, CERTS = 'm m m s ms s'.split(), 'ms m m s s'.split(), 'm m m s ms s ms'.split(), 'm s s s s s'.split()
BRANDS = ['Lamsat Shifae', 'Dukhoon Al Jood', 'Hiyakah', 'Al Kawthar', 'Beauty & Beyond', 'Cloudics']
BRANDS_AR = ['لمسة شفاء', 'دخون الجود', 'حياكة', 'الكوثر', 'Beauty & Beyond', 'Cloudics']


def wa(l, cls='btn', text=None):
    u = UI[l]
    return f'<a class="{cls}" href="https://wa.me/{PHONE}?text={urllib.parse.quote(u["msg"])}" target="_blank" rel="noopener">{icon("whatsapp")}<span>{e(text or u["wa"])}</span></a>'


def pic(n, alt, sizes, lazy=True):
    return (f'<img src="/assets/img/{n}-1280.webp" srcset="/assets/img/{n}-640.webp 640w, /assets/img/{n}-1280.webp 1280w" '
            f'sizes="{sizes}" width="1280" height="720" alt="{e(alt)}"{" loading=lazy decoding=async" if lazy else ""}>')


SHOT = {'googleads': ('google', 1600, 525), 'instagram': ('instagram', 1370, 1140), 'facebook': ('facebook', 1584, 968), 'tiktok': ('tiktok', 1362, 465), 'snapchat': ('snapchat', 1488, 405)}


def shot(ic, name, big, unit):
    """The real screenshot of the ad account, shown in the card itself. Account names and numbers are cropped out."""
    f, w, h = SHOT[ic]
    return f'<a class="shot" href="/assets/img/ads-{f}.webp" target="_blank"><img src="/assets/img/ads-{f}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(name)}: {e(big)} {e(unit)}"></a>'


def line(series, a, b):
    s = ''.join('<polyline class="%s" pathLength="1" points="%s"/>' % (c, ' '.join(f'{x},{y}' for x, y in p)) for p, c in zip(series, 'ab'))
    return (f'<div class="plot" dir="ltr"><svg viewBox="-4 -6 608 172" preserveAspectRatio="none" aria-hidden="true">'
            f'<path class="gr" d="M0 0H600M0 80H600M0 160H600"/>{s}</svg><p><span>{a}</span><span>{b}</span></p></div>')


def bars(v, values=False):
    m = max(v)
    return '<div class="bars" dir="ltr" aria-hidden="true">' + ''.join(
        f'<i style="--h:{max(2, x / m * 100):.0f}%">{f"<b>{x}</b>" if values else ""}</i>' for x in sorted(v, reverse=True)) + '</div>'


def more(l, value, unit, small='small'):
    u = UI[l]
    n, s = f'<b>{e(value)}</b>', f'<{small}>{e(u["more_than"])}</{small}>'
    return f'{n} {s} <span>{e(unit)}</span>' if l == 'hi' else f'{s} {n} <span>{e(unit)}</span>'


IG = [10, 10, 67, 33, 118, 27, 4, 60, 22, 14, 103]
FB = [252, 6, 80, 715, 12, 72, 48, 8, 35, 325, 1447, 38]


def campaigns(l, full=False):
    """Five ad accounts. Short cards on the home page, every readable figure on the portfolio page."""
    u, n, k = UI[l], UI[l]['n'], ART['lines']
    dec = lambda s: s.replace('.', ',') if l in 'tr ru es fr de pt it nl id'.split() else s
    key = lambda *t: '<p class="key">' + ''.join(f'<span class="k{i}">{e(x)}</span>' for i, x in enumerate(t)) + '</p>'
    rows = [
        ('googleads', 'Google Ads', n['clicks'], u['google_unit'], u['google_text'], line(k['g'], '02/2024', '02/2025'), key(u['k_visits'], u['k_imp']),
         [(n['imp_g'], u['k_imp']), (dec('13.82%'), 'CTR'), (dec('1.08') + ' ' + u['cur'], 'CPC')], 0),
        ('instagram', 'Instagram', n['buys'], u['ig_unit'], u['ig_text'], bars(IG, full), key(u['k_buy']),
         [(n['sales'] + ' ' + u['cur'], u['sales_unit']), ('20×', 'ROAS')], 1),
        ('facebook', 'Facebook', n['reach'], u['fb_unit'], u['fb_text'], bars(FB, full), key(u['k_chat']),
         [(n['imp_fb'], u['k_imp']), (n['chats'], u['chat_unit']), (dec('7.13%'), 'CTR')], 1),
        ('tiktok', 'TikTok', n['imp_tt'], u['imp_unit'], u['tt_text'], line(k['t'][:1], '26/08/2023', '24/09/2023'), key(u['k_spend']),
         [(n['conv'], u['conv_unit'])], 1),
        ('snapchat', 'Snapchat', n['imp_sc'], u['imp_unit'], u['sc_text'], line(k['s'], '11/09/2023', '05/12/2023'), key(u['k_spend']),
         [(n['vv'], u['vv_unit'])], 1)]
    out = ''
    for ic, name, big, unit, text, chart, legend, extra, m in rows:
        head = more(l, big, unit) if m else f'<b>{e(big)}</b> <span>{e(unit)}</span>'
        tiles = '<dl class="tiles">' + ''.join(f'<div><dd><bdi>{e(a)}</bdi></dd><dt>{e(b)}</dt></div>' for a, b in extra) + '</dl>' if full and len(extra) > 1 else ''
        out += f'<article class="card{" wide" if ic == "googleads" else ""}"><h3>{icon(ic)}{name}</h3><p class="big">{head}</p><p class="tx">{e(text)}</p>{shot(ic, name, big, unit)}{tiles}{chart + legend if full else ""}</article>'
    return f'<div class="cards">{out}</div>'


def videos(l):
    u, n = UI[l], UI[l]['n']
    items = ''.join(f'<li>{more(l, n[a], u["views"])}<em>{e(u[a])}</em></li>' for a in ('v1', 'v2', 'v3'))
    eps = ''.join(f'<a href="https://www.youtube.com/@mmuthanna0" target="_blank" rel="noopener">{pic(p, u[t], "(min-width:860px) 350px, 92vw")}<span>{e(u[t])}</span></a>'
                  for p, t in (('s2', 'e1'), ('s1', 'e2'), ('s3', 'e3')))
    return f'<ul class="nums">{items}</ul><p class="own">{more(l, n["own"], u["views"], "span")} {e(u["own_text"])}</p><div class="eps">{eps}</div>'


def brands(l):
    return '<ul class="brands">' + ''.join(f'<li>{e(b)}</li>' for b in (BRANDS_AR if l in ('ar', 'fa') else BRANDS)) + '</ul>'


def langmenu(l, p):
    return (f'<details class="langs"><summary aria-label="Language"><span>{C[l]["langname"]}</span></summary><div>' + ''.join(
        f'<a href="{url(x, p)}" hreflang="{hl(x)}" lang="{x}" dir="{C[x]["dir"]}" data-lang="{x}"{" aria-current=true" if x == l else ""}>{C[x]["langname"]}</a>' for x in LANGS) + '</div></details>')


def shell(l, p, title, desc, body, red=False):
    c, u = C[l], UI[l]
    nav = ''.join(f'<a href="{url(l, q)}"{" aria-current=page" if q == p else ""}>{e(u[k])}</a>' for q, k in zip(PAGES, ('home', 'cv', 'pf')))
    alt = ''.join(f'<link rel="alternate" hreflang="{hl(x)}" href="{SITE}{url(x, p)}">\n' for x in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", p)}">'
    ld = {'@context': 'https://schema.org', '@type': 'ProfilePage', 'inLanguage': hl(l), 'dateModified': UPDATED, 'url': SITE + url(l, p), 'mainEntity': {
        '@type': 'Person', 'name': c['name'], 'alternateName': ['Muhammed Müsenna', 'محمد مثنى'], 'jobTitle': c['role'], 'url': SITE + '/', 'image': SITE + '/assets/img/portrait-1100.webp',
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
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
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
<body class="{'home' if red else 'inner'}">
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="bar"><div class="w"><a class="brand" href="{url(l)}">{e(c['name'])}</a><nav aria-label="{e(c['navlabel'])}">{nav}</nav>{langmenu(l, p)}</div></header>
<main id="main">
{body}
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
        f'<a href="#{h}" data-track="{t}">{e(u[k])}</a>' for h, t, k in (('all', '', 'all'), ('marketing', 'm', 't1'), ('systems', 's', 't2'))) + '</div>'


def home(l):
    c, u, n = C[l], UI[l], UI[l]['n']
    stats = ''.join(f'<li>{more(l, n[k], u[t])}</li>' for k, t in (('total', 'imp_unit'), ('reach', 'fb_unit'), ('buys', 'ig_unit'), ('own', 'views')))
    two = ''.join(f'<article class="way"><h3>{e(u[t])}</h3><p>{e(d)}</p><p class="go"><a href="{url(l, "cv/")}#{h}">{e(u["cv"])}</a><a href="{url(l, "portfolio/")}#{h}">{e(u["pf"])}</a></p></article>'
                  for t, h, d in (('t1', 'marketing', ' · '.join(c['disc'][:3])), ('t2', 'systems', c['what'][3][0] + ' · ' + c['what'][5][0])))
    body = f'''<section class="hero"><div class="w"><div class="txt"><h1>{e(u['h1'])}</h1><p>{e(u['intro'])}</p>
<div class="act">{wa(l, text=u['cta'])}<a class="lnk" href="#campaigns">{e(u['campaigns'])}</a></div></div>
<div class="me"><img src="/assets/img/portrait-1100.webp" srcset="/assets/img/portrait-560.webp 560w, /assets/img/portrait-1100.webp 1100w" sizes="(min-width:860px) 560px, 96vw" width="1100" height="1100" alt="{e(c['photo_alt'])}" fetchpriority="high"></div></div></section>
<section class="stats"><ul class="w">{stats}</ul></section>
<section id="campaigns"><div class="w"><h2>{e(u['campaigns'])}</h2>{campaigns(l)}<p class="after"><a class="lnk" href="{url(l, 'portfolio/')}">{e(u['pf'])}</a></p></div></section>
<section><div class="w"><h2>{e(u['videos'])}</h2>{videos(l)}</div></section>
<section><div class="w"><h2>{e(u['two'])}</h2><div class="ways">{two}</div></div></section>
<section><div class="w"><h2>{e(u['brands'])}</h2>{brands(l)}</div></section>'''
    shell(l, '', f'{c["name"]} | {u["h1"]}', u['intro'], body, True)


def cv(l):
    c, u = C[l], UI[l]
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c['facts'])
    what = ''.join(f'<article data-t="{t}"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for t, (a, b) in zip(WHAT, c['what']))
    jobs = ''.join(f'<details class="job" data-t="{t}"{" open" if i == 0 else ""}><summary><span class="role">{e(j["role"])}</span><span class="org">{e(j["org"])}</span><span class="when">{e(j["when"])}</span></summary><ul>'
                   + ''.join(f'<li>{e(x)}</li>' for x in j['items']) + '</ul></details>' for i, (t, j) in enumerate(zip(JOBS, c['jobs'])))
    skills = ''.join(f'<article data-t="{t}"><h3>{e(a)}</h3><ul>' + ''.join(f'<li>{e(x)}</li>' for x in b.split(' · ')) + '</ul></article>' for t, (a, b) in zip(SKILLS, c['skills']))
    certs = ''.join(f'<li data-t="{t}"><b>{e(a)}</b><span>{e(b)}</span></li>' for t, (a, b) in zip(CERTS, c['certs']))
    soc = ''.join(f'<a href="{h}" target="_blank" rel="noopener"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg><span>{e(s[0])}</span>'
                  + (f'<small>{e(s[1])}</small>' if len(s) > 2 else '') + '</a>' for h, _, d, s in c['soc'])
    d = c['degree']
    body = f'''<section class="intro"><div class="w"><img class="face" src="/assets/img/portrait-560.webp" width="560" height="560" alt="{e(c['photo_alt'])}"><div><h1>{e(c['h1'])}</h1><p class="role">{e(c['role'])}</p><p class="tag">{e(c['tag'])}</p><p class="prop">{e(c['prop'])}</p>
<div class="act">{wa(l, 'btn red')}<button class="lnk" type="button" data-print>{e(u['pdf'])}</button></div></div><dl class="facts">{facts}</dl></div></section>
<div class="track"><div class="w">{tabs(l)}</div></div>
<section><div class="w"><h2>{e(c['heads'][0])}</h2><div class="what">{what}</div></div></section>
<section><div class="w"><h2>{e(c['heads'][1])}</h2><div class="jobs">{jobs}</div></div></section>
<section><div class="w"><h2>{e(c['heads'][2])}</h2><div class="skills">{skills}</div><ul class="tools" dir="ltr">{''.join(f'<li>{e(t)}</li>' for t in c['tools'])}</ul></div></section>
<section><div class="w"><h2>{e(c['heads'][3])}</h2><div class="degree"><h3>{e(d[0])}</h3><p>{e(d[1])}</p><p>{e(d[2])} · {e(d[3])}</p></div><ul class="certs">{certs}</ul></div></section>
<section class="noprint"><div class="w"><h2>{e(c['social'])}</h2><div class="soc">{soc}</div><p class="mail"><a href="mailto:{MAIL}">{MAIL}</a><button class="lnk" type="button" data-copy="{MAIL}" data-done="{e(c['copied'])}">{e(c['copy'])}</button></p>
<details class="qr"><summary>{e(c['qr'])}</summary><img src="/assets/qr.svg" width="200" height="200" loading="lazy" alt="{e(c['qr_alt'])}"></details></div></section>'''
    shell(l, 'cv/', c['title'], c['desc'], body)


def portfolio(l):
    c, u = C[l], UI[l]
    steps = ''.join(f'<li>{e(c["jobs"][0]["items"][i])}</li>' for i in (4, 1, 2, 3, 6))
    sys_ = ''.join(f'<article><h3>{e(c["what"][i][0])}</h3><p>{e(c["what"][i][1])}</p></article>' for i in (3, 5))
    body = f'''<section class="intro small"><div class="w"><div><h1>{e(u['pf'])}</h1></div></div></section>
<div class="track"><div class="w">{tabs(l)}</div></div>
<div data-t="m"><section><div class="w"><p class="line">{e(u['t1'])}</p><h2>{e(u['campaigns'])}</h2>{campaigns(l, True)}</div></section>
<section><div class="w"><h2>{e(u['videos'])}</h2>{videos(l)}</div></section>
<section><div class="w"><h2>{e(u['brands'])}</h2>{brands(l)}</div></section></div>
<div data-t="s"><section><div class="w"><p class="line">{e(u['t2'])}</p><h2>{e(c['what'][3][0])}</h2><ol class="steps">{steps}</ol><div class="what two">{sys_}</div></div></section></div>'''
    shell(l, 'portfolio/', f'{u["pf"]} | {c["name"]}', u['intro'], body)


def extras():
    locs = ''.join(f'  <url>\n    <loc>{SITE}{url(l, p)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n' + ''.join(
        f'    <xhtml:link rel="alternate" hreflang="{hl(x)}" href="{SITE}{url(x, p)}"/>\n' for x in LANGS) +
        f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{url("en", p)}"/>\n  </url>\n' for p in PAGES for l in LANGS)
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + locs + '</urlset>\n', 'utf8')
    links = ''.join(f'<a href="{url(l)}" lang="{l}">{C[l]["langname"]}</a>' for l in LANGS)
    (OUT / '404.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>404 | mmuthanna.me</title><link rel="stylesheet" href="{ver("site.css")}"><body class="inner"><main class="w lost"><h1>404</h1><div class="soc">{links}</div></main></body></html>\n', 'utf8')


if __name__ == '__main__':
    for l in LANGS:
        home(l); cv(l); portfolio(l)
    extras()
    print(len(LANGS) * 3, 'pages')
