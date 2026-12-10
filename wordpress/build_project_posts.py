#!/usr/bin/env python3
"""Recent Projects posts: one standard body for every project post.

Fill in an entry in project_posts.json, run this script, and paste dist/posts/<slug>.html into a single
Elementor HTML widget in the post (replacing the old text, buttons, and images in the post body).
The theme's single post template still supplies the banner (featured image and title), previous/next,
and related posts; see STAFF-GUIDE-project-posts.md for the one-time template changes.

Every post gets the same parts, in the same order:
  summary · buttons · Key Numbers (3 or 4) · About the Project · Key Findings · What We Delivered
  sidebar: Project Details (status, program, area, timeline, partners, funding) · Downloads · Contact
A part with no content is left out. Text in [square brackets] is a placeholder: it shows yellow in the
preview and must be replaced before the post goes live (the script warns about it).

Previews (with the live header and footer) go to concepts/b-explore/wp-project-post/<slug>.html.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = '/about/services/'
PROGRAM_URL = {
    'Resiliency Planning': S + 'resiliency-planning/',
    'Emergency Management': S + 'emergency-management/',
    'Environmental Planning': S + 'environmental-planning/',
    'Economic Development': S + 'economic-development/',
    'Data & Technology': S + 'civic-technology/',
}
REQUEST = S + 'request-technical-assistance/'
STATUS_CLASS = {'Upcoming': 'upcoming', 'In Progress': 'active', 'Ongoing': 'ongoing', 'Completed': 'done'}

CSS = r"""
#tbx-post{--n:#0E2229;--hd:#18596B;--t:#18596B;--ink:#1F2D33;--ink2:#4A5A60;--line:#D6E1E4;--sun:#E59642;--soft:#F3F7F8;
  --sans:"Public Sans","Helvetica Neue",Arial,sans-serif;--serif:"Merriweather",Georgia,serif;--px:20px;
  font-family:var(--sans);color:var(--ink);font-size:17px;line-height:1.6;max-width:1221px;margin:0 auto;
  padding:clamp(2rem,3.5vw,3.125rem) var(--px) clamp(2.5rem,5vw,4rem);box-sizing:border-box;text-align:left}
