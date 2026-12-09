#!/usr/bin/env python3
"""Builds the standalone tbrpc.org header from menu.json and the concept's styles.

Outputs
  dist/header-global.html   paste into the Global Header template (one HTML widget)
  dist/header-home.html     paste into the Header - Homepage template (transparent over the hero)
  ../concepts/b-explore/wp-header/  preview pages for the tester site
Run:  python3 -I build_header.py   (needs the concept served on localhost:8765)
"""
import base64, html, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CONCEPT = os.path.join(HERE, '..', 'concepts', 'b-explore')
M = json.load(open(os.path.join(HERE, 'menu.json'), encoding='utf-8'))
URLS = M.get('urls', {})
GLOBE = '<svg class="tbx-globe" viewBox="2 2 20 20" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 3.9 5.5 3.9 9s-1.300 6.500-3.900 9c-2.600-2.500-3.900-5.500-3.900-9s1.300-6.500 3.900-9z"/></g></svg>'
ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M1 4l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
MISSING = []
def t(s): return html.escape(re.sub(r'\band\b', '&', s))          # site style: "&" in menu titles
def u(label, given=None):
    url = given if given and given != '#' else URLS.get(label, '#')
    if url == '#' and label not in MISSING: MISSING.append(label)
    return html.escape(url)
def ext(url): return ' target="_blank" rel="noopener"' if url.startswith('http') and 'tbrpc.org' not in url else ''
def a(label, cls='', inner=None, given=None):
    url = u(label, given)
    return f'<a{" class=%s" % json.dumps(cls) if cls else ""} href="{url}"{ext(url)}>{inner or t(label)}</a>'
def data_uri(name):
    return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(CONCEPT, name), 'rb').read()).decode()
def logo(key, name, embed):
    return M.get(key) or (data_uri(name) if embed else '../' + name)

def title(s, su, cls):
    # Sections without a landing page get a plain heading instead of a link
    if su == '#': return f'<span class="{cls}">{t(s["label"])}</span>'
    return f'<a class="{cls}" href="{su}">{t(s["label"])} <span class="arrow">{ARROW}</span></a>'

def concept_data():
    import ast
    want = ('EV_STYLE', 'UPCOMING', 'RECENT_ITEMS', 'POST_TAGS', 'EV_TAGS'); D = {}
    for n in ast.parse(open(os.path.join(CONCEPT, 'build.py'), encoding='utf-8').read()).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in want: D[n.targets[0].id] = ast.literal_eval(n.value)
    return D
CD = concept_data()
def feed_config(embed):
    F = M['feeds']; ck = F.get('concept_keys', {}); pt = dict(CD['POST_TAGS']); match = {}
    for s in M['sections']:
        k = s['key']
        if k in F['everything']: continue
        keys = ck.get(k, [k])
        match[k] = {'p': sorted({w for c in keys for w in pt.get(c, []) if w}), 'e': sorted({w for w, ts in CD['EV_TAGS'] if set(ts) & set(keys)})}
    return {'posts': F['posts'] if embed else 'sample-posts.json', 'events': F['events'] if embed else 'sample-events.json',
            'all': [t(F['all_updates']['label']), F['all_updates']['url']], 'cal': [t(F['calendar']['label']), F['calendar']['url']],
            'everything': F['everything'], 'postsOnly': F['posts_only'], 'meetingsOnly': F['meetings_only'], 'match': match,
            'colors': [[k, bg] for k, bg, fg, img in CD['EV_STYLE']],
            'feat': {'slug': [x.lower() for x in F['featured']['slug'] + F['featured']['names']], 'tags': F['featured']['tags'] if embed else None, 'cats': F['featured']['categories'] if embed else None, 'posts': F['featured']['posts']}}
FEATURED_SAMPLE = ('Registration Is Open', 'Tree Canopy', 'Dengue')
def samples():
    # Stand-ins for the two live feeds, in the same shape WordPress returns, so the preview runs the real code path
    import datetime as dt
    posts = [{'id': i, 'date': d + 'T09:00:00', 'link': '#', 'title': {'rendered': html.escape(ti)},
              '_embedded': {'wp:featuredmedia': [{'source_url': '../img/' + img}], 'wp:term': [[{'name': kind}]] + ([[{'name': 'Featured News', 'slug': 'featured-news'}]] if any(x in ti for x in FEATURED_SAMPLE) else [])}} for i, (d, kind, ti, src, href, img) in enumerate(CD['RECENT_ITEMS'])]
    today = dt.date.today().isoformat(); evs = []
    for i, (d, ti, w, tags) in enumerate(CD['UPCOMING']):
        if d < today: continue
        mt = re.search(r'(\d+):(\d+) ([ap])\.m\.', w); hh = (int(mt.group(1)) % 12 + (12 if mt.group(3) == 'p' else 0)) if mt else 0
        venue = w.split(' · ')[-1] if ' · ' in w else ''
        evs.append({'id': i, 'title': html.escape(ti), 'url': '#', 'start_date': f'{d} {hh:02d}:{mt.group(2) if mt else "00"}:00', 'all_day': not mt, 'venue': {'venue': venue}, 'categories': []})
    return posts, {'events': evs}
# Markup the menu script builds from the feeds; this copy only exists so the matching styles are collected
SAMPLE = '<div><p class="label">Updates</p><ul class="p-feat"><li><img src="" alt="" width="700" height="438"><div><span class="kind">News</span><h3><a href="#">Title</a></h3><span class="meta">December 1, 2026</span></div></li><li class="fit-hide"></li></ul><a class="mev-all" href="#">All ' + ARROW + '</a><div class="mev-wrap"><p class="label">Upcoming Meetings</p><ul class="mev-list"><li class="mev"><span class="d"><span>Dec</span><b>14</b></span><div><a href="#">Meeting</a><span>Monday</span></div></li></ul><a class="mev-all" href="#">Full ' + ARROW + '</a></div></div>'

SAMPLE_HOME = '<div class="home-row"><div><p class="label">Updates</p><div class="feat"><article><img src="" alt="" width="700" height="438"><span class="kind">News</span><h3><a href="#">Title</a></h3><span class="meta">December 1, 2026</span></article><article class="fit-hide"></article></div><a class="mev-all" href="#">All ' + ARROW + '</a></div><div class="mev-wrap"><p class="label">Upcoming Meetings</p><ul class="mev-list"><li class="mev"><span class="d"><span>Dec</span><b>14</b></span><div><a href="#">Meeting</a><span>Monday</span></div></li></ul><a class="mev-all" href="#">Full ' + ARROW + '</a></div></div>'

SAMPLE_STRIP = '<nav class="subnav scroll-strip"><ul class="more at-end"><li><a href="#" aria-current="page">Page</a></li></ul><button type="button" class="strip-arrow prev" hidden><svg viewBox="0 0 12 12"></svg></button><button type="button" class="strip-arrow next"><svg viewBox="0 0 12 12"></svg></button></nav>'

