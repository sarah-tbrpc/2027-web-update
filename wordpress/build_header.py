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

def header(embed):
    S = M['sections']; by = {s['key']: s for s in S}
    tabs = f'<li role="presentation"><button type="button" role="tab" id="tbx-t-home" aria-controls="tbx-p-home" aria-selected="true" tabindex="0" data-href="{html.escape(M["home_url"])}">Home</button></li>'
    panels = ''
    for s in S:
        k = s['key']; su = '#' if s.get('no_page') else u(s['label'], s.get('url'))
        tabs += f'<li role="presentation"{" class=grp" if s.get("group") else ""}><button type="button" role="tab" id="tbx-t-{k}" aria-controls="tbx-p-{k}" aria-selected="false" tabindex="-1" data-href="{su}">{t(s["label"])}</button></li>'
        lis = ''.join(f'<li>{a(l, inner=t(l) + ARROW)}</li>' for l in s['links'])
        panels += f'''<div class="panel" id="tbx-p-{k}" role="tabpanel" aria-labelledby="tbx-t-{k}" data-active="false">
          <button type="button" class="back">All Sections</button>
          <div class="panel-grid"><div>{title(s, su, "p-title")}<ul class="p-links">{lis}</ul></div><div></div></div>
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
        </div>
        {panels}
      </div>
    </div>
  </nav>
</header>'''

EXTRA_CSS = '''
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
/* Phones: Contact stays in the bar, so the logo drops to the round mark to make room */
@media (max-width:450px){#tbx-header .logo img.logo-word{width:124px!important}}
@media (max-width:400px){#tbx-header .logo .logo-word{display:none!important}#tbx-header .logo .logo-icon{display:block!important;width:44px;height:44px}}
@media (max-width:640px){#tbx-header .top-links{display:flex!important;margin-left:auto}#tbx-header .bar{gap:.4rem}#tbx-header .top-links>a.tbx-cta{margin-left:0;padding:0 .75rem}}
@media (max-width:350px){#tbx-header .logo .logo-icon{width:38px;height:38px}#tbx-header .explore{padding:0 .65rem}#tbx-header .top-links>a.tbx-cta{padding:0 .7rem}#tbx-header .bar-left{gap:.35rem!important}}
@media (max-width:900px){#tbx-header .top-links .dd{display:none}}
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
#tbx-header .tbx-lang-row select{font:600 .95rem/1 var(--sans);color:#fff;background:transparent;border:2px solid rgba(255,255,255,.55);border-radius:999px;height:36px;padding:0 2.2rem 0 .95rem;max-width:60%;-webkit-appearance:none;appearance:none;background:transparent url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M1 4l5 5 5-5' fill='none' stroke='%23fff' stroke-width='2'/%3E%3C/svg%3E") no-repeat right .95rem center/11px 11px}
#tbx-header .tbx-lang-row select option{color:#084051;background:#fff}
#tbx-header .mega[data-drill="true"] .tbx-lang-row{display:none}}
/* Tablets: Menu and Search stay beside the logo. Phones: centered between the logo and Contact */
@media (max-width:900px){#tbx-header .bar-left{margin-left:.75rem}}
@media (max-width:640px){#tbx-header .bar-left{margin-left:auto!important}#tbx-header .top-links{margin-left:auto!important}}

/* Long section names stay on one line; the left column grows to fit */
@media (min-width:901px){#tbx-header .mega .wrap{grid-template-columns:max-content minmax(0,1fr)}#tbx-header .sections{padding-right:1.75rem}#tbx-header .sections li{width:max-content;min-width:100%}#tbx-header .sections button,#tbx-header .sections a{white-space:nowrap;width:auto;padding-right:0}}
#tbx-header.tbx-overlay{position:absolute;left:0;right:0;top:0}
/* Homepage: transparent over the hero. A solid layer fades in on hover, on keyboard focus, and while a menu is open */
#tbx-header.tbx-overlay{background:linear-gradient(rgba(8,40,52,.72),rgba(8,40,52,0))}
#tbx-header.tbx-overlay header.site{background:none}
#tbx-header.tbx-overlay header.site::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--teal);opacity:0;transition:opacity .3s ease;pointer-events:none}
#tbx-header.tbx-overlay:hover header.site::before,#tbx-header.tbx-overlay:focus-within header.site::before,#tbx-header.tbx-overlay.tbx-open header.site::before{opacity:1}
@media (prefers-reduced-motion:reduce){#tbx-header.tbx-overlay header.site::before{transition:none}}
'''
JS = r'''(function(){
  var R=document.getElementById('tbx-header'); if(!R||R.dataset.ready) return; R.dataset.ready='1';
  var ex=R.querySelector('.explore'), mega=R.querySelector('.mega');
  var tabs=[].slice.call(mega.querySelectorAll('[role="tab"]'));
  var dds=[].slice.call(R.querySelectorAll('.dd')).map(function(d){return {b:d.querySelector('button'),p:d.querySelector('.drop')};});
  function mobile(){ return window.matchMedia('(max-width:900px)').matches; }
  function panel(t){ return document.getElementById(t.getAttribute('aria-controls')); }
  function mark(){ R.classList.toggle('tbx-open', mega.dataset.open==='true'||dds.some(function(d){return d.b.getAttribute('aria-expanded')==='true';})); }
  function select(tab,focus){ tabs.forEach(function(t){ var on=t===tab; t.setAttribute('aria-selected',String(on)); t.tabIndex=on?0:-1; panel(t).dataset.active=String(on); }); if(focus) tab.focus(); }
  function setDrop(d,open){ d.b.setAttribute('aria-expanded',String(open)); d.p.dataset.open=String(open); mark(); }
  function setMega(open){ ex.setAttribute('aria-expanded',String(open)); mega.dataset.open=String(open); mega.dataset.drill='false'; if(open){ dds.forEach(function(d){setDrop(d,false);}); select(tabs[0]); tabs[0].focus(); } mark(); }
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
  /* Language: hands the choice to GTranslate when it is on the page; the standalone preview only updates the label */
  var lb=R.querySelector('.tbx-lang>button'), ls=R.querySelector('#tbx-lang-sel'), lo=[].slice.call(R.querySelectorAll('.tbx-lang [data-lang]'));
  function showLang(c){ lo.forEach(function(a){ if(a.dataset.lang===c){ a.setAttribute('aria-current','true'); if(lb){ lb.setAttribute('aria-label','Language: '+a.textContent); lb.querySelector('.tbx-lang-code').textContent=c.slice(0,2).toUpperCase(); } } else a.removeAttribute('aria-current'); }); if(ls) ls.value=c; }
  function setLang(c){ showLang(c); if(typeof window.doGTranslate==='function') window.doGTranslate('en|'+c); }
  lo.forEach(function(a){ a.addEventListener('click',function(e){ e.preventDefault(); setLang(a.dataset.lang); dds.forEach(function(d){setDrop(d,false);}); if(lb) lb.focus(); }); });
  if(ls) ls.addEventListener('change',function(){ setLang(ls.value); });
  var gm=document.cookie.match(/(?:^|; )googtrans=\/[^\/]*\/([^;]+)/); if(gm) showLang(decodeURIComponent(gm[1]));
  document.addEventListener('keydown',function(e){ if(e.key!=='Escape') return; if(mega.dataset.open==='true'){ setMega(false); ex.focus(); } dds.forEach(function(d){ if(d.b.getAttribute('aria-expanded')==='true'){ setDrop(d,false); d.b.focus(); } }); });
  document.addEventListener('click',function(e){ if(R.contains(e.target)) return; if(mega.dataset.open==='true') setMega(false); dds.forEach(function(d){setDrop(d,false);}); });
})();'''
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

