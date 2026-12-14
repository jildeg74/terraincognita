"""Generate one static page per question and language, a list page and an about page per language.
Called by build_site.py. Uses the UI strings of the page template (extracted with Node) and tools/strings.json.
"""
import json, os, re, subprocess, html

BASE = 'https://terraincognita.ca'
LANGS = ['en', 'fr', 'zh', 'es', 'hi', 'ar', 'pt']
LNAME = {'en': 'English', 'zh': '中文', 'es': 'Español', 'hi': 'हिन्दी', 'ar': 'العربية', 'fr': 'Français', 'pt': 'Português'}
DKEYS = ['P', 'V', 'E', 'M', 'I', 'T', 'H']
e = lambda s: html.escape(str(s or ''), quote=True)


def extract_ui(page):
    a = page.index('const LANGS=')
    b = page.index('const EXTRA=')
    js = page[a:b] + '\nprocess.stdout.write(JSON.stringify(UI,(k,v)=>typeof v==="function"?undefined:v));'
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)


def extract_tokens(page):
    m = re.search(r'(:root\{.*?:root\[data-theme="light"\]\{.*?\})', page, re.S)
    return m.group(1)


CSS = '''
body{background:var(--bg);color:var(--fg);font:16px/1.6 var(--f-body);margin:0}
.w{max-width:760px;margin:0 auto;padding-block:28px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
a{color:var(--accent)}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px 16px;margin-bottom:24px}
.brand{font-family:var(--f-display);font-size:26px;color:var(--fg);text-decoration:none;letter-spacing:.02em}
.langs{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:13px}
.langs a[aria-current]{color:var(--fg);font-weight:600;text-decoration:none}
h1{font-size:clamp(24px,4.4vw,34px);line-height:1.2;margin:8px 0 10px;text-wrap:balance}
h2{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:28px 0 6px;font-weight:600}
p{margin:0 0 10px;max-width:68ch}
.dom{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--muted)}
.dom i{width:10px;height:10px;border-radius:50%;background:var(--c)}
.near{display:inline-block;font:500 12px var(--f-mono);border:1px solid var(--line);border-radius:999px;padding:2px 10px;color:var(--muted)}
ul{padding-inline-start:20px;margin:0}
li{margin:4px 0}
.ty{font:500 11px var(--f-mono);color:var(--muted);border:1px solid var(--line);border-radius:4px;padding:1px 6px;margin-inline-start:6px;white-space:nowrap}
.ty.s{color:var(--fg);border-color:var(--muted)}
.meta{font:12.5px var(--f-mono);color:var(--muted);margin-top:28px}
.near[data-n="3"]{background:var(--accent);border-color:var(--accent);color:var(--bg2)}
.hist{font-size:14px;color:var(--muted)}.hist time{font-family:var(--f-mono);color:var(--fg)}
.detail h3{font-size:16px;margin:18px 0 4px}.detail sup a{text-decoration:none;font-size:11px;padding:0 1px}.dsrc{font-size:14px}.dsrc li:target{background:var(--line)}
.why{font-size:17px;border-inline-start:3px solid var(--accent);padding-inline-start:12px}
.cta{display:inline-block;margin-top:18px;font-weight:600}
.group{margin-top:26px}
.group h2{display:flex;align-items:center;gap:8px}
.group h2 i{width:10px;height:10px;border-radius:50%;background:var(--c)}
.group li small{color:var(--muted)}
footer{margin-top:40px;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--muted);display:flex;flex-wrap:wrap;gap:6px 18px}
'''


DOI = 'https://doi.org/10.5281/zenodo.24356516'
DATASET_DESC = 'A living map of the great open questions of science: for each question, what we know, what blocks us, current leads, research sub-questions and typed sources, in seven languages, checked every week.'


# Cloudflare Web Analytics: cookie-free visit statistics (public token, visible in every page)
CFWA = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "c7566d18a67c4768a4f70562d6c9e3df"}'></script><!-- End Cloudflare Web Analytics -->"""


def ldjson(obj):
    if not obj:
        return ''
    return '\n<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def trim(x, n=155):
    x = ' '.join(str(x).split())
    if len(x) <= n: return x
    c = x[:n]
    k = max(c.rfind(' '), c.rfind('。'), c.rfind('，'))
    return (c[:k] if k > n * 0.6 else c).rstrip(' ,;:.、。，') + '…'


def shell(lang, title, desc, path, body, tokens, alt_path, ld=None):
    desc = trim(desc)
    d = ' dir="rtl"' if lang == 'ar' else ''
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/{alt_path}">' for l in LANGS)
    return f'''<!doctype html>
<html lang="{lang}"{d}><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>{ldjson(ld)}
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}/{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="icon" href="/favicon-192.png" sizes="192x192" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">{alts}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{BASE}/{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Terra Incognita"><meta property="og:image" content="{BASE}/og.jpg?v=3"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<style>*,*::before,*::after{{box-sizing:border-box}}{tokens}{CSS}</style>
</head><body><div class="w">{body}</div>
{CFWA}</body></html>
'''