def header(embed):
    S = M['sections']; by = {s['key']: s for s in S}
    tabs = f'<li role="presentation"><button type="button" role="tab" id="tbx-t-home" aria-controls="tbx-p-home" aria-selected="true" tabindex="0" data-href="{html.escape(M["home_url"])}">Home</button></li>'
    panels = ''
    for s in S:
        k = s['key']; su = '#' if s.get('no_page') else u(s['label'], s.get('url'))
        tabs += f'<li role="presentation"{" class=grp" if s.get("group") else ""}><button type="button" role="tab" id="tbx-t-{k}" aria-controls="tbx-p-{k}" aria-selected="false" tabindex="-1" data-href="{su}">{t(s["label"])}</button></li>'
        # a link can be [parent, [children]]: the parent shows as a sub-heading link with its children indented under it
        CTA = set(M.get('cta_links', []))
        lis = ''.join((f'<li class="p-cta" data-short="{html.escape(M.get("cta_short", {}).get(l, l))}"{" data-home" if M.get("cta_home", {}).get(l) == k else ""}>{a(l, inner=t(l) + ARROW)}</li>' if l in CTA else f'<li>{a(l, inner=t(l) + ARROW)}</li>') if isinstance(l, str) else
                      (f'<li class="p-parent">{a(l[0], inner=t(l[0]) + ARROW)}</li>' if URLS.get(l[0], '#') != '#' else f'<li class="p-parent"><span>{t(l[0])}</span></li>') + ''.join(f'<li class="p-child">{a(c, inner=t(c) + ARROW)}</li>' for c in l[1])
                      for l in s['links'])
        panels += f'''<div class="panel" id="tbx-p-{k}" role="tabpanel" aria-labelledby="tbx-t-{k}" data-active="false">
          <button type="button" class="back">All Sections</button>
          <div class="panel-grid"><div>{title(s, su, "p-title")}<ul class="p-links">{lis}</ul></div><div class="tbx-feed" data-key="{k}"></div></div>
        </div>'''
    for i, p in enumerate(M.get('plain_links', [])):
        tabs += f'<li role="presentation"{" class=grp" if i == 0 and False else ""}>{a(p["label"], given=p.get("url"))}</li>'
    drops = ''
    for k in M.get('quick_dropdowns', []):
        s = by[k]; su = '#' if s.get('no_page') else u(s['label'], s.get('url'))
        lis = ''.join(f'<li>{a(l)}</li>' for l in s['links'])
        drops += f'''<div class="dd"><button type="button" aria-expanded="false" aria-controls="tbx-drop-{k}">{t(s["label"])} {CHEV}</button>
      <div class="drop" id="tbx-drop-{k}">{title(s, su, "drop-title")}<ul>{lis}</ul></div></div>'''
    L = M.get('languages', []); lang = lang_row = ''
    if L:
        # Language names stay in their own language, so translation tools must leave them alone
        items = ''.join(f'<li><a href="#" class="notranslate" translate="no" lang="{l["code"]}" data-lang="{l["code"]}"{" aria-current=true" if i == 0 else ""}>{html.escape(l["label"])}</a></li>' for i, l in enumerate(L))
        lang = f'''<div class="dd tbx-lang"><button type="button" class="notranslate" translate="no" aria-expanded="false" aria-controls="tbx-drop-lang" aria-label="Language: {html.escape(L[0]["label"])}">{GLOBE}<span class="tbx-lang-code">{L[0]["code"][:2].upper()}</span></button>
      <div class="drop" id="tbx-drop-lang"><p class="label">Language</p><ul>{items}</ul></div></div>'''
        opts = ''.join(f'<option value="{l["code"]}" lang="{l["code"]}">{html.escape(l["label"])}</option>' for l in L)
        lang_row = f'<li role="presentation" class="tbx-lang-row notranslate" translate="no"><label for="tbx-lang-sel">{GLOBE}<span>Language</span></label><select id="tbx-lang-sel">{opts}</select></li>'
        tabs += lang_row
    quick = ''.join(a(q['label'], cls='tbx-cta', inner=f'<span>{t(q["label"])}</span>', given=q.get('url')) for q in M.get('quick_links', []))
    b = M.get('badge'); badge = f'<a class="plus-link" href="{u(b["label"], b.get("url"))}"><span class="live">{t(b["label"])}</span></a>' if b else ''
    ml = M['mission_link']
    return f'''<header class="site">
  <div class="wrap wide bar">
    <a class="logo" href="{html.escape(M["home_url"])}" aria-label="Tampa Bay Regional Planning Council home"><img class="logo-word" src="{logo("logo_wide_url", "logo-stacked-wide-white.png", embed)}" alt="" width="600" height="206"><img class="logo-icon" src="{logo("logo_icon_url", "logo-icon-white.png", embed)}" alt="" width="44" height="44"></a>
    <div class="bar-left">
      <button class="explore" type="button" aria-expanded="false" aria-controls="mega"><span class="tbx-cap">Menu</span> <span class="plus" aria-hidden="true"></span></button>
      <form class="search" role="search" action="{html.escape(M["search_action"])}">
        <label class="visually-hidden" for="tbx-q">Search the site</label>
        <input id="tbx-q" name="{html.escape(M["search_param"])}" type="search" placeholder="Search">
        <button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>
      </form>
    </div>
    <nav class="top-links bar-right" aria-label="Quick links">
      {drops}
      {lang}
      {quick}
      {badge}
    </nav>
  </div>
  <nav class="mega" id="mega" aria-label="Menu">
    <div class="wrap wide">
      <ul class="sections" role="tablist" aria-label="Sections" aria-orientation="vertical">{tabs}</ul>
      <div class="panels">
        <div class="panel" id="tbx-p-home" role="tabpanel" aria-labelledby="tbx-t-home" data-active="true">
          <button type="button" class="back">All Sections</button>
          <div class="mission"><div><p class="label">Our Mission</p><p class="m-text">{html.escape(M["mission"])}</p>{a(ml["label"], cls="mev-all", inner=t(ml["label"]) + " " + ARROW, given=ml.get("url"))}</div><img class="m-logo" src="{logo("logo_color_url", "logo-stacked-color.png", embed)}" alt="" width="793" height="894"></div>
          <div class="home-row tbx-home-feed"></div>
        </div>
        {panels}
      </div>
    </div>
  </nav>
</header>'''