@media(min-width:768px){#tbx-post{--px:5vw}}
@media(min-width:1240px){#tbx-post{--px:0px}}
#tbx-post *,#tbx-post *::before,#tbx-post *::after{box-sizing:border-box}
#tbx-post h2,#tbx-post h3,#tbx-post p,#tbx-post ul,#tbx-post dl,#tbx-post dd{margin:0;padding:0}
#tbx-post ul{list-style:none}
#tbx-post li{margin:0}
#tbx-post a{color:var(--t);text-decoration:underline;text-underline-offset:3px}
#tbx-post a:hover{color:var(--n)}
#tbx-post a:focus-visible{outline:3px solid var(--sun);outline-offset:2px;border-radius:3px}
#tbx-post .pp-grid{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(2rem,4vw,4rem);align-items:start}
#tbx-post .pp-lede{font-size:1.2rem;line-height:1.6;color:var(--n);margin:0 0 1.5rem}
#tbx-post .pp-actions{display:flex;flex-wrap:wrap;gap:.75rem;margin:0 0 2.5rem}
#tbx-post .pp-btn{display:inline-flex;align-items:center;gap:.5rem;min-height:46px;padding:.6rem 1.25rem;border-radius:999px;font:700 .95rem/1.2 var(--sans);text-decoration:none!important;background:var(--n);color:#fff!important;border:2px solid var(--n)}
#tbx-post .pp-btn:hover{background:var(--hd);border-color:var(--hd)}
#tbx-post .pp-btn.alt{background:#fff;color:var(--n)!important}
#tbx-post .pp-btn.alt:hover{background:var(--soft)}
#tbx-post .pp-btn svg{width:16px;height:16px;flex:none}
#tbx-post section{margin:0 0 2.5rem}
#tbx-post section:last-child{margin-bottom:0}
#tbx-post h2{font:900 clamp(1.4rem,2.2vw,1.75rem)/1.2 var(--serif);color:var(--hd);margin:0 0 .9rem;letter-spacing:normal;text-transform:none;border:0}
#tbx-post .pp-main p+p{margin-top:1rem}
#tbx-post .pp-stats ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden}
#tbx-post .pp-stats li{background:#fff;padding:1.1rem 1.2rem 1.2rem;display:flex;flex-direction:column;gap:.35rem}
#tbx-post .pp-stats b{font:900 clamp(1.7rem,2.6vw,2.2rem)/1.1 var(--serif);color:var(--hd);letter-spacing:-.01em}
#tbx-post .pp-stats span{font-size:.92rem;line-height:1.45;color:var(--ink2)}
#tbx-post .pp-list li{position:relative;padding:0 0 0 1.4rem;margin:0 0 .7rem}
#tbx-post .pp-list li::before{content:"";position:absolute;left:0;top:.62em;width:.55rem;height:.55rem;border-radius:50%;background:var(--sun)}
#tbx-post .pp-award{display:flex;gap:.75rem;align-items:flex-start;background:var(--soft);border-left:4px solid var(--sun);border-radius:6px;padding:.9rem 1.1rem;margin:0 0 2.5rem;font-weight:600;color:var(--n)}
#tbx-post .pp-award svg{width:22px;height:22px;flex:none;color:var(--sun);margin-top:.1rem}
#tbx-post .pp-aside{background:var(--soft);border-radius:10px;padding:1.4rem 1.5rem;position:sticky;top:140px}
#tbx-post .pp-aside h2{font-size:1.1rem;margin:0 0 .75rem}
#tbx-post .pp-aside h2:not(:first-child){margin-top:1.6rem;padding-top:1.4rem;border-top:1px solid var(--line)}
#tbx-post .pp-aside dl{display:grid;gap:.75rem;font-size:.95rem;line-height:1.45}
#tbx-post .pp-aside dt{font:800 .72rem/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);margin:0 0 .2rem}
#tbx-post .pp-aside dd{color:var(--n);font-weight:600}
#tbx-post .pp-st{display:inline-block;padding:.22rem .55rem;border-radius:5px;font:800 .7rem/1.2 var(--sans);letter-spacing:.07em;text-transform:uppercase;background:#fff;color:var(--n);border:1px solid var(--line)}
#tbx-post .pp-st.active{background:#E59642;color:#0E2229;border-color:#E59642}
#tbx-post .pp-st.upcoming{background:#18596B;color:#fff;border-color:#18596B}
#tbx-post .pp-st.ongoing{background:#fff;color:#18596B;border-color:#18596B}
#tbx-post .pp-dl li{border-top:1px solid var(--line)}
#tbx-post .pp-dl li:last-child{border-bottom:1px solid var(--line)}
#tbx-post .pp-dl a{display:grid;grid-template-columns:28px minmax(0,1fr);gap:.1rem .7rem;padding:.75rem 0;text-decoration:none;color:var(--n)}
#tbx-post .pp-dl svg{grid-row:1/span 2;width:24px;height:24px;color:var(--hd);margin-top:.1rem}
#tbx-post .pp-dl b{font-size:.95rem;line-height:1.35}
#tbx-post .pp-dl a:hover b{text-decoration:underline}
#tbx-post .pp-dl span{font-size:.82rem;color:var(--ink2)}
#tbx-post .pp-who{font-size:.95rem;line-height:1.5}
#tbx-post .pp-who b{display:block;color:var(--n)}
#tbx-post .pp-who span{display:block;color:var(--ink2);margin-bottom:.35rem}
#tbx-post .pp-req{display:flex;justify-content:center;width:100%;margin-top:1.4rem;background:#E59642;border-color:#E59642;color:#0E2229!important}
#tbx-post .pp-req:hover{background:#F0AE65;border-color:#F0AE65}
#tbx-post .tbd{background:#FFF1B8;box-shadow:0 0 0 2px #FFF1B8;border-radius:2px}
@media(max-width:980px){#tbx-post .pp-grid{grid-template-columns:1fr}#tbx-post .pp-aside{position:static}}
@media(max-width:520px){#tbx-post .pp-stats ul{grid-template-columns:1fr 1fr}#tbx-post .pp-stats li{padding:.9rem}#tbx-post .pp-btn{width:100%;justify-content:center}}
"""

I_DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h9l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 2v6h6M13 11v7M9.5 14.5L13 18l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_EXT = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3H3v10h10v-3M9 3h4v4M13 3L7 9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_AWARD = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'


def t(s):
    """Escape text and mark [placeholders]."""
    return re.sub(r'\[([^\]]+)\]', r'<span class="tbd">[\1]</span>', html.escape(s, quote=False))


def ext(href):
    return href.startswith('http') and 'tbrpc.org/' not in href.split('?')[0][:30]


def a(text, href, cls=''):
    tgt = ' target="_blank" rel="noopener"' if ext(href) else ''
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{html.escape(href)}"{tgt}>{text}</a>'


def body(d):
    out = []
    dls = d.get('downloads') or []
    btns = []
    if dls:
        btns.append(a(I_DL + 'Download the Report', dls[0][1], 'pp-btn'))
    for txt, href in (d.get('links') or [])[:1]:
        btns.append(a(t(txt) + (I_EXT if ext(href) else I_ARROW), href, 'pp-btn alt'))
    main = [f'<p class="pp-lede">{t(d["summary"])}</p>']
    if btns:
        main.append(f'<div class="pp-actions">{"".join(btns)}</div>')
    if d.get('recognition'):
        main.append(f'<p class="pp-award">{I_AWARD}<span>{t(d["recognition"])}</span></p>')
    if d.get('stats'):
        lis = ''.join(f'<li><b>{t(v)}</b><span>{t(l)}</span></li>' for v, l in d['stats'])
        main.append(f'<section class="pp-stats" aria-labelledby="pp-num"><h2 id="pp-num">Key Numbers</h2><ul>{lis}</ul></section>')
    if d.get('overview'):
        main.append('<section><h2>About the Project</h2>' + ''.join(f'<p>{t(p)}</p>' for p in d['overview']) + '</section>')
    if d.get('findings'):
        main.append('<section><h2>Key Findings</h2><ul class="pp-list">' + ''.join(f'<li>{t(x)}</li>' for x in d['findings']) + '</ul></section>')
    if d.get('deliverables'):
        main.append('<section><h2>What We Delivered</h2><ul class="pp-list">' + ''.join(f'<li>{t(x)}</li>' for x in d['deliverables']) + '</ul></section>')

    rows = []
    st = d.get('status', 'Completed')
    rows.append(('Status', f'<span class="pp-st {STATUS_CLASS.get(st, "done")}">{t(st)}</span>'))
    progs = d.get('programs') or []
    if progs:
        rows.append(('Program', ', '.join(a(t(p), PROGRAM_URL[p]) if p in PROGRAM_URL else t(p) for p in progs)))
    for key, label in (('area', 'Area'), ('timeline', 'Timeline')):
        if d.get(key):
            rows.append((label, t(d[key])))
    if d.get('partners'):
        rows.append(('Partners', '<br>'.join(t(p) for p in d['partners'])))
    if d.get('funding'):
        rows.append(('Funding', t(d['funding'])))
    side = ['<h2>Project Details</h2><dl>' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + '</dl>']
    if dls:
        side.append('<h2>Downloads</h2><ul class="pp-dl">' + ''.join(
            f'<li>{a(I_DL + f"<b>{t(n)}</b><span>{t(m)}</span>", h)}</li>' for n, h, m in dls) + '</ul>')
    if d.get('contact'):
        name, title, email, phone = d['contact']
        side.append(f'<h2>Questions?</h2><p class="pp-who"><b>{t(name)}</b><span>{t(title)}</span>'
                    f'<a href="mailto:{html.escape(email)}">{t(email)}</a><br>{t(phone)}</p>')
    side.append(a('Request Similar Work', REQUEST, 'pp-btn pp-req'))
    return (f'<div id="tbx-post"><div class="pp-grid"><div class="pp-main">{"".join(main)}</div>'
            f'<aside class="pp-aside" aria-label="Project details">{"".join(side)}</aside></div></div>')


def preview(d, block):
    """Live header, a stand-in for the theme banner (featured image, dark overlay, title), the block, footer."""
    head = open(os.path.join(HERE, 'dist', 'header-global.html')).read()
    foot = open(os.path.join(HERE, 'dist', 'footer.html')).read()
    img = d.get('image', '')
    prog = (d.get('programs') or [''])[0]
    banner = f"""<div class="mock-hero" style="background-image:linear-gradient(90deg,rgba(14,34,41,.88) 0%,rgba(14,34,41,.7) 55%,rgba(14,34,41,.35) 100%),url('{img}')">
<div class="mh-in"><p class="mh-crumbs"><a href="https://tbrpc.org/">Home</a> › <a href="https://tbrpc.org/projects/">Recent Projects</a> › {html.escape(prog)}</p>
<h1>{html.escape(d['title'])}</h1></div></div>"""
    css = """body{margin:0;font-family:"Public Sans",Arial,sans-serif}
.mock-hero{background-size:cover;background-position:center;min-height:340px;display:flex;align-items:flex-end;color:#fff}
.mh-in{width:100%;max-width:1221px;margin:0 auto;padding:3rem 5vw 2.75rem;box-sizing:border-box}
@media(min-width:1240px){.mh-in{padding-left:0;padding-right:0}}
.mh-crumbs{margin:0 0 .9rem;font-size:.95rem}.mh-crumbs a{color:#fff}
.mock-hero h1{margin:0;font:900 clamp(2rem,4vw,3.25rem)/1.12 Merriweather,Georgia,serif;max-width:22em;text-wrap:balance}
.mock-note{max-width:1221px;margin:0 auto 2rem;padding:0 5vw;box-sizing:border-box;font-size:.85rem;color:#4A5A60}
@media(min-width:1240px){.mock-note{padding:0}}"""
    tags = ', '.join(d.get('tags', []))
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(d["title"])} (project post preview)</title><style>{css}</style></head><body>\n{head}\n{banner}\n{block}\n'
            f'<p class="mock-note">Preview. The banner above stands in for the theme template. Tags for this post: {html.escape(tags)}.</p>\n{foot}</body></html>\n')


def main():
    data = json.load(open(os.path.join(HERE, 'project_posts.json')))
    out = os.path.join(HERE, 'dist', 'posts'); os.makedirs(out, exist_ok=True)
    prev = os.path.join(ROOT, 'concepts', 'b-explore', 'wp-project-post'); os.makedirs(prev, exist_ok=True)
    for slug, d in data.items():
        if slug.startswith('_'): continue
        block = (f'<!-- TBRPC project post body ({slug}): generated by wordpress/build_project_posts.py from project_posts.json -->\n'
                 f'<style>{CSS.strip()}</style>\n{body(d)}\n')
        open(os.path.join(out, slug + '.html'), 'w').write(block)
        open(os.path.join(prev, slug + '.html'), 'w').write(preview(d, block))
        strs = []
        def walk(x):
            if isinstance(x, str): strs.append(x)
            elif isinstance(x, list): [walk(y) for y in x]
            elif isinstance(x, dict): [walk(y) for y in x.values()]
        walk(d)
        todo = sorted({m for x in strs for m in re.findall(r'\[([^\]]+)\]', x)})
        print(f'built dist/posts/{slug}.html' + (f'  ** {len(todo)} placeholder(s) to fill: ' + '; '.join(todo) if todo else ''))


if __name__ == '__main__':
    main()