def block(css, overlay, embed):
    cls = ' class="tbx-overlay"' if overlay else ''
    return f'<!-- TBRPC header {"(homepage, transparent)" if overlay else "(all other pages)"}: generated by wordpress/build_header.py, do not edit by hand -->\n{FONTS}\n<style>\n{css}{EXTRA_CSS}</style>\n<div id="tbx-header"{cls}>\n{header(embed)}\n</div>\n<script>\n{JS}\n</script>\n'

def main():
    os.makedirs(os.path.join(HERE, 'dist'), exist_ok=True)
    tmp = os.path.join(HERE, 'dist', '_header.html'); cssf = os.path.join(HERE, 'dist', '_header.css')
    open(tmp, 'w', encoding='utf-8').write(header(False))
    subprocess.run(['node', os.path.join(HERE, 'purge.js'), 'http://localhost:8765/governance.html', tmp, cssf], check=True)
    css = open(cssf, encoding='utf-8').read(); os.remove(tmp); os.remove(cssf)
    for name, ov in (('header-global.html', False), ('header-home.html', True)):
        open(os.path.join(HERE, 'dist', name), 'w', encoding='utf-8').write(block(css, ov, True))
    pv = os.path.join(CONCEPT, 'wp-header'); os.makedirs(pv, exist_ok=True)
    shell = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>{title}</title><style>body{{margin:0;font-family:system-ui,sans-serif;color:#15262C}}.note{{max-width:760px;margin:3rem auto;padding:0 1.5rem;line-height:1.6}}.hero{{height:78vh;min-height:480px;background:url(../img/plant-park.jpg) center/cover;display:flex;align-items:flex-end}}.hero h1{{color:#fff;font:700 clamp(2rem,5vw,3.5rem)/1.1 Merriweather,serif;margin:0 0 3rem 6vw;max-width:14em;text-shadow:0 2px 20px rgba(0,0,0,.5)}}</style></head><body>{body}</body></html>'
    note = '<div class="note"><h2>Header preview for the live site</h2><p>This is the new header on its own, using only the pages in the live Primary Menu. Links marked in the list below still need their live addresses. <a href="{other}">{other_label}</a></p>{missing}</div>'
    miss = '<p><b>Still need a live address:</b> ' + ', '.join(t(m) for m in MISSING) + '</p>' if MISSING else '<p>Every link has an address.</p>'
    open(os.path.join(pv, 'index.html'), 'w', encoding='utf-8').write(shell.format(title='Header Preview: All Pages', body=block(css, False, False) + note.format(other='home.html', other_label='See the homepage version.', missing=miss)))
    open(os.path.join(pv, 'home.html'), 'w', encoding='utf-8').write(shell.format(title='Header Preview: Homepage', body='<div style="position:relative">' + block(css, True, False) + '<div class="hero"><h1>Homepage Hero Image</h1></div></div>' + note.format(other='index.html', other_label='See the version for all other pages.', missing=miss)))
    print('built; links still needing an address:', len(MISSING))
if __name__ == '__main__': main()