# Comes first, so the header's own rules that follow win. It neutralizes the form, link, list, heading, and image
# styles a WordPress theme or Elementor kit applies site-wide, so the header looks the same wherever it is pasted.
RESET_CSS = '''#tbx-header{font-weight:400;font-style:normal;letter-spacing:normal;text-transform:none;word-spacing:normal}
#tbx-header button,#tbx-header input,#tbx-header select{margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none;color:inherit;font:inherit;letter-spacing:inherit;text-transform:none;min-width:0;min-height:0;width:auto;height:auto;white-space:normal;outline-offset:0;transition:none;user-select:auto}
#tbx-header button{display:inline-block;text-align:center;cursor:pointer}
#tbx-header input[type=search]{-webkit-appearance:none;appearance:none}
#tbx-header a{font-weight:inherit;letter-spacing:inherit;text-transform:none;box-shadow:none;background:none}
#tbx-header ul,#tbx-header li{margin:0;padding:0;border:0;list-style:none;line-height:inherit;font-size:inherit;background:none}
#tbx-header h3,#tbx-header p{margin:0;padding:0;font:inherit;letter-spacing:inherit;text-transform:none;color:inherit}
#tbx-header label{display:inline;margin:0;font:inherit;letter-spacing:inherit;text-transform:none;vertical-align:baseline}
#tbx-header img{border-radius:0;box-shadow:none;border:0}
#tbx-header svg{max-width:none}
#tbx-header nav{margin:0}
'''
EXTRA_CSS = '''
/* Call-to-action link (menu.json cta_links): a sun-colored button at the end of its section's list and tab strip */
#tbx-header .p-links:has(>li.p-cta){display:flex;flex-direction:column}
#tbx-header .p-links li.p-cta{border:0!important;margin-top:1.1rem;order:1;align-self:flex-start}
#tbx-header .p-links li.p-cta>a{display:inline-flex!important;width:auto!important;gap:.6rem;align-items:center;padding:.6rem 1.15rem!important;border-radius:999px;background:var(--sun);color:#0E2229!important;font-weight:700!important;border:0!important}
#tbx-header .p-links li.p-cta>a:hover,#tbx-header .p-links li.p-cta>a:focus-visible{background:#fff;color:#0E2229!important}
#tbx-header .p-links li.p-cta>a svg{color:#0E2229!important}
/* when Updates stacks under the links, the button sits midway: same space above it as the gap below it */
@media (max-width:1300px){#tbx-header .panel-grid:has(li.p-cta){row-gap:1.75rem}#tbx-header .p-links li.p-cta{margin-top:1.75rem}}
@media (max-width:900px){#tbx-header .panel-grid:has(li.p-cta){row-gap:1.25rem}#tbx-header .p-links li.p-cta{margin-top:1.25rem}}
#tbx-header .p-links li.p-parent>a{font-weight:700!important}
#tbx-header .p-links li.p-parent>span{display:block;padding:.55rem 0 .2rem;font-weight:700;color:#fff;opacity:.85}
#tbx-header .p-links li.p-child>a{padding-left:1.25rem!important;font-size:.94em!important}
#tbx-header .p-links li.p-child>a::before{content:"";position:absolute;left:.35rem;top:50%;width:.45rem;height:1.5px;background:var(--sun);opacity:.8}
#tbx-header .p-links li.p-child>a{position:relative}
/* a new sub-heading after an indented group starts a little lower, so each group reads as its own */
#tbx-header .p-links li.p-child+li.p-parent{margin-top:1.4rem!important}
/* Standalone wrapper: base type and the transparent homepage variant */
#tbx-header{position:sticky;top:0;z-index:999;font-family:var(--sans);font-size:16px;line-height:1.5;color:#fff;-webkit-font-smoothing:antialiased;text-align:left}
#tbx-header *,#tbx-header *::before,#tbx-header *::after{box-sizing:border-box}
#tbx-header header.site{position:relative}
#tbx-header img{max-width:100%;height:auto;display:block}
#tbx-header button{text-transform:none;letter-spacing:normal;box-shadow:none}
#tbx-header a:focus-visible,#tbx-header button:focus-visible{outline:3px solid var(--sun);outline-offset:3px}
/* Contact button: the live site's orange-to-gold gradient */
#tbx-header .top-links>a.tbx-cta{background:linear-gradient(100deg,#E59641 0%,#E1B032 100%);color:#fff;text-decoration:none;font:700 .72rem/1 var(--sans)!important;text-transform:uppercase;letter-spacing:.08em;display:inline-flex;align-items:center;height:32px;padding:0 .8rem;border-radius:999px;margin-left:.6rem;box-sizing:border-box;transition:box-shadow .2s ease,filter .2s ease}
/* The label is trimmed to its capital letters so it centers the same in every browser; older browsers get a small nudge */
#tbx-header .top-links>a.tbx-cta>span{display:block;padding-top:1.5px}
@supports (text-box:trim-both cap alphabetic){#tbx-header .top-links>a.tbx-cta>span{text-box:trim-both cap alphabetic;padding-top:0}#tbx-header .tbx-lang-code,#tbx-header .explore .tbx-cap{display:block;text-box:trim-both cap alphabetic}}
/* Hover changes only the glow and brightness, never the size or spacing */
#tbx-header .top-links>a.tbx-cta:hover,#tbx-header .top-links>a.tbx-cta:focus-visible{background:linear-gradient(100deg,#E59641 0%,#E1B032 100%);color:#fff;text-decoration:none;box-shadow:inset 0 0 0 99px rgba(255,255,255,.12)}
/* Menu, Search, and Contact share one height at every screen size */
#tbx-header .explore,#tbx-header .search{min-height:32px;height:32px}#tbx-header .explore{padding:0 .9rem;font-size:.95rem}#tbx-header .search button{width:28px;height:28px}#tbx-header .search svg{width:16px;height:16px}#tbx-header .search input{font-size:.95rem}
@media (max-width:1120px){#tbx-header .search{width:32px}}
/* Small screens: the full logo stays, the two dropdowns go (they are in the Menu), Contact stays */
#tbx-header .logo img.logo-word{width:min(148px,38vw)!important;height:auto!important}
#tbx-header .logo .logo-word{display:block!important}#tbx-header .logo .logo-icon{display:none!important}
/* Phones: the full logo stays and scales down a little so Menu and Contact still fit beside it */
@media (max-width:450px){#tbx-header .logo img.logo-word{width:124px!important}}
@media (max-width:400px){#tbx-header .logo img.logo-word{width:116px!important}}
@media (max-width:640px){#tbx-header .top-links{display:flex!important;margin-left:auto}#tbx-header .bar{gap:.4rem}#tbx-header .top-links>a.tbx-cta{margin-left:0;padding:0 .75rem}}
@media (max-width:380px){#tbx-header .logo img.logo-word{width:100px!important}#tbx-header .explore{padding:0 .65rem}#tbx-header .top-links>a.tbx-cta{padding:0 .7rem}#tbx-header .bar-left{gap:.35rem!important}}
@media (max-width:340px){#tbx-header .logo img.logo-word{width:84px!important}#tbx-header .explore{padding:0 .5rem}#tbx-header .top-links>a.tbx-cta{padding:0 .55rem}#tbx-header .bar{gap:.3rem}}
@media (max-width:900px){#tbx-header .top-links .dd{display:none}}
/* Put the class tbx-gt-hidden on GTranslate's own switcher so it stays on the page (it does the translating) but out of sight */
.tbx-gt-hidden{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip-path:inset(50%)!important;margin:0!important;padding:0!important}
/* Meetings with no Updates above them need no divider */
#tbx-header .tbx-feed>.mev-wrap:first-child,#tbx-header .tbx-home-feed>.mev-wrap:first-child{border-top:0;margin-top:0;padding-top:0}
/* Section strip under the header */
#tbx-header .subnav{position:relative}#tbx-header .subnav[hidden]{display:none}
/* Posts without a featured image show the round mark on teal */
#tbx-header .p-feat img.tbx-ph{object-fit:contain;background:var(--teal);padding:10px;box-sizing:border-box}
/* Language: a globe button before Contact; on phones it becomes a row at the end of the Menu list */
#tbx-header .top-links .dd.tbx-lang{display:flex;margin-left:.5rem}
#tbx-header .top-links .tbx-lang>button{display:inline-flex;align-items:center;gap:.32rem;height:32px;padding:0 .65rem;border:2px solid rgba(255,255,255,.55);border-radius:999px;background:transparent;color:#fff;font:700 .68rem/1 var(--sans)!important;letter-spacing:.05em;text-decoration:none;cursor:pointer;box-sizing:border-box}
#tbx-header .top-links .tbx-lang>button:hover,#tbx-header .top-links .tbx-lang>button[aria-expanded="true"]{background:#fff;color:#084051;border-color:var(--sun);box-shadow:0 0 0 .75px var(--sun);text-decoration:none}
#tbx-header .tbx-globe,#tbx-header .top-links .tbx-lang>button svg.tbx-globe{width:12.5px!important;height:12.5px!important;flex:0 0 auto;margin:0;overflow:visible}
#tbx-header .tbx-lang-code{margin-right:-.05em}
/* Same visible gap on both sides of the language button as between the two dropdowns */
@media (min-width:901px){#tbx-header .top-links .tbx-lang+a.tbx-cta{margin-left:1.05rem}}
#tbx-header .tbx-lang .drop{min-width:210px;padding:1.25rem 1.5rem .5rem}
/* Dropdowns: the last link carries its own bottom padding, so the box needs less to match the top */
#tbx-header .top-links .dd:not(.tbx-lang)>.drop{padding-bottom:.7rem}
#tbx-header .tbx-lang .drop .label{margin:0 0 .5rem;font:700 .72rem/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--sun)}
#tbx-header .top-links .tbx-lang .drop li a{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding-top:.5rem;padding-bottom:.5rem}
#tbx-header .top-links .tbx-lang .drop li a[aria-current]{color:var(--sun);font-weight:700}
#tbx-header .tbx-lang .drop li a[aria-current]::after{content:"";width:6px;height:11px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg) translateY(-2px);flex:0 0 auto}
#tbx-header .sections li.tbx-lang-row{display:none}
@media (max-width:640px){#tbx-header .top-links .dd.tbx-lang{display:none}
#tbx-header .sections li.tbx-lang-row{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:1.4rem 0 0;border-bottom:0;color:#fff}
#tbx-header .tbx-lang-row label{display:inline-flex;align-items:center;gap:.5rem;font:600 .95rem/1 var(--sans);color:#fff}
#tbx-header .tbx-lang-row select{font:600 .85rem/1.5 var(--sans);color:#fff;background:transparent;border:2px solid rgba(255,255,255,.55);border-radius:999px;height:36px;padding:0 2.2rem 0 .95rem;max-width:60%;-webkit-appearance:none;appearance:none;background:transparent url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M1 4l5 5 5-5' fill='none' stroke='%23fff' stroke-width='2'/%3E%3C/svg%3E") no-repeat right .95rem center/11px 11px}
#tbx-header .tbx-lang-row select option{color:#084051;background:#fff}
#tbx-header .mega[data-drill="true"] .tbx-lang-row{display:none}}
/* Tablets: Menu and Search stay beside the logo. Phones: centered between the logo and Contact */
@media (max-width:900px){#tbx-header .bar-left{margin-left:.75rem}}
@media (max-width:640px){#tbx-header .bar-left{margin-left:auto!important}#tbx-header .top-links{margin-left:auto!important}}

/* Long section names stay on one line; the left column grows to fit */
@media (min-width:901px){#tbx-header .mega .wrap{grid-template-columns:max-content minmax(0,1fr);column-gap:2.75rem}#tbx-header .sections{padding-right:2.75rem}#tbx-header .sections li{width:max-content;min-width:100%}#tbx-header .sections button,#tbx-header .sections a{white-space:nowrap;width:auto;padding-right:0}}
@media (min-width:901px){#tbx-header .sections button,#tbx-header .sections a,#tbx-header .sections button:hover,#tbx-header .sections button:focus,#tbx-header .sections button[aria-selected="true"]{font-weight:700!important;letter-spacing:normal!important;border:0!important}}
#tbx-header.tbx-overlay{position:absolute;left:0;right:0;top:0}
/* Homepage: transparent over the hero. A solid layer fades in on hover, on keyboard focus, and while a menu is open */
#tbx-header.tbx-overlay{background:linear-gradient(rgba(8,40,52,.72),rgba(8,40,52,0))}
#tbx-header.tbx-overlay header.site{background:none}
#tbx-header.tbx-overlay header.site::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--teal);opacity:0;transition:opacity .3s ease;pointer-events:none}
#tbx-header.tbx-overlay.tbx-open header.site::before,#tbx-header.tbx-overlay:has(:focus-visible) header.site::before{opacity:1}
/* Hover only on devices with a mouse: on phones a tap counts as hover until the next tap, which kept the header solid after the Menu closed */
@media (hover:hover){#tbx-header.tbx-overlay:hover header.site::before{opacity:1}}
@media (prefers-reduced-motion:reduce){#tbx-header.tbx-overlay header.site::before{transition:none}}
/* Small screens: the search icon opens a full-screen search, since the field itself does not fit in the bar */
#tbx-header .tbx-search{position:fixed;inset:0;z-index:100000;display:flex;align-items:center;justify-content:center;padding:1.25rem;background:rgba(5,40,51,.94);opacity:0;transition:opacity .18s ease}
#tbx-header .tbx-search[hidden]{display:none}
#tbx-header .tbx-search.is-in{opacity:1}
#tbx-header .tbx-search form{display:flex;align-items:center;width:min(640px,100%);height:58px;padding:0 6px 0 1.4rem;border:2px solid #fff;border-radius:999px;background:transparent;margin:0}
#tbx-header .tbx-search form:focus-within{border-color:#E1B032}
#tbx-header .tbx-search input{flex:1;min-width:0;height:100%;background:transparent;border:0;color:#fff;font:700 1.15rem/1 var(--serif);outline:none;box-shadow:none}
#tbx-header .tbx-search input::placeholder{color:rgba(255,255,255,.75);opacity:1}
#tbx-header .tbx-search input::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
#tbx-header .tbx-search form button{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(100deg,#E59641 0%,#E1B032 100%)}
#tbx-header .tbx-search form button svg{width:19px;height:19px}
#tbx-header .tbx-search-x{position:absolute;top:1rem;right:1rem;width:44px;height:44px;border-radius:50%;border:2px solid rgba(255,255,255,.55);color:#fff;display:grid;place-items:center}
#tbx-header .tbx-search-x:hover{background:#fff;color:#084051;border-color:#E1B032}
#tbx-header .tbx-search-x svg{width:18px;height:18px}
#tbx-header .tbx-search button:focus-visible{outline:2px solid #E1B032;outline-offset:3px}
@media (prefers-reduced-motion:reduce){#tbx-header .tbx-search{transition:none}}
/* Search looks the same on hover as it does when selected, matching the Menu button */
#tbx-header .search:hover{background:#fff;border-color:var(--sun);box-shadow:0 0 0 .75px var(--sun)}
#tbx-header .search:hover input,#tbx-header .search:hover button{color:#084051}
#tbx-header .search:hover input::placeholder{color:#084051;opacity:1}
/* The word "Search" clears as soon as the field is clicked into */
#tbx-header .search input:focus::placeholder{color:transparent!important}
/* The section strip can be dragged sideways with a mouse */
#tbx-header .subnav.scroll-strip ul{cursor:grab;user-select:none;-webkit-user-select:none;scroll-behavior:auto}
#tbx-header .subnav.scroll-strip ul.dragging{cursor:grabbing}
#tbx-header .subnav.scroll-strip ul.dragging a{pointer-events:none}
/* Section names stay bold at every screen size */
#tbx-header .sections button,#tbx-header .sections a,#tbx-header .sections button[aria-selected="true"],#tbx-header .sections button:hover{font-weight:700!important}
/* More room between the pages in the section strip, so the names do not run together */
#tbx-header .subnav ul{gap:.5rem!important}
#tbx-header .subnav a{padding-left:.85rem!important;padding-right:.85rem!important}
@media (max-width:640px){#tbx-header .subnav ul{gap:.25rem!important}#tbx-header .subnav a{padding-left:.75rem!important;padding-right:.75rem!important}}
/* Section strip: shorter, and its arrows show on touch screens too (phones and tablets) */
#tbx-header .subnav a{padding-top:.42rem!important;padding-bottom:.38rem!important;border-bottom-width:3px}
@media (max-width:900px){#tbx-header .subnav a{padding-top:.55rem!important;padding-bottom:.5rem!important}}
#tbx-header .subnav .strip-arrow{display:grid;width:28px;height:28px;top:calc(50% - 1.5px)}
#tbx-header .subnav .strip-arrow svg{width:11px;height:11px}
#tbx-header .subnav .strip-arrow[hidden]{display:none}
@media (hover:none){#tbx-header .subnav .strip-arrow{display:grid}#tbx-header .subnav .strip-arrow[hidden]{display:none}#tbx-header .subnav .strip-arrow:hover{background:var(--teal);color:#fff;border-color:rgba(255,255,255,.35)}}
'''
JS = r'''(function(){
  var R=document.getElementById('tbx-header'); if(!R||R.dataset.ready) return; R.dataset.ready='1';
  var ex=R.querySelector('.explore'), mega=R.querySelector('.mega');
  var tabs=[].slice.call(mega.querySelectorAll('[role="tab"]'));
  var dds=[].slice.call(R.querySelectorAll('.dd')).map(function(d){return {b:d.querySelector('button'),p:d.querySelector('.drop')};});
  function mobile(){ return window.matchMedia('(max-width:900px)').matches; }
  function panel(t){ return document.getElementById(t.getAttribute('aria-controls')); }
  function mark(){ R.classList.toggle('tbx-open', mega.dataset.open==='true'||dds.some(function(d){return d.b.getAttribute('aria-expanded')==='true';})); }
  function select(tab,focus){ tabs.forEach(function(t){ var on=t===tab; t.setAttribute('aria-selected',String(on)); t.tabIndex=on?0:-1; panel(t).dataset.active=String(on); }); if(focus) tab.focus(); if(typeof fit==='function') fit(); }
  function setDrop(d,open){ d.b.setAttribute('aria-expanded',String(open)); d.p.dataset.open=String(open); mark(); }
  function setMega(open){ ex.setAttribute('aria-expanded',String(open)); mega.dataset.open=String(open); mega.dataset.drill='false'; if(open){ dds.forEach(function(d){setDrop(d,false);}); select(tabs[0]); tabs[0].focus(); load(); lockCol(); } mark(); }
  /* Holds the section list at one width while the menu is open, so the panel beside it never shifts when a different section is picked */
  function lockCol(){ var S=mega.querySelector('.sections'); if(!S) return; S.style.width=''; if(mega.dataset.open!=='true'||!window.matchMedia('(min-width:901px)').matches) return; var cs=getComputedStyle(S); S.style.boxSizing='content-box'; S.style.width=Math.ceil(S.getBoundingClientRect().width-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-parseFloat(cs.borderLeftWidth)-parseFloat(cs.borderRightWidth))+'px'; }
  addEventListener('resize',lockCol); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(lockCol);
  var timer;
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(){ select(t); if(mobile()){ mega.dataset.drill='true'; var b=panel(t).querySelector('.back'); if(b) b.focus(); } else if(t.dataset.href&&t.dataset.href!=='#'){ location.href=t.dataset.href; } });
    t.addEventListener('focus',function(){ if(!mobile()) select(t); });
    t.addEventListener('mouseenter',function(){ if(mobile()) return; clearTimeout(timer); timer=setTimeout(function(){select(t);},120); });
    t.addEventListener('mouseleave',function(){ clearTimeout(timer); });
    t.addEventListener('keydown',function(e){ var n=tabs.length, to=e.key==='ArrowDown'?tabs[(i+1)%n]:e.key==='ArrowUp'?tabs[(i-1+n)%n]:e.key==='Home'?tabs[0]:e.key==='End'?tabs[n-1]:null; if(to){ select(to,true); e.preventDefault(); } });
  });
  [].forEach.call(mega.querySelectorAll('.back'),function(b){ b.addEventListener('click',function(){ mega.dataset.drill='false'; var cur=tabs.filter(function(t){return t.getAttribute('aria-selected')==='true';})[0]; if(cur) cur.focus(); }); });
  ex.addEventListener('click',function(){ setMega(ex.getAttribute('aria-expanded')!=='true'); });
  dds.forEach(function(d){ d.b.addEventListener('click',function(){ var open=d.b.getAttribute('aria-expanded')==='true'; if(mega.dataset.open==='true') setMega(false); dds.forEach(function(x){setDrop(x,false);}); setDrop(d,!open); }); });
  /* Updates and Upcoming Meetings: read once from the site's own feeds when the menu is first used */
  var CFG=null, FEED=null, asked=false, STAT={}, DBG=/[?&]tbxdebug\b/.test(location.search);
  try{ CFG=JSON.parse(R.getAttribute('data-feeds')||'null'); }catch(e){ STAT.config='could not read settings: '+e.message; }
  var ARW='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var MON=['January','February','March','April','May','June','July','August','September','October','November','December'], DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  function el(tag,cls,text){ var e=document.createElement(tag); if(cls) e.className=cls; if(text!=null) e.textContent=text; return e; }
  function plain(h){ var x=document.createElement('textarea'); x.innerHTML=String(h||''); return x.value.replace(/<[^>]*>/g,''); }
  function safe(u){ return /^(https?:|\/|#|\.\.?\/|[\w-]+\.json)/i.test(u||'')?u:'#'; }
  function hit(text,words){ text=text.toLowerCase(); return words.some(function(w){ return text.indexOf(w.toLowerCase())>-1; }); }
  function more(pair){ var a=el('a','mev-all'); a.href=pair[1]; a.innerHTML=ARW; a.insertBefore(document.createTextNode(pair[0]+' '),a.firstChild); return a; }
  function tidy(posts,events,forceF){
    function arr(x){ return Array.isArray(x)?x:[]; }
    function each(list,fn){ var o=[]; arr(list).forEach(function(x){ try{ var v=fn(x); if(v) o.push(v); }catch(e){ STAT.item=String(e.message||e); } }); return o; }
    var P=each(posts,function(p){ var em=p._embedded||{}, fm=arr(em['wp:featuredmedia'])[0]||{}, sz=(fm.media_details||{}).sizes||{}, groups=arr(em['wp:term']).map(arr), terms=groups.reduce(function(a,g){ return a.concat(g); },[]), isF=function(x){ var s=CFG.feat.slug; return s.indexOf(String(x.slug||'').toLowerCase())>-1||s.indexOf(String(x.name||'').toLowerCase())>-1; }, tm=(groups[0]||[]).filter(function(x){ return !isF(x); })[0]||{}, d=new Date(p.date);
      if(!p.title||!plain(p.title.rendered)) return null;
      return {t:plain(p.title&&p.title.rendered), u:safe(p.link), i:safe((sz.medium||sz.medium_large||{}).source_url||fm.source_url||''), k:plain(tm.name||'Update'), m:isNaN(d)?'':MON[d.getMonth()]+' '+d.getDate()+', '+d.getFullYear(), s:isNaN(d)?0:d.getTime(), f:forceF||terms.some(isF), c:terms.map(function(x){return x.name;}).join(' ')}; });
    var E=each(events&&events.events,function(e){ var d=new Date(String(e.start_date).replace(' ','T')), h=d.getHours(), mi=d.getMinutes(), v=e.venue&&e.venue.venue?plain(e.venue.venue):'';
      var when=isNaN(d)?'':DAY[d.getDay()]+(e.all_day?'':', '+((h%12)||12)+':'+(mi<10?'0':'')+mi+(h<12?' a.m.':' p.m.'));
      return {t:plain(e.title), u:safe(e.url), d:isNaN(d)?null:[MON[d.getMonth()].slice(0,3),d.getDate()], w:when+(when&&v?' \u00b7 ':'')+v, c:arr(e.categories).map(function(x){return x.name;}).join(' ')}; }).filter(function(e){return e.d;});
    return {P:P,E:E};
  }
  function meet(E){ var wr=el('div','mev-wrap'); wr.appendChild(el('p','label','Upcoming Meetings')); var ml=el('ul','mev-list');
    E.slice(0,6).forEach(function(e){ var li=el('li','mev'), d=el('span','d'), dv=el('div'), a=el('a',null,e.t), bg='#185568'; CFG.colors.some(function(c){ if(hit(e.t+' '+e.c,[c[0]])){ bg=c[1]; return true; } });
      d.style.background=bg; d.style.color='#fff'; d.appendChild(el('span',null,e.d[0])); d.appendChild(el('b',null,e.d[1])); a.href=e.u; dv.appendChild(a); dv.appendChild(el('span',null,e.w)); li.appendChild(d); li.appendChild(dv); ml.appendChild(li); });
    wr.appendChild(ml); wr.appendChild(more(CFG.cal)); return wr; }
  function draw(){
    if(!FEED) return; var ph=(R.querySelector('.logo-icon')||{}).src||'';
    [].forEach.call(R.querySelectorAll('.tbx-feed'),function(box){
      var k=box.dataset.key, all=CFG.everything.indexOf(k)>-1, mt=CFG.match[k]||{p:[],e:[]};
      var P=CFG.meetingsOnly.indexOf(k)>-1?[]:FEED.P.filter(function(p){ return all||hit(p.t+' '+p.c,mt.p); });
      var E=CFG.postsOnly.indexOf(k)>-1?[]:FEED.E.filter(function(e){ return all||CFG.meetingsOnly.indexOf(k)>-1&&!mt.e.length||hit(e.t+' '+e.c,mt.e); });
      box.textContent='';
      if(P.length){ box.appendChild(el('p','label','Updates')); var ul=el('ul','p-feat');
        P.slice(0,6).forEach(function(p){ var li=el('li'), im=el('img'), dv=el('div'), h=el('h3'), a=el('a',null,p.t); im.alt=''; im.width=700; im.height=438; im.loading='lazy'; im.src=p.i||ph; if(!p.i) im.className='tbx-ph'; a.href=p.u; h.appendChild(a); dv.appendChild(el('span','kind',p.k)); dv.appendChild(h); dv.appendChild(el('span','meta',p.m)); li.appendChild(im); li.appendChild(dv); ul.appendChild(li); });
        box.appendChild(ul); box.appendChild(more(CFG.all)); }
      if(E.length) box.appendChild(meet(E));
    });
    /* Home: the newest updates and all upcoming meetings, side by side under the mission */
    var hb=R.querySelector('.tbx-home-feed');
    if(hb){ hb.textContent='';
      if(FEED.P.length){ var col=el('div'), ft2=el('div','feat'); col.appendChild(el('p','label','Updates'));
        FEED.P.filter(function(p){return p.f;}).concat(FEED.P.filter(function(p){return !p.f;})).slice(0,6).forEach(function(p){ var ar=el('article'), im=el('img'), h=el('h3'), a=el('a',null,p.t); im.alt=''; im.width=700; im.height=438; im.loading='lazy'; im.src=p.i||ph; if(!p.i) im.className='tbx-ph'; a.href=p.u; h.appendChild(a); ar.appendChild(im); ar.appendChild(el('span','kind',p.k)); ar.appendChild(h); ar.appendChild(el('span','meta',p.m)); ft2.appendChild(ar); });
        col.appendChild(ft2); col.appendChild(more(CFG.all)); hb.appendChild(col); }
      if(FEED.E.length) hb.appendChild(meet(FEED.E)); }
    if(DBG){ var X=function(q){ return [].filter.call(document.querySelectorAll(q),function(e){ return !R.contains(e); }).length; }; STAT.translate='doGTranslate '+(typeof window.doGTranslate)+', links '+X('a[data-gt-lang]')+', gt select '+X('select.gt_selector')+', google select '+X('select.goog-te-combo')+', wrapper '+X('.gtranslate_wrapper')+', cookies ['+(document.cookie.match(/googtrans=[^;]*/g)||[]).join(' ')+'], html '+document.documentElement.lang+' '+document.documentElement.className; var note=el('p',null,'Header check: '+Object.keys(STAT).map(function(k){ return k+' = '+STAT[k]; }).join('; ')); note.style.cssText='margin:1rem 0 0;padding:.6rem .8rem;background:#fff;color:#084051;font:500 .85rem/1.4 var(--sans);border-radius:6px'; (hb||R.querySelector('.tbx-feed')).appendChild(note); }
    fit();
  }
  function load(){
    if(asked) return; if(!CFG){ if(DBG){ FEED={P:[],E:[]}; draw(); } return; } asked=true;
    /* The last copy is shown at once, so the menu is never empty; a copy older than 10 minutes is then refreshed in the background */
    try{ var c=JSON.parse(localStorage.getItem('tbx-feed-v4')||'null'); if(!DBG&&c&&c.f&&Date.now()-c.at<6048e5){ FEED=c.f; draw(); if(Date.now()-c.at<6e5) return; } }catch(e){}
    function get(u,name){ return fetch(u,{credentials:'same-origin',headers:{Accept:'application/json'}}).then(function(r){ if(name) STAT[name]='HTTP '+r.status; return r.ok?r.json():null; }).then(function(j){ if(name&&j) STAT[name]+=', '+(Array.isArray(j)?j.length:arr0(j.events).length)+' items'; return j; }).catch(function(e){ if(name) STAT[name]=(STAT[name]||'')+' failed: '+(e.message||e); return null; }); }
    function arr0(x){ return Array.isArray(x)?x:[]; }
    function ids(u){ return u?get(u).then(function(a){ return (a||[]).map(function(x){return x.id;}); }):Promise.resolve([]); }
    /* Featured posts older than the newest batch are fetched by their tag or category so they still lead Home */
    var older=Promise.all([ids(CFG.feat.tags),ids(CFG.feat.cats)]).then(function(x){ var q=[]; if(x[0].length) q.push(get(CFG.feat.posts+'&tags='+x[0].join(','))); if(x[1].length) q.push(get(CFG.feat.posts+'&categories='+x[1].join(','))); return Promise.all(q); }).then(function(a){ return a.reduce(function(o,l){ return o.concat(l||[]); },[]); }).catch(function(){ return []; });
    Promise.all([get(CFG.posts,'posts'),get(CFG.events,'events'),older]).then(function(r){ if(!(r[0]&&r[1])&&FEED&&(FEED.P.length||FEED.E.length)){ asked=false; return; } FEED=tidy(r[0],r[1]); var seen={}; FEED.P.forEach(function(p){ seen[p.u+p.t]=p; });
      tidy(r[2],null,true).P.forEach(function(p){ var k=p.u+p.t; if(seen[k]) seen[k].f=true; else { seen[k]=p; FEED.P.push(p); } });
      FEED.P.sort(function(a,b){ return b.s-a.s; });
      STAT.shown=FEED.P.length+' posts, '+FEED.E.length+' events';
      if(r[0]&&r[1]){ try{ localStorage.setItem('tbx-feed-v4',JSON.stringify({at:Date.now(),f:FEED})); }catch(e){} } else asked=false;
      draw(); }).catch(function(e){ STAT.error=String(e&&e.message||e); asked=false; FEED=FEED||{P:[],E:[]}; draw(); });
  }
  /* Show as many updates and meetings as fit beside the section list, at least one of each */
  function fit(){
    var p=mega.querySelector('.panel[data-active="true"]'); if(!p) return;
    var F=[].slice.call(p.querySelectorAll('.p-feat>li, .feat>article')), Mv=[].slice.call(p.querySelectorAll('.mev-list>.mev'));
    F.concat(Mv).forEach(function(e){ e.classList.remove('fit-hide'); });
    if(mega.dataset.open!=='true'||!(F.length+Mv.length)) return;
    function cap(L,n){ L.slice(n).forEach(function(e){ e.classList.add('fit-hide'); }); }
    var links=p.querySelector('.p-links'), grid=p.querySelector('.panel-grid'), box=p.querySelector('.tbx-feed,.tbx-home-feed');
    var fc=F[0]&&F[0].parentElement.parentElement, mc=Mv[0]&&Mv[0].closest('.mev-wrap');
    if(mobile()||(links&&grid.lastElementChild.getBoundingClientRect().top>=links.getBoundingClientRect().bottom)){ cap(F,2); cap(Mv,2); return; }
    var rows=mega.querySelectorAll('.sections>li:not(.tbx-lang-row)'), budget=Math.max(rows[rows.length-1].getBoundingClientRect().bottom,links?links.getBoundingClientRect().bottom:0)+1;
    var side=fc&&mc&&Math.abs(fc.getBoundingClientRect().left-mc.getBoundingClientRect().left)>8;
    var f=F.length, m=Mv.length, guard=40;
    function bot(){ return [].reduce.call(box.children,function(b,c){ return Math.max(b,c.getBoundingClientRect().bottom); },0); }
    while(guard--&&bot()>budget&&(f>1||m>1)){ var pickF;
      if(side){ var fo=fc.getBoundingClientRect().bottom>budget&&f>1, mo=mc.getBoundingClientRect().bottom>budget&&m>1; if(!fo&&!mo) break; pickF=fo&&(!mo||f>=m); }
      else pickF=f>1&&(m<=1||f>=m);
      if(pickF) F[--f].classList.add('fit-hide'); else Mv[--m].classList.add('fit-hide'); }
    [[F,f],[Mv,m]].forEach(function(x){ var L=x[0], i=x[1]; while(i<L.length){ L[i].classList.remove('fit-hide'); if(bot()>budget){ L[i].classList.add('fit-hide'); break; } i++; } });
  }
  var ft; window.addEventListener('resize',function(){ clearTimeout(ft); ft=setTimeout(fit,100); });
  /* Pictures for the first panel are fetched the moment someone reaches for the Menu button, so they are there when it opens */
  var warmed=false; function warm(){ load(); if(warmed||!FEED) return; warmed=true; var seen={}; FEED.P.slice(0,8).forEach(function(p){ if(p.i&&!seen[p.i]){ seen[p.i]=1; new Image().src=p.i; } }); }
  ex.addEventListener('pointerenter',warm); ex.addEventListener('focus',warm); ex.addEventListener('touchstart',warm,{passive:true});
  /* The feeds are read shortly after the page loads, not when the menu is first opened */
  (function(){ if(R.hasAttribute('data-preview')&&!CFG) return; var go=function(){ if(navigator.connection&&navigator.connection.saveData) return; (window.requestIdleCallback||function(f){ setTimeout(f,300); })(load,{timeout:2000}); };
    if(document.readyState==='complete') go(); else addEventListener('load',go); })();
  /* Section strip: the light bar under the header lists the current section's pages and marks the one you are on */
  (function(){
    var sn=R.querySelector('.subnav'); if(!sn||R.classList.contains('tbx-overlay')) return; var ul=sn.querySelector('ul');
    function norm(u){ try{ var x=new URL(u,location.href); if(x.origin!==location.origin) return null; return (x.pathname.replace(/\/+$/,'')||'/').toLowerCase(); }catch(e){ return null; } }
    var pv=R.hasAttribute('data-preview'), here=pv?((new URLSearchParams(location.search).get('page')||'/events/').replace(/\/+$/,'')||'/').toLowerCase():norm(location.href);
    function nn(h){ if(!h||h.charAt(0)==='#') return null; /* a section with no landing page has href "#": it is not the current page */ if(!pv) return norm(h); return /^(https?:)?\/\//.test(h)||h==='#'?null:(h.replace(/\/+$/,'')||'/').toLowerCase(); }
    var best=null;
    tabs.forEach(function(t){ var p=panel(t), as=[].slice.call(p.querySelectorAll('.p-links a')); if(!as.length) return;
      var cand=as.map(function(a){ return {a:a,p:nn(a.getAttribute('href'))}; }); cand.push({a:null,p:nn(t.dataset.href||'#')}); var th=nn(t.dataset.href||'#'), home=th&&th!=='/'&&here.indexOf(th+'/')===0?.5:0; /* a page listed in two sections goes with the one whose address it sits under */
      cand.forEach(function(c){ if(!c.p||c.p==='/') return; var exact=c.p===here, pre=here.indexOf(c.p+'/')===0; if(!exact&&!pre) return;
        /* a link with ?query (e.g. /document-library/?type=meetings) is current only when the page has those values too, and then beats the plain link */
        var qs=c.a?(c.a.getAttribute('href').split('?')[1]||'').split('#')[0]:'', qb=0;
        if(qs){ if(pv) return; var have=new URLSearchParams(location.search), ok=true; new URLSearchParams(qs).forEach(function(v,k){ if(have.get(k)!==v) ok=false; }); if(!ok) return; qb=1e3; }
        var away=c.a&&c.a.parentElement.classList.contains('p-cta')&&!c.a.parentElement.hasAttribute('data-home'); var score=(exact?1e6:0)+qb+c.p.length+(c.a&&!away?1:0)-(away?1:0)+home; if(!best||score>best.score) best={score:score,as:as,cur:c.a}; }); });
    if(!best) return;
    best.as.forEach(function(a){ var pc=a.parentElement.classList.contains('p-cta'); if(pc&&a===best.cur) return; /* no Request Assistance tab on the request page itself */ var li=el('li',pc?'cta':null), x=el('a',null,pc&&a.parentElement.dataset.short||a.textContent.trim()); if(pc) x.setAttribute('aria-label',a.textContent.trim()); x.href=a.getAttribute('href'); if(a.target){ x.target=a.target; x.rel='noopener'; } if(a===best.cur) x.setAttribute('aria-current','page'); li.appendChild(x); ul.appendChild(li); });
    sn.hidden=false; sn.classList.add('scroll-strip');
    function mk(dir,label){ var b=el('button','strip-arrow '+dir); b.type='button'; b.setAttribute('aria-label',label); b.tabIndex=-1;
      b.innerHTML='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="'+(dir==='prev'?'M8.25 1.5L3.75 6l4.5 4.5':'M3.75 1.5L8.25 6l-4.5 4.5')+'" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
      b.addEventListener('click',function(){ ul.scrollBy({left:(dir==='prev'?-1:1)*ul.clientWidth*.7,behavior:'smooth'}); }); sn.appendChild(b); return b; }
    var prev=mk('prev','Scroll left'), next=mk('next','Scroll right');
    function upd(){ var max=ul.scrollWidth-ul.clientWidth; prev.hidden=ul.scrollLeft<=2; next.hidden=max<=2||ul.scrollLeft>=max-2;
      var L=prev.hidden?'#000 0,#000 0':'transparent 0,transparent 48px,#000 104px', Rt=next.hidden?'#000 100%':'#000 calc(100% - 104px),transparent calc(100% - 48px),transparent 100%', m='linear-gradient(90deg,'+L+','+Rt+')'; ul.style.webkitMaskImage=m; ul.style.maskImage=m; }
    var c=ul.querySelector('[aria-current]'); if(c&&ul.scrollWidth>ul.clientWidth){ var l=c.parentElement; if(l.offsetLeft+l.offsetWidth>ul.clientWidth-24) ul.scrollLeft=l.offsetLeft-(ul.clientWidth-l.offsetWidth)/2; }
    ul.addEventListener('scroll',upd,{passive:true}); window.addEventListener('resize',upd); upd(); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(upd);
    /* Mouse: press and drag the strip sideways, as a finger does on a phone. A drag does not count as a click on a link. */
    var dx=null, moved=false;
    ul.addEventListener('mousedown',function(e){ if(e.button||ul.scrollWidth<=ul.clientWidth) return; dx={x:e.clientX,l:ul.scrollLeft}; moved=false; e.preventDefault(); });
    window.addEventListener('mousemove',function(e){ if(!dx) return; var d=e.clientX-dx.x; if(!moved&&Math.abs(d)<5) return; moved=true; ul.classList.add('dragging'); ul.scrollLeft=dx.l-d; });
    window.addEventListener('mouseup',function(){ if(!dx) return; dx=null; setTimeout(function(){ ul.classList.remove('dragging'); },0); });
    ul.addEventListener('click',function(e){ if(moved){ e.preventDefault(); e.stopPropagation(); moved=false; } },true);
    ul.addEventListener('dragstart',function(e){ e.preventDefault(); });
    /* Re-check once the rest of the page has settled, and whenever the strip changes size, so the arrows never go missing */
    window.addEventListener('load',upd); [300,1200,3000].forEach(function(t){ setTimeout(upd,t); }); if(window.ResizeObserver) new ResizeObserver(upd).observe(ul);
  })();
  /* Language: hands the choice to GTranslate when it is on the page; the standalone preview only updates the label */
  var lb=R.querySelector('.tbx-lang>button'), ls=R.querySelector('#tbx-lang-sel'), lo=[].slice.call(R.querySelectorAll('.tbx-lang [data-lang]'));
  function showLang(c){ lo.forEach(function(a){ if(a.dataset.lang===c){ a.setAttribute('aria-current','true'); if(lb){ lb.setAttribute('aria-label','Language: '+a.textContent); lb.querySelector('.tbx-lang-code').textContent=c.slice(0,2).toUpperCase(); } } else a.removeAttribute('aria-current'); }); if(ls) ls.value=c; }
  /* Tries each way GTranslate can be driven, newest plugin versions first, then falls back to Google's own cookie */
  /* One language cookie only: older copies left at other addresses made the site load in the wrong language, so every copy is cleared before the chosen one is written */
  function gtAll(){ return (document.cookie.match(/(?:^|; )googtrans=[^;]*/g)||[]).map(function(x){ return decodeURIComponent(x.replace(/^.*?googtrans=/,'')); }); }
  function gtWrite(c){ var parts=location.hostname.split('.'), gone=';expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/', i, d;
    document.cookie='googtrans='+gone;
    for(i=0;i<parts.length-1;i++){ d=parts.slice(i).join('.'); document.cookie='googtrans='+gone+';domain='+d; document.cookie='googtrans='+gone+';domain=.'+d; }
    if(c&&c!=='en') document.cookie='googtrans=/en/'+c+';path=/'; }
  function outside(sel){ return [].filter.call(document.querySelectorAll(sel),function(e){ return !R.contains(e); })[0]; }
  function gtState(){ var h=document.documentElement; return { on:/\btranslated-(ltr|rtl)\b/.test(h.className), lang:h.lang }; }
  /* Fast path: switch in place through GTranslate with no page reload. The result is checked, and the page reloads only when the in-place switch did not take. */
  var langTimer=null, langBusy=false;
  var lastC='', lastAt=0;
  function setLang(c){ if(langBusy||(c===lastC&&Date.now()-lastAt<1500)) return; lastC=c; lastAt=Date.now(); showLang(c); if(R.hasAttribute('data-preview')) return;
    var q, done=false, before=gtState(), had=gtAll().length>0;
    try{ localStorage.setItem('tbx-lang',c); }catch(e){}
    if(c==='en'&&!before.on&&!had){ gtWrite(c); return; }
    try{
      if((q=outside('select.goog-te-combo'))&&q.options.length>1){ q.value=c; q.dispatchEvent(new Event('change',{bubbles:true})); q.dispatchEvent(new Event('change',{bubbles:true})); done=true; }
      else if((q=outside('a[data-gt-lang="'+c+'"]'))){ q.click(); done=true; }
      else if(typeof window.doGTranslate==='function'){ window.doGTranslate('en|'+c); done=true; }
      else if((q=outside('select.gt_selector'))){ q.value='en|'+c; q.dispatchEvent(new Event('change',{bubbles:true})); done=true; }
    }catch(e){ done=false; }
    if(!done){ langBusy=true; gtWrite(c); location.reload(); return; }
    clearTimeout(langTimer); var tries=0;
    langTimer=setTimeout(function check(){ var now=gtState(), ok=c==='en'?!now.on:(now.on&&(!before.on||now.lang!==before.lang));
      if(ok){ gtWrite(c); return; }
      if(++tries<6){ langTimer=setTimeout(check,400); return; }
      langBusy=true; gtWrite(c); location.reload(); },500); }
  R.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('.tbx-lang [data-lang]'); if(!a) return; e.preventDefault(); setLang(a.dataset.lang); dds.forEach(function(d){setDrop(d,false);}); if(lb) lb.focus(); });
  function fromSel(e){ var t=e.target; if(t&&t.id==='tbx-lang-sel'&&t.value) setLang(t.value); }
  R.addEventListener('change',fromSel); R.addEventListener('input',fromSel);
  /* On every page: put the remembered choice back before the translator reads it */
  (function(){ if(R.hasAttribute('data-preview')) return; var saved=null, all=gtAll(), m;
    try{ saved=localStorage.getItem('tbx-lang'); }catch(e){}
    if(saved){ var want=saved==='en'?[]:['/en/'+saved]; if(all.join('|')!==want.join('|')) gtWrite(saved); showLang(saved); }
    if((saved&&saved!=='en')||(!saved&&all.length)) ['https://translate.googleapis.com','https://translate.google.com','https://www.gstatic.com','https://translate-pa.googleapis.com'].forEach(function(h){ var l=document.createElement('link'); l.rel='preconnect'; l.href=h; l.crossOrigin=''; document.head.appendChild(l); });
    else if(all.length&&(m=all[0].match(/^\/[^\/]*\/(.+)$/))) showLang(m[1]); })();
  /* Search: where the field is hidden (smaller screens) the icon opens a full-screen search instead of sending an empty search */
  (function(){ var sf=R.querySelector('form.search'), pop=R.querySelector('.tbx-search'); if(!sf||!pop) return;
    var si=sf.querySelector('input'), sb=sf.querySelector('button'), pi=pop.querySelector('input'), px=pop.querySelector('.tbx-search-x'), ps=pop.querySelector('form button');
    function shut(){ if(pop.hidden) return; pop.classList.remove('is-in'); pop.hidden=true; document.documentElement.style.overflow=''; sb.setAttribute('aria-label','Search'); sb.focus(); }
    function open(){ if(mega.dataset.open==='true') setMega(false); pop.hidden=false; document.documentElement.style.overflow='hidden'; pop.offsetWidth; pop.classList.add('is-in'); pi.value=''; pi.focus(); }
    sf.addEventListener('submit',function(e){ if(si.offsetParent===null){ e.preventDefault(); open(); } else if(!si.value.trim()){ e.preventDefault(); si.focus(); } });
    pop.querySelector('form').addEventListener('submit',function(e){ if(!pi.value.trim()){ e.preventDefault(); pi.focus(); } });
    px.addEventListener('click',shut);
    pop.addEventListener('click',function(e){ if(e.target===pop) shut(); });
    pop.addEventListener('keydown',function(e){ if(e.key==='Escape'){ e.stopPropagation(); shut(); return; } if(e.key!=='Tab') return; var f=[px,pi,ps], n=f.indexOf(document.activeElement); e.preventDefault(); f[(n+(e.shiftKey?-1:1)+3)%3].focus(); });
  })();
  document.addEventListener('keydown',function(e){ if(e.key!=='Escape') return; if(mega.dataset.open==='true'){ setMega(false); ex.focus(); } dds.forEach(function(d){ if(d.b.getAttribute('aria-expanded')==='true'){ setDrop(d,false); d.b.focus(); } }); });
  document.addEventListener('click',function(e){ if(R.contains(e.target)) return; if(mega.dataset.open==='true') setMega(false); dds.forEach(function(d){setDrop(d,false);}); });
})();'''
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