def top(lang, alt_path):
    links = ''.join(f'<a href="../{l}/{alt_path}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else '') + f'>{LNAME[l]}</a>' for l in LANGS)
    return f'<div class="top"><a class="brand" href="../?lang={lang}">Terra Incognita</a><nav class="langs" aria-label="Language">{links}</nav></div>'


def foot(lang, X):
    return (f'<footer><a href="../?lang={lang}">{e(X["map"])}</a><a href="index.html">{e(X["list"])}</a>'
            f'<a href="about.html">{e(X["about"])}</a><a href="../data.json">data.json · CC BY 4.0</a></footer>')


def build(page, docs, out, changes=()):
    ui = extract_ui(page)
    tokens = extract_tokens(page)
    S = json.load(open(os.path.join(os.path.dirname(__file__), 'strings.json'), encoding='utf-8'))
    by = {d['id']: d for d in docs}
    hist = {}
    for c in sorted(changes, key=lambda c: c.get('date', ''), reverse=True):
        for it in c.get('items', []):
            if it.get('q') in by:
                h = hist.setdefault(it['q'], {}).setdefault(c['date'], [])
                if it.get('f') not in h:
                    h.append(it.get('f'))
    urls = []
    for lang in LANGS:
        t, X = ui[lang], S[lang]
        os.makedirs(os.path.join(out, lang), exist_ok=True)
        tx = lambda d: {**d['i18n'].get('en', {}), **d['i18n'].get(lang, {})}
        near = lambda d: (X['solved'] + (' · ' + d['solved'] if d.get('solved') else '')) if d['n'] == 3 else t['near'][d['n']]
        flab = {'known': t['known'], 'block': t['block'], 'leads': t['leads'], 'src': t['src'], 'sub': t['subq'], 'n': X['status'], 'links': t['rel'], 'new': X['newq'], 'detail': X['detail'], 'why': X['why']}
        for d in docs:
            a = tx(d)
            subs = ''.join(f'<li>{e(s.get(lang) or s.get("en"))}</li>' for s in d.get('sub', []))
            rel = ''.join(f'<li><a href="{l}.html">{e(tx(by[l])["t"])}</a></li>' for l in d.get('links', []) if l in by)
            srcs = ''.join(
                f'<li><a href="{e(s["u"])}" rel="noopener">{e(s["t"])}</a><span class="ty{" s" if s["ty"] in ("study", "reference") else ""}">{e(t["ty"].get(s["ty"], s["ty"]))}</span></li>'
                for s in d['src'])
            det = a.get('detail') if d.get('dsrc') else None
            dsec = ''
            if det:
                cite = lambda txt: re.sub(r'\[(\d+)\]', lambda m: f'<sup><a href="#r{m.group(1)}">{m.group(1)}</a></sup>', e(txt))
                dsec = f'<section class="detail" id="detail"><h2>{e(X["detail"])}</h2>' + ''.join(
                    f'<h3>{e(X[h])}</h3><p>{cite(det[k])}</p>' for k, h in (('state', 'dState'), ('ideas', 'dIdeas'), ('settle', 'dSettle'), ('recent', 'dRecent')) if det.get(k))
                dsec += f'<h3>{e(X["dSrc"])}</h3><ol class="dsrc">' + ''.join(
                    f'<li id="r{n}"><a href="{e(s["u"])}" rel="noopener">{e(s["t"])}</a><span class="ty{" s" if s["ty"] in ("study", "reference") else ""}">{e(t["ty"].get(s["ty"], s["ty"]))}</span></li>'
                    for n, s in enumerate(d['dsrc'], 1)) + '</ol></section>'
            revs = d.get('rev', [])
            rv = (f'<p>{e(t["revBy"])} ' + ', '.join(e(r["name"]) + (f' ({e(r["affil"])})' if r.get('affil') else '') for r in revs) + '</p>') if revs else f'<p class="meta">{e(t["notRev"])}</p>'
            hs = hist.get(d['id'], {})
            hl = ''.join(f'<li><time>{e(dt)}</time> · {e(", ".join(flab.get(f, f) for f in fs if f))}</li>' for dt, fs in hs.items())
            hsec = f'<h2>{e(X["history"])}</h2>' + (f'<ul class="hist">{hl}</ul>' if hl else f'<p class="meta">{e(X["histNone"])}</p>')
            body = (top(lang, d['id'] + '.html') +
                    f'<div class="dom" style="--c:var(--d-{d["d"]})"><i></i>{e(t["dom"][d["d"]])}</div>'
                    f'<h1>{e(a["t"])}</h1><span class="near"{' data-n="3"' if d["n"] == 3 else ''}>{e(near(d))}</span>'
                    + (f'<h2>{e(X["why"])}</h2><p class="why">{e(a["why"])}</p>' if a.get('why') else '') +
                    f'<h2>{e(t["known"])}</h2><p>{e(a["known"])}</p>'
                    f'<h2>{e(t["block"])}</h2><p>{e(a["block"])}</p>'
                    f'<h2>{e(t["leads"])}</h2><p>{e(a["leads"])}</p>' +
                    dsec +
                    (f'<h2>{e(t["subq"])}</h2><ul>{subs}</ul>' if subs else '') +
                    (f'<h2>{e(t["rel"])}</h2><ul>{rel}</ul>' if rel else '') +
                    f'<h2>{e(t["src"])}</h2><ul>{srcs}</ul>{rv}'
                    f'<p class="meta">{e(X["checked"])}: {e(d.get("checked", ""))}</p>' + hsec +
                    f'<a class="cta" href="../?lang={lang}#{d["id"]}">{e(X["map"])} {"←" if lang == "ar" else "→"}</a>' + foot(lang, X))
            open(os.path.join(out, lang, d['id'] + '.html'), 'w', encoding='utf-8').write(
                shell(lang, f'{a["t"]} · Terra Incognita', a.get('why') or a['known'], f'{lang}/{d["id"]}.html', body, tokens, d['id'] + '.html', {
                    '@context': 'https://schema.org', '@type': 'WebPage', 'url': f'{BASE}/{lang}/{d["id"]}.html',
                    'name': a['t'], 'description': a.get('why') or a['known'], 'inLanguage': lang, 'dateModified': d.get('checked', ''),
                    'license': 'https://creativecommons.org/licenses/by/4.0/',
                    'isPartOf': {'@type': 'Dataset', 'name': 'Terra Incognita', 'description': DATASET_DESC, 'url': BASE + '/', 'identifier': DOI, 'creator': {'@type': 'Organization', 'name': 'Juvason', 'url': 'https://juvason.com'}, 'license': 'https://creativecommons.org/licenses/by/4.0/'},
                    'mainEntity': {'@type': 'Question', 'name': a['t'], 'text': a['t'], 'about': t['dom'][d['d']]},
                    'citation': [{'@type': 'CreativeWork', 'name': s['t'], 'url': s['u']} for s in d['src'] + d.get('dsrc', [])]}))
            urls.append(f'{lang}/{d["id"]}.html')
        groups = ''
        for k in DKEYS:
            items = sorted((d for d in docs if d['d'] == k), key=lambda d: tx(d)['t'])
            if not items:
                continue
            lis = ''.join(f'<li><a href="{d["id"]}.html">{e(tx(d)["t"])}</a> <small>· {e(near(d))}</small></li>' for d in items)
            groups += f'<section class="group"><h2 style="--c:var(--d-{k})"><i></i>{e(t["dom"][k])}</h2><ul>{lis}</ul></section>'
        body = top(lang, 'index.html') + f'<h1>{e(X["list"])}</h1><p>{e(X["listIntro"])}</p>{groups}' + foot(lang, X)
        open(os.path.join(out, lang, 'index.html'), 'w', encoding='utf-8').write(
            shell(lang, f'{X["list"]} · Terra Incognita', X['listIntro'], f'{lang}/index.html', body, tokens, 'index.html'))
        secs = ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in X['aboutBody']).replace('contact@terraincognita.ca', '<a href="mailto:contact@terraincognita.ca">contact@terraincognita.ca</a>').replace('https://doi.org/10.5281/zenodo.24356516', '<a href="https://doi.org/10.5281/zenodo.24356516">https://doi.org/10.5281/zenodo.24356516</a>').replace('https://www.cloudflare.com/privacypolicy/', '<a href="https://www.cloudflare.com/privacypolicy/" dir="ltr" rel="noopener" style="overflow-wrap:anywhere">https://www.cloudflare.com/privacypolicy/</a>')
        body = top(lang, 'about.html') + f'<h1>{e(X["aboutTitle"])}</h1>{secs}' + foot(lang, X)
        open(os.path.join(out, lang, 'about.html'), 'w', encoding='utf-8').write(
            shell(lang, f'{X["aboutTitle"]}', X['aboutBody'][0][1], f'{lang}/about.html', body, tokens, 'about.html'))
        urls += [f'{lang}/index.html', f'{lang}/about.html']
    return urls, {l: {k: S[l][k] for k in ('list', 'about', 'solved', 'page', 'newq', 'why', 'readMore', 'readMeta')} for l in LANGS}