def block(css, overlay, embed):
    cls = ' class="tbx-overlay"' if overlay else ''
    return f'<!-- TBRPC header {"(homepage, transparent)" if overlay else "(all other pages)"}: generated by wordpress/build_header.py, do not edit by hand -->\n{FONTS}\n<style>\n{RESET_CSS}{css}{EXTRA_CSS}</style>\n<div id="tbx-header"{cls}{"" if embed else " data-preview"} data-feeds="{html.escape(json.dumps(feed_config(embed), ensure_ascii=False))}">\n{header(embed)}\n<nav class="subnav" aria-label="Section" hidden><ul></ul></nav><div class="tbx-search" role="dialog" aria-modal="true" aria-label="Search the site" hidden><button type="button" class="tbx-search-x" aria-label="Close search"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button><form role="search" action="{html.escape(M["search_action"])}"><label class="visually-hidden" for="tbx-q2">Search the site</label><input id="tbx-q2" name="{html.escape(M["search_param"])}" type="search" placeholder="Search" autocomplete="off"><button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></form></div>\n</div>\n<script>\n{JS}\n</script>\n'

def main():
    os.makedirs(os.path.join(HERE, 'dist'), exist_ok=True)
    tmp = os.path.join(HERE, 'dist', '_header.html'); cssf = os.path.join(HERE, 'dist', '_header.css')
    open(tmp, 'w', encoding='utf-8').write(header(False).replace('<div class="tbx-feed" data-key="about"></div>', SAMPLE, 1).replace('<div class="home-row tbx-home-feed"></div>', SAMPLE_HOME, 1).replace('</header>', SAMPLE_STRIP + '</header>'))
    subprocess.run(['node', os.path.join(HERE, 'purge.js'), 'http://localhost:8765/governance.html', tmp, cssf], check=True)
    css = open(cssf, encoding='utf-8').read(); os.remove(tmp); os.remove(cssf)
    for name, ov in (('header-global.html', False), ('header-home.html', True)):
        open(os.path.join(HERE, 'dist', name), 'w', encoding='utf-8').write(block(css, ov, True))
    pv = os.path.join(CONCEPT, 'wp-header'); os.makedirs(pv, exist_ok=True)
    sp, se = samples()
    json.dump(sp, open(os.path.join(pv, 'sample-posts.json'), 'w', encoding='utf-8'), ensure_ascii=False); json.dump(se, open(os.path.join(pv, 'sample-events.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    shell = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>{title}</title><style>body{{margin:0;font-family:system-ui,sans-serif;color:#15262C}}.note{{max-width:760px;margin:3rem auto;padding:0 1.5rem;line-height:1.6}}.hero{{height:78vh;min-height:480px;background:url(../img/plant-park.jpg) center/cover;display:flex;align-items:flex-end}}.hero h1{{color:#fff;font:700 clamp(2rem,5vw,3.5rem)/1.1 Merriweather,serif;margin:0 0 3rem 6vw;max-width:14em;text-shadow:0 2px 20px rgba(0,0,0,.5)}}</style></head><body>{body}</body></html>'
    note = '<div class="note"><h2>Header preview for the live site</h2><p>This is the new header on its own, using only the pages in the live Primary Menu. The light blue strip shows the pages of whichever section you are in; this preview pretends you are on the Events Calendar (try <a href="?page=/about/council-leadership/">a page in About</a> or <a href="?page=/phoenix/">one in Emergency Management</a>). The Updates and Upcoming Meetings in the menu are samples here; on the live site they come from its own posts and events. On smaller screens the search icon opens a full-screen search. <a href="{other}">{other_label}</a></p>{missing}</div>'
    miss = '<p><b>Still need a live address:</b> ' + ', '.join(t(m) for m in MISSING) + '</p>' if MISSING else '<p>Every link has an address.</p>'
    open(os.path.join(pv, 'index.html'), 'w', encoding='utf-8').write(shell.format(title='Header Preview: All Pages', body=block(css, False, False) + note.format(other='home.html', other_label='See the homepage version.', missing=miss)))
    open(os.path.join(pv, 'home.html'), 'w', encoding='utf-8').write(shell.format(title='Header Preview: Homepage', body='<div style="position:relative">' + block(css, True, False) + '<div class="hero"><h1>Homepage Hero Image</h1></div></div>' + note.format(other='index.html', other_label='See the version for all other pages.', missing=miss)))
    print('built; links still needing an address:', len(MISSING))
if __name__ == '__main__': main()
